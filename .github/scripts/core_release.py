"""Check the MoDeVa Core release wheels without importing or running them.

names         print the wheel names in the manifest
check-assets  compare release asset names (stdin) with the manifest
validate      inspect the downloaded wheels
verify-index  compare the files on TestPyPI or PyPI with the manifest
"""

import argparse
import base64
import csv
import hashlib
import io
import json
import re
import stat
import struct
import sys
import time
import urllib.request
import zipfile
from email.parser import BytesParser
from pathlib import Path

NATIVE = {
    "modeva-tfm-core": "0.1.3",
    "modeva-gbdt-core": "0.1.7",
    "modeva-gms-core": "0.1.5",
}
UMBRELLA = "modeva-core"
VERSIONS = {**NATIVE, UMBRELLA: "0.1.0"}
UMBRELLA_FILE = "modeva_core-0.1.0-py3-none-any.whl"
PYTHONS = ("cp312", "cp313")
MACOS = "macosx_15_0_arm64"
TFM_RELEASE = "tfm-core-0.1.4"  # eight wheels of one package, without the umbrella
PLATFORMS = ("manylinux_2_28_x86_64", "manylinux_2_28_aarch64", "win_amd64")
EXPECTED = {(n, p, t) for n in NATIVE for p in PYTHONS for t in PLATFORMS}

INDEXES = {"testpypi": "https://test.pypi.org", "pypi": "https://pypi.org"}
DATA_SUFFIXES = {".json", ".yaml", ".yml", ".md"}
# Pickles can run code when loaded. This demo fixture is the only one accepted.
DATA_FILES = {"modeva_gms/benchmark/fixtures/demo/knowledge_graph.pkl"}
INFO_FILES = {"METADATA", "WHEEL", "RECORD", "top_level.txt", "DELVEWHEEL"}
POLYFORM = "LICENSE-PolyForm-Internal-Use-1.0.0.md"
MAX_UNPACKED = 1 << 30


class Invalid(Exception):
    pass


def require(condition, message):
    if not condition:
        raise Invalid(message)


def platform_key(tag):
    """Map a platform tag, possibly compressed, to one of PLATFORMS."""
    if tag in ("win_amd64", MACOS):
        return tag
    parts = tag.split(".")
    require(len(set(parts)) == len(parts), f"repeated platform tag in {tag}")
    for arch in ("x86_64", "aarch64"):
        base = f"manylinux_2_28_{arch}"
        if base not in parts:
            continue
        for part in parts:
            match = re.fullmatch(rf"manylinux(?:_2_(\d+)|2014|2010|1)_{arch}", part)
            require(match and int(match[1] or 0) <= 28, f"platform tag {part} is not allowed")
        return base
    raise Invalid(f"platform tag {tag} is not allowed")


def parse_name(filename):
    """Return (project, python tag, platform key, raw platform tag)."""
    if filename == UMBRELLA_FILE:
        return UMBRELLA, "py3", "any", "any"
    match = re.fullmatch(r"([a-z_]+)-([0-9.]+(?:\.post1)?)-(?:1-)?(cp\d+)-(cp\d+)-([a-z0-9_.]+)\.whl", filename)
    require(match, f"unexpected file name {filename!r}")
    project = match[1].replace("_", "-")
    require(project in NATIVE and match[1] == project.replace("-", "_"), f"unexpected project in {filename}")
    require(match[2] == NATIVE[project], f"unexpected version in {filename}")
    require(match[3] == match[4] and match[3] in PYTHONS, f"unexpected Python or ABI tag in {filename}")
    platform = platform_key(match[5])
    revised = UMBRELLA in VERSIONS and match[3] == "cp313" and platform == "manylinux_2_28_x86_64"
    require((f"-1-{match[3]}-" in filename) == revised, f"unexpected build tag in {filename}")
    return project, match[3], platform, match[5]


