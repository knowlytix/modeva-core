"""Check the compiled packages installed by modeva-core 0.1.0.post1."""

import platform
import sys
from importlib import import_module
from importlib.metadata import version


def main():
    target = (sys.platform, platform.machine().lower())
    if (sys.implementation.name != "cpython" or sys.version_info[:2] not in {(3, 12), (3, 13)}
            or target not in {("linux", "aarch64"), ("linux", "x86_64"), ("win32", "amd64"), ("darwin", "arm64")}):
        raise SystemExit("Use CPython 3.12 or 3.13 on a platform listed in the release.")
    if sys.platform == "darwin" and int(platform.mac_ver()[0].split(".")[0]) < 15:
        raise SystemExit("Use macOS 15 or later on Apple Silicon.")
    if sys.version_info[:3] == (3, 13, 5):
        raise SystemExit("CPython 3.13.5 is excluded on every platform. Use 3.12 or another 3.13 patch release.")
    if version("modeva-core") != "0.1.0.post1":
        raise SystemExit("Expected modeva-core 0.1.0.post1.")
    versions = {
        "modeva_tfm": "0.1.3.post1",
        "modeva_gbdt": "0.1.7.post1",
        "modeva_gms": "0.1.5.post1",
    }
    for package, expected in versions.items():
        dist = package.replace("_", "-") + "-core"
        current = version(dist)
        if current != expected:
            raise SystemExit(f"Expected {dist} {expected}, found {current}.")
        module = import_module(package)
        edition = import_module(package + "._edition").EDITION
        if edition != "core" or not hasattr(module, "__compiled__"):
            raise SystemExit(f"Expected a compiled Core build of {package}.")
        print(f"{dist} {current} (compiled Core)")

    apis = {
        "modeva_gbdt": ["ReferenceContrastExplainer"],
        "modeva_tfm.evaluation": ["ThresholdPolicy", "evaluate_decisions", "compare_decisions"],
        "modeva_tfm.shift": ["DriftMonitor"],
        "modeva_gms.harness.diagnosis": ["diagnose_answer"],
        "modeva_gms.knowledge.evidence": ["trace_evidence"],
        "modeva_gms.knowledge.model_session": ["ModelSession"],
        "modeva_gms.harness.graphdoe": ["materialize_cases", "paired_effects"],
    }
    for path, names in apis.items():
        module = import_module(path)
        for name in names:
            if not callable(getattr(module, name, None)):
                raise SystemExit(f"Missing API {path}.{name}")
    print("All example APIs are available.")


if __name__ == "__main__":
    main()
