"""Regression tests for Apple Silicon support in core_release.py.

Run with: python -I .github/scripts/test_macos_release.py

No release wheel, network access or third-party package is needed.
"""

import base64
import contextlib
import hashlib
import importlib.util
import io
import struct
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).resolve().with_name("core_release.py")
REPO = SCRIPT.parents[2]
POST1 = "core-0.1.0.post1-r2"
WINDOWS_RELEASE = "core-0.1.0"
LINUX_RELEASE = "core-0.1.0-linux-r2"
MACOS = "macosx_15_0_arm64"
ARM64 = 0x0100000C
X86_64 = 0x01000007
DYLIB = 6
VERSIONS = {"modeva_tfm_core": "0.1.3", "modeva_gbdt_core": "0.1.7", "modeva_gms_core": "0.1.5"}


def load_script():
    """Load a fresh copy, because main() switches module globals for post1."""
    spec = importlib.util.spec_from_file_location("core_release_under_test", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def macho(magic=0xFEEDFACF, cpu=ARM64, kind=DYLIB, order="<"):
    return struct.pack(order + "8I", magic, cpu, 0, kind, 0, 0, 0, 0)


def linux_tag(arch):
    return f"manylinux2014_{arch}.manylinux_2_17_{arch}.manylinux_2_28_{arch}"


def wheel_names(suffix="", windows=True, macos=False):
    """Spell out the expected matrix independently of the script's constants."""
    names = [f"modeva_core-0.1.0{suffix}-py3-none-any.whl"]
    for stem, version in VERSIONS.items():
        for python in ("cp312", "cp313"):
            tags = [linux_tag("aarch64"), linux_tag("x86_64")]
            tags += ["win_amd64"] * windows + [MACOS] * macos
            for tag in tags:
                build = "1-" if python == "cp313" and tag == linux_tag("x86_64") else ""
                names.append(f"{stem}-{version}{suffix}-{build}{python}-{python}-{tag}.whl")
    return names


def write_manifest(root, release, names):
    path = Path(root) / release / "SHA256SUMS"
    path.parent.mkdir()
    lines = [f"{hashlib.sha256(name.encode()).hexdigest()}  {name}\n" for name in names]
    path.write_text("".join(lines), encoding="ascii")
    return path


def run_main(manifest, command="names", stdin=""):
    """Run the real command line and return (loaded module, output lines)."""
    script, output = load_script(), io.StringIO()
    argv = [str(SCRIPT), "--manifest", str(manifest), command]
    with mock.patch.object(sys, "argv", argv), mock.patch.object(sys, "stdin", io.StringIO(stdin)):
        with contextlib.redirect_stdout(output):
            script.main()
    return script, output.getvalue().splitlines()


class TemporaryDirectoryCase(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)


class MachOHeaderTests(unittest.TestCase):
    def setUp(self):
        self.script = load_script()

    def test_arm64_dylib_is_accepted(self):
        self.script.check_binary("module.so", macho(), MACOS)
        self.script.check_binary("module.so", macho() + b"\0" * 64, MACOS)

    def test_other_binaries_are_rejected(self):
        elf = bytearray(64)
        elf[:6] = b"\x7fELF\x02\x01"
        struct.pack_into("<H", elf, 18, 183)
        cases = {
            "Intel": macho(cpu=X86_64),
            "32-bit ARM": macho(magic=0xFEEDFACE, cpu=12),
            "universal": struct.pack(">8I", 0xCAFEBABE, 2, X86_64, 3, 4096, 64, 12, ARM64),
            "big-endian": macho(order=">"),
            "object file": macho(kind=1),
            "executable": macho(kind=2),
            "Linux ARM64 ELF": bytes(elf),
            "Windows PE": b"MZ" + bytes(62),
            "empty": b"",
            "truncated": macho()[:31],
        }
        for label, data in cases.items():
            with self.subTest(label), self.assertRaises(self.script.Invalid):
                self.script.check_binary("module.so", data, MACOS)

    def test_macho_is_rejected_for_other_platforms(self):
        for platform in ("manylinux_2_28_aarch64", "manylinux_2_28_x86_64", "win_amd64"):
            with self.subTest(platform), self.assertRaises(self.script.Invalid):
                self.script.check_binary("module", macho() + bytes(64), platform)


class WheelNameTests(unittest.TestCase):
    def setUp(self):
        self.script = load_script()

    def test_macos_15_arm64_is_accepted(self):
        for stem, version in VERSIONS.items():
            for python in ("cp312", "cp313"):
                with self.subTest(stem=stem, python=python):
                    self.assertEqual(
                        self.script.parse_name(f"{stem}-{version}-{python}-{python}-{MACOS}.whl"),
                        (stem.replace("_", "-"), python, MACOS, MACOS),
                    )

    def test_wrong_platform_tags_are_rejected(self):
        tags = (
            "macosx_15_0_x86_64",
            "macosx_15_0_universal2",
            "macosx_14_0_arm64",
            "macosx_15_1_arm64",
            "macosx_26_0_arm64",
            f"macosx_14_0_arm64.{MACOS}",
            f"{MACOS}.{MACOS}",
            f"{MACOS}.manylinux_2_28_aarch64",
            "linux_aarch64",
            "win_arm64",
            "any",
        )
        for tag in tags:
            with self.subTest(tag), self.assertRaises(self.script.Invalid):
                self.script.parse_name(f"modeva_tfm_core-0.1.3-cp312-cp312-{tag}.whl")

    def test_wrong_python_abi_and_build_tags_are_rejected(self):
        for tags in ("cp311-cp311", "cp314-cp314", "cp312-cp313", "cp312-abi3", "cp313-cp313t", "py3-none", "1-cp313-cp313"):
            with self.subTest(tags), self.assertRaises(self.script.Invalid):
                self.script.parse_name(f"modeva_tfm_core-0.1.3-{tags}-{MACOS}.whl")


class Post1ManifestTests(TemporaryDirectoryCase):
    def setUp(self):
        super().setUp()
        self.names = wheel_names(".post1", macos=True)

    def test_full_matrix_is_accepted(self):
        self.assertEqual(len(self.names), 25)
        self.assertEqual(sum(MACOS in name for name in self.names), 6)
        _, output = run_main(write_manifest(self.root, POST1, self.names))
        self.assertEqual(output, self.names)

    def test_every_wheel_is_required(self):
        for index, missing in enumerate(self.names):
            root = self.root / str(index)
            root.mkdir()
            manifest = write_manifest(root, POST1, [n for n in self.names if n != missing])
            with self.subTest(missing), self.assertRaisesRegex(SystemExit, "manifest lacks"):
                run_main(manifest)

    def test_pre_post1_version_is_rejected(self):
        names = [n.replace(".post1", "") if MACOS in n else n for n in self.names]
        with self.assertRaisesRegex(SystemExit, "unexpected version"):
            run_main(write_manifest(self.root, POST1, names))

    def test_release_assets_must_include_macos(self):
        manifest = write_manifest(self.root, POST1, self.names)
        run_main(manifest, "check-assets", "\n".join(reversed(self.names)))
        incomplete = "\n".join(n for n in self.names if MACOS not in n)
        with self.assertRaisesRegex(SystemExit, "release assets differ"):
            run_main(manifest, "check-assets", incomplete)


class LegacyManifestTests(TemporaryDirectoryCase):
    def test_published_manifests_still_load(self):
        for release, windows, count in ((LINUX_RELEASE, False, 13), (WINDOWS_RELEASE, True, 19)):
            with self.subTest(release):
                script, output = run_main(REPO / "releases" / release / "SHA256SUMS")
                self.assertEqual(len(output), count)
                self.assertEqual(sorted(output), sorted(wheel_names(windows=windows)))
                self.assertEqual(script.VERSIONS["modeva-core"], "0.1.0")

    def test_macos_wheels_are_rejected(self):
        for release, windows in ((LINUX_RELEASE, False), (WINDOWS_RELEASE, True)):
            manifest = write_manifest(self.root, release, wheel_names(windows=windows, macos=True))
            with self.subTest(release), self.assertRaises(SystemExit):
                run_main(manifest)

    def test_post1_versions_are_rejected(self):
        manifest = write_manifest(self.root, WINDOWS_RELEASE, wheel_names(".post1"))
        with self.assertRaises(SystemExit):
            run_main(manifest)

    def test_linux_baseline_is_still_enforced(self):
        write_manifest(self.root, LINUX_RELEASE, wheel_names(windows=False))
        manifest = write_manifest(self.root, WINDOWS_RELEASE, wheel_names())
        run_main(manifest)
        name = next(n for n in wheel_names() if "aarch64" in n)
        original = hashlib.sha256(name.encode()).hexdigest()
        manifest.write_text(manifest.read_text("ascii").replace(original, "0" * 64), encoding="ascii")
        with self.assertRaisesRegex(SystemExit, "differs from the Linux release"):
            run_main(manifest)


class MacOSArchiveTests(TemporaryDirectoryCase):
    """Check the archive layout using a tiny stand-in with no runnable code."""

    def check(self, extension, data, extra=None):
        script = load_script()
        info = "modeva_tfm_core-0.1.3.dist-info"
        files = {
            extension: data,
            f"{info}/METADATA": b"",
            f"{info}/WHEEL": f"Wheel-Version: 1.0\nRoot-Is-Purelib: false\nTag: cp312-cp312-{MACOS}\n".encode(),
            f"{info}/licenses/{script.POLYFORM}": b"",
            f"{info}/licenses/NOTICE": b"",
            **(extra or {}),
        }
        rows = []
        for name, content in files.items():
            digest = base64.urlsafe_b64encode(hashlib.sha256(content).digest()).rstrip(b"=").decode()
            rows.append(f"{name},sha256={digest},{len(content)}\n")
        rows.append(f"{info}/RECORD,,\n")
        files[f"{info}/RECORD"] = "".join(rows).encode()
        path = self.root / f"modeva_tfm_core-0.1.3-cp312-cp312-{MACOS}.whl"
        with zipfile.ZipFile(path, "w") as archive:
            for name, content in files.items():
                archive.writestr(name, content)
        # Metadata validation needs the third-party packaging module.
        with mock.patch.object(script, "check_metadata"):
            try:
                script.check_wheel(path, REPO)
            except script.Invalid as error:
                return str(error)
        return None

    def test_darwin_extension_is_accepted(self):
        self.assertIsNone(self.check("modeva_tfm.cpython-312-darwin.so", macho()))

    def test_wrong_contents_are_rejected(self):
        good = "modeva_tfm.cpython-312-darwin.so"
        cases = (
            ("Intel binary", good, macho(cpu=X86_64), None, "not an arm64"),
            ("other Python", "modeva_tfm.cpython-313-darwin.so", macho(), None, "unexpected file"),
            ("Linux name", "modeva_tfm.cpython-312-aarch64-linux-gnu.so", macho(), None, "unexpected file"),
            ("extra library", good, macho(), {"modeva_tfm/.dylibs/libomp.dylib": macho()}, "unexpected file"),
        )
        for label, name, data, extra, message in cases:
            with self.subTest(label):
                self.assertIn(message, self.check(name, data, extra) or "accepted")


if __name__ == "__main__":
    unittest.main()