def load_manifest(path):
    files, seen = {}, set()
    for line in Path(path).read_text("ascii").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  (\S+)", line)
        require(match, f"malformed manifest line {line!r}")
        digest, name = match.groups()
        key = parse_name(name)[:3]
        require(key not in seen, f"duplicate manifest entry for {key}")
        seen.add(key)
        files[name] = digest
    native = {key for key in EXPECTED if key[0] in NATIVE}
    if Path(path).parent.name in ("core-0.1.0.post1-r2", TFM_RELEASE):
        native = native | {(n, p, MACOS) for n in NATIVE for p in PYTHONS}
    if Path(path).parent.name == "core-0.1.0-linux-r2":
        native = {key for key in EXPECTED if key[2] != "win_amd64"}
    expected = native | ({(UMBRELLA, "py3", "any")} if UMBRELLA in VERSIONS else set())
    require(seen == expected, f"manifest lacks {sorted(expected - seen)}, extra {sorted(seen - expected)}")
    require(len(set(files.values())) == len(files), "manifest repeats a digest")
    baseline = Path(path).parent.parent / "core-0.1.0-linux-r2" / "SHA256SUMS"
    if Path(path).parent.name == "core-0.1.0" and baseline.exists():
        for name, digest in load_manifest(baseline).items():
            require(files.get(name) == digest, f"{name} differs from the Linux release")
    return files


def check_binary(name, data, platform):
    if platform == "win_amd64":
        require(len(data) >= 64 and data[:2] == b"MZ", f"{name} is not a PE file")
        offset = struct.unpack_from("<I", data, 60)[0]
        header = data[offset : offset + 6]
        require(header == b"PE\0\0" + struct.pack("<H", 0x8664), f"{name} is not an AMD64 PE file")
    elif platform == MACOS:
        require(len(data) >= 32, f"{name} is too short for a Mach-O header")
        magic, cpu, _, kind = struct.unpack_from("<IIII", data)
        require((magic, cpu, kind) == (0xFEEDFACF, 0x0100000C, 6), f"{name} is not an arm64 Mach-O dylib")
    else:
        machine = 62 if platform.endswith("x86_64") else 183
        header = data[:6] == b"\x7fELF\x02\x01" and len(data) >= 20
        require(header and struct.unpack_from("<H", data, 18)[0] == machine, f"{name} has the wrong architecture")


def check_record(archive, names, record):
    rows = list(csv.reader(io.StringIO(archive.read(record).decode())))
    require(all(len(row) == 3 for row in rows), "malformed RECORD")
    require(sorted(row[0] for row in rows) == sorted(names), "RECORD does not match the archive contents")
    for name, digest, size in rows:
        if name == record:
            continue
        data = archive.read(name)
        actual = base64.urlsafe_b64encode(hashlib.sha256(data).digest()).rstrip(b"=").decode()
        require(digest == f"sha256={actual}" and size == str(len(data)), f"RECORD entry for {name} is wrong")


def check_metadata(raw, project, python, platform):
    from packaging.metadata import Metadata

    try:
        meta = Metadata.from_email(raw, validate=True)
    except ExceptionGroup as group:
        raise Invalid("; ".join(map(str, group.exceptions))) from None
    require(meta.name == project, f"metadata name is {meta.name}")
    require(str(meta.version) == VERSIONS[project], f"metadata version is {meta.version}")
    classifiers = meta.classifiers or []
    require(not any(c.strip().lower().startswith("private") for c in classifiers), "Private classifier present")
    require(meta.requires_python, "Requires-Python is missing")
    for minor in ("12", "13") if python == "py3" else (python[3:],):
        require(meta.requires_python.contains(f"3.{minor}.0"), f"Requires-Python excludes 3.{minor}")
    if VERSIONS[project].endswith(".post1") or UMBRELLA not in VERSIONS:
        require(not meta.requires_python.contains("3.13.5"), "3.13.5 is excluded on every platform")
        require(meta.requires_python.contains("3.13.18"), "CPython 3.13.18 must remain supported")
        require("## System requirements" in (meta.description or ""), "missing system requirements")
    elif python == "cp313" and platform == "manylinux_2_28_x86_64":
        require(not meta.requires_python.contains("3.13.5"), "unsafe CPython 3.13.5 x86-64 wheel")
        require(meta.requires_python.contains("3.13.18"), "CPython 3.13.18 must remain supported")
    requirements = meta.requires_dist or []
    require(not any(r.url for r in requirements), "direct URL dependency present")
    if project == UMBRELLA:
        expected = sorted(f"{name}=={version}" for name, version in NATIVE.items())
        require(sorted(map(str, requirements)) == expected, "umbrella dependencies differ from the pins")
        for minor in ("11", "14"):
            require(not meta.requires_python.contains(f"3.{minor}.0"), f"Requires-Python admits 3.{minor}")
    for item in requirements:
        name = re.sub(r"[-_.]+", "-", item.name).lower()
        if name.startswith("modeva"):
            require(name in NATIVE, f"dependency {name} is outside Core")
            require(item.specifier.contains(NATIVE[name]), f"dependency {item} excludes the pinned version")


