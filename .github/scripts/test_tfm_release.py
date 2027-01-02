"""Regression tests for the single-package TFM release in core_release.py.

Run with: python -I .github/scripts/test_tfm_release.py

No release wheel, network access or third-party package is needed.
"""

import contextlib
import hashlib
import importlib.util
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).resolve().with_name("core_release.py")
REPO = SCRIPT.parents[2]
RELEASE = "tfm-core-0.1.4"


def linux_tag(arch):
    return f"manylinux2014_{arch}.manylinux_2_17_{arch}.manylinux_2_28_{arch}"


NAMES = [
    f"modeva_tfm_core-0.1.4-{python}-{python}-{tag}.whl"
    for python in ("cp312", "cp313")
    for tag in (linux_tag("aarch64"), linux_tag("x86_64"), "win_amd64", "macosx_15_0_arm64")
]


class TFMReleaseTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)

    def run_main(self, names, *command, release=RELEASE, stdin=""):
        spec = importlib.util.spec_from_file_location("core_release_under_test", SCRIPT)
        script = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(script)
        path = self.root / release / "SHA256SUMS"
        path.parent.mkdir(exist_ok=True)
        path.write_text("".join(f"{hashlib.sha256(n.encode()).hexdigest()}  {n}\n" for n in names), "ascii")
        argv = [str(SCRIPT), "--manifest", str(path), *(command or ("names",))]
        output = io.StringIO()
        with mock.patch.object(sys, "argv", argv), mock.patch.object(sys, "stdin", io.StringIO(stdin)):
            with contextlib.redirect_stdout(output):
                script.main()
        return script, output.getvalue().splitlines()

    def test_eight_wheels_are_accepted(self):
        script, output = self.run_main(NAMES)
        self.assertEqual(output, NAMES)
        self.assertEqual(script.VERSIONS, {"modeva-tfm-core": "0.1.4"})

    def test_every_wheel_is_required(self):
        for missing in NAMES:
            with self.subTest(missing), self.assertRaisesRegex(SystemExit, "manifest lacks"):
                self.run_main([n for n in NAMES if n != missing])

    def test_other_packages_versions_and_build_tags_are_rejected(self):
        extras = (
            "modeva_core-0.1.0.post1-py3-none-any.whl",
            "modeva_core-0.1.0-py3-none-any.whl",
            "modeva_gbdt_core-0.1.7-cp312-cp312-win_amd64.whl",
            "modeva_gms_core-0.1.5.post1-cp312-cp312-win_amd64.whl",
            "modeva_tfm_core-0.1.3.post1-cp312-cp312-win_amd64.whl",
            "modeva_tfm_core-0.1.4-1-cp313-cp313-win_amd64.whl",
            "modeva_tfm_core-0.1.4-1-cp312-cp312-win_amd64.whl",
            "modeva_tfm-0.1.4-cp312-cp312-win_amd64.whl",
            "modeva_tfm_core-0.1.4.tar.gz",
        )
        for extra in extras:
            with self.subTest(extra), self.assertRaisesRegex(SystemExit, "unexpected"):
                self.run_main([*NAMES, extra])

    def test_assets_must_match(self):
        self.run_main(NAMES, "check-assets", stdin="\n".join(reversed(NAMES)))
        with self.assertRaisesRegex(SystemExit, "release assets differ"):
            self.run_main(NAMES, "check-assets", stdin="\n".join(NAMES[1:]))

    def test_requirements_match_the_manifest(self):
        folder = REPO / "releases" / RELEASE
        manifest = dict(line.split()[::-1] for line in (folder / "SHA256SUMS").read_text("ascii").splitlines())
        lines = [n for n in (folder / "requirements.txt").read_text("ascii").splitlines() if not n.startswith("#")]
        base = f"https://github.com/knowlytix/modeva-core/releases/download/{RELEASE}/"
        pins = {}
        for line in lines:
            url, marker = line.removeprefix("modeva-tfm-core @ ").split(" ; ")
            name, digest = url.removeprefix(base).split("#sha256=")
            pins[name] = digest
            self.assertIn(f'python_version == "3.{name.split("-")[2][3:]}"', marker)
            system = "win32" if "win_amd64" in name else "darwin" if "macosx" in name else "linux"
            machine = "AMD64" if system == "win32" else "x86_64" if "x86_64" in name else "aarch64" if system == "linux" else "arm64"
            self.assertIn(f'sys_platform == "{system}" and platform_machine == "{machine}"', marker)
        self.assertEqual(pins, manifest)
        self.assertEqual(len(lines), 8)

    def test_index_check_covers_only_tfm(self):
        digests = {n: hashlib.sha256(n.encode()).hexdigest() for n in NAMES}
        for scope in ("native", "all"):
            with self.subTest(scope):
                seen = []

                def payload(request, timeout):
                    seen.append(request.full_url)
                    import json

                    urls = [{"filename": n, "digests": {"sha256": d}, "yanked": False} for n, d in digests.items()]
                    return contextlib.closing(io.BytesIO(json.dumps({"urls": urls}).encode()))

                with mock.patch("urllib.request.urlopen", payload):
                    self.run_main(NAMES, "verify-index", "testpypi", scope, "--attempts", "1")
                self.assertEqual(seen, ["https://test.pypi.org/pypi/modeva-tfm-core/0.1.4/json"])


if __name__ == "__main__":
    unittest.main()
