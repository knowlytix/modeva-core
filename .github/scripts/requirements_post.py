"""Apply post-release metadata to verified Linux, Windows and Apple Silicon builds."""
import argparse
import base64
import csv
import hashlib
import io
import re
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
BASE = REPO / "releases/core-0.1.0"
TARGET = REPO / "releases/core-0.1.0.post1-r2"


def update(src, dest):
    stem, version, tags = src.name.split("-", 2)
    project = stem.replace("_", "-")
    info = f"{stem}-{version}.dist-info"
    out = dest / f"{stem}-{version}.post1-{tags}"
    text = (TARGET / (project + ".md")).read_text(encoding="utf-8")
    if "## System requirements" not in text:
        raise ValueError(f"Missing requirements for {project}")
    # ZipInfo defaults to a fixed timestamp instead of the time of repackaging.
    summary = text.split("\n\n", 2)[1].strip()
    if not summary or "\n" in summary or len(summary) > 200:
        raise ValueError(f"Expected a one-line project summary for {project}")
    rows = []
    with zipfile.ZipFile(src) as old, zipfile.ZipFile(out, "x", compression=zipfile.ZIP_DEFLATED) as new:
        for entry in old.infolist():
            if entry.is_dir() or entry.filename == info + "/RECORD":
                continue
            data = old.read(entry)
            name = entry.filename.replace(info + "/", f"{stem}-{version}.post1.dist-info/")
            if entry.filename == info + "/METADATA":
                header = data.replace(b"\r\n", b"\n").split(b"\n\n", 1)[0].decode()
                header, n = re.subn(r"(?m)^Version: " + re.escape(version) + "$",
                                     f"Version: {version}.post1", header)
                if n != 1:
                    raise ValueError(f"Wrong metadata version in {src}")
                header, n = re.subn(r"(?m)^Requires-Python: .+$", "Requires-Python: >=3.12,!=3.13.5,<3.14", header)
                if n != 1:
                    raise ValueError(f"Missing Python requirement in {src}")
                header, n = re.subn(r"(?m)^Summary: .+(?:\n[ \t].*)*", lambda _: "Summary: " + summary, header)
                if n != 1:
                    raise ValueError(f"Missing summary in {src}")
                data = (header + "\n\n" + text).encode()
            new.writestr(zipfile.ZipInfo(name), data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=3)
            digest = base64.urlsafe_b64encode(hashlib.sha256(data).digest()).rstrip(b"=").decode()
            rows.append([name, "sha256=" + digest, len(data)])
        record = f"{stem}-{version}.post1.dist-info/RECORD"
        buf = io.StringIO(newline="")
        csv.writer(buf).writerows(rows + [[record, "", ""]])
        new.writestr(zipfile.ZipInfo(record), buf.getvalue(), compress_type=zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(src) as old, zipfile.ZipFile(out) as new:
        for name in old.namelist():
            if name.startswith(info + "/") or name.endswith("/"):
                continue
            if old.read(name) != new.read(name):
                raise ValueError(f"Changed payload in {out}: {name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("originals", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    args.destination.mkdir(parents=True, exist_ok=True)
    originals = (BASE / "SHA256SUMS").read_text("ascii").splitlines()
    originals.extend((TARGET / "macos-inputs.sha256").read_text("ascii").splitlines())
    for line in originals:
        digest, name = line.split()
        if name.startswith("modeva_core-"):
            continue  # The metapackage is built separately from umbrella/.
        src = args.originals / name
        if hashlib.sha256(src.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Original does not match manifest: {name}")
        update(src, args.destination)


if __name__ == "__main__":
    main()