def check_wheel(path, repo):
    project, python, platform, raw_platform = parse_name(path.name)
    stem = project.replace("-", "_")
    info = f"{stem}-{VERSIONS[project]}.dist-info"
    module = stem.removesuffix("_core")
    with zipfile.ZipFile(path) as archive:
        entries = archive.infolist()
        require(sum(e.file_size for e in entries) <= MAX_UNPACKED, "unpacked size is too large")
        everything = [e.filename for e in entries]
        require(len({n.lower() for n in everything}) == len(everything), "duplicate archive entries")
        for entry in entries:
            name = entry.filename
            require(re.fullmatch(r"[A-Za-z0-9_.+/-]+", name), f"unsafe path {name!r}")
            parts = name.rstrip("/").split("/")
            require(not {"", ".", ".."} & set(parts), f"unsafe path {name!r}")
            kind = stat.S_IFMT(entry.external_attr >> 16)
            require(kind in (0, stat.S_IFREG, stat.S_IFDIR), f"special file {name}")
            require(not entry.is_dir() or entry.file_size == 0, f"directory entry {name} has data")
        names = [e.filename for e in entries if not e.is_dir()]

        extensions = 0
        for name in names:
            top, _, rest = name.partition("/")
            if top == info:
                if rest == "entry_points.txt" and project == "modeva-gms-core":
                    expected = [
                        "[console_scripts]",
                        "modeva-gms-kgcheck = modeva_gms.knowledge.kgcheck.__main__:main",
                        "modeva-gms-calibrate = modeva_gms.discovery.dynaquery.calibrate:main",
                        "modeva-gms-ontodisc = modeva_gms.core.ontodisc.__main__:main",
                    ]
                    require(archive.read(name).decode().splitlines() == expected, "unexpected GMS commands")
                    continue
                allowed = rest in INFO_FILES or re.fullmatch(r"licenses/[^/]+", rest)
                allowed = allowed or re.fullmatch(r"sboms/[^/]+\.json", rest)
                require(allowed and not rest.lower().endswith((".py", ".pyc")), f"unexpected metadata file {name}")
                continue
            require(project != UMBRELLA, f"umbrella wheel contains {name}")
            if platform == "win_amd64":
                extension = name == f"{module}.{python}-win_amd64.pyd"
                library = re.fullmatch(rf"{stem}\.libs/[^/]+\.dll", name)
            elif platform == MACOS:
                extension = name == f"{module}.cpython-{python[2:]}-darwin.so"
                library = False
            else:
                arch = platform.removeprefix("manylinux_2_28_")
                extension = name == f"{module}.cpython-{python[2:]}-{arch}-linux-gnu.so"
                library = re.fullmatch(rf"{stem}\.libs/[^/]+\.so(\.\d+)*", name)
            if extension or library:
                extensions += bool(extension)
                check_binary(name, archive.read(name), platform)
                continue
            data = top == module and (Path(name).suffix in DATA_SUFFIXES or name in DATA_FILES)
            require(data, f"unexpected file {name}")
        require(extensions == (project != UMBRELLA), "expected exactly one compiled extension module")

        for needed in ("METADATA", "WHEEL", "RECORD"):
            require(f"{info}/{needed}" in names, f"{needed} is missing")
        check_record(archive, names, f"{info}/RECORD")

        wheel = BytesParser().parsebytes(archive.read(f"{info}/WHEEL"))
        expected_build = "1" if "-1-cp313-" in path.name else None
        require(wheel["Build"] == expected_build, "WHEEL build number differs from the file name")
        purelib = "true" if project == UMBRELLA else "false"
        require((wheel["Root-Is-Purelib"] or "").lower() == purelib, "Root-Is-Purelib is wrong")
        abi = "none" if project == UMBRELLA else python
        tags = sorted(f"{python}-{abi}-{part}" for part in raw_platform.split("."))
        require(sorted(wheel.get_all("Tag", [])) == tags, "WHEEL tags differ from the file name")

        check_metadata(archive.read(f"{info}/METADATA"), project, python, platform)

        if project == UMBRELLA:
            for name in ("LICENSE.md", "LICENSE-APACHE", "NOTICE"):
                member = f"{info}/licenses/{name}"
                require(member in names, f"{name} is missing")
                require(archive.read(member) == (repo / name).read_bytes(), f"{name} differs from the repository")
        else:
            needed = [POLYFORM, "NOTICE"] + ["LICENSE-APACHE"] * (project == "modeva-gms-core")
            for name in needed:
                require(f"{info}/licenses/{name}" in names, f"{name} is missing")


