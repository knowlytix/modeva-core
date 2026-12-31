"""Check the three compiled packages in the December 2026 preview."""

import platform
import sys
from importlib import import_module
from importlib.metadata import version


def main():
    if (sys.implementation.name != "cpython" or sys.version_info[:2] != (3, 12)
            or sys.platform != "linux" or platform.machine() != "aarch64"):
        raise SystemExit("This preview requires CPython 3.12 on Linux ARM64.")
    versions = {
        "modeva_tfm": "0.1.2",
        "modeva_gbdt": "0.1.6",
        "modeva_gms": "0.1.3.dev23+g23691253f",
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