def validate(manifest, directory, repo):
    found = sorted(Path(directory).iterdir())
    require(all(p.is_file() and not p.is_symlink() for p in found), "download directory has a non-regular file")
    require({p.name for p in found} == set(manifest), "downloaded files differ from the manifest")
    for path in found:
        with path.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        require(digest == manifest[path.name], f"{path.name} has the wrong SHA-256")
    failures = []
    for path in found:
        try:
            check_wheel(path, repo)
            print(f"ok  {path.name}")
        except (Invalid, zipfile.BadZipFile, ValueError, KeyError, struct.error) as error:
            failures.append(f"{path.name}: {error}")
    require(not failures, "\n".join(failures))


def index_files(base, project):
    url = f"{base}/pypi/{project}/{VERSIONS[project]}/json"
    request = urllib.request.Request(url, headers={"Accept": "application/json", "Cache-Control": "no-cache"})
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)
    require(not any(item["yanked"] for item in payload["urls"]), f"{project} has a yanked file")
    return {item["filename"]: item["digests"]["sha256"] for item in payload["urls"]}


def verify_index(manifest, index, projects, attempts, delay):
    for project in projects:
        expected = {n: d for n, d in manifest.items() if parse_name(n)[0] == project}
        for attempt in range(attempts):
            if attempt:
                time.sleep(delay)
            try:
                actual = index_files(INDEXES[index], project)
                require(actual == expected, f"{project} files on {index} differ from the manifest")
                print(f"ok  {project} {VERSIONS[project]} on {index}, {len(actual)} files")
                break
            except (Invalid, OSError, ValueError, KeyError) as error:
                problem = f"{project}: {error}"
                print(problem, file=sys.stderr)
        else:
            raise Invalid(problem)


def main():
    global NATIVE, VERSIONS, UMBRELLA_FILE
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--manifest", required=True)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("names")
    commands.add_parser("check-assets")
    commands.add_parser("validate").add_argument("directory")
    index = commands.add_parser("verify-index")
    index.add_argument("index", choices=INDEXES)
    index.add_argument("scope", choices=("native", "all"))
    index.add_argument("--attempts", type=int, default=20)
    index.add_argument("--delay", type=float, default=15)
    args = parser.parse_args()
    if Path(args.manifest).parent.name == "core-0.1.0.post1-r2":
        NATIVE = {key: value + ".post1" for key, value in NATIVE.items()}
        VERSIONS = {**NATIVE, UMBRELLA: "0.1.0.post1"}
        UMBRELLA_FILE = "modeva_core-0.1.0.post1-py3-none-any.whl"
    elif Path(args.manifest).parent.name == TFM_RELEASE:
        NATIVE = {"modeva-tfm-core": "0.1.4"}
        VERSIONS = NATIVE
        UMBRELLA_FILE = None
    try:
        manifest = load_manifest(args.manifest)
        if args.command == "names":
            print("\n".join(manifest))
        elif args.command == "check-assets":
            assets = sorted(sys.stdin.read().split())
            require(assets == sorted(manifest), f"release assets differ from the manifest, {sorted(set(assets) ^ set(manifest))}")
        elif args.command == "validate":
            validate(manifest, args.directory, Path(__file__).resolve().parents[2])
        else:
            projects = NATIVE if args.scope == "native" else VERSIONS
            verify_index(manifest, args.index, projects, args.attempts, args.delay)
    except (Invalid, OSError, UnicodeError) as error:
        sys.exit(f"error: {error}")


if __name__ == "__main__":
    main()
