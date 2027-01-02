"""Check an installed modeva-tfm-core wheel offline on a CPU. Usage: check_tfm_install.py VERSION"""

import sys
import tempfile
from importlib.metadata import version
from pathlib import Path

import modeva_tfm
import numpy as np
from modeva_tfm import ContextEvidenceExplainer, TFMClassifier, compare_context_evidence, load_report
from modeva_tfm._edition import EDITION
from modeva_tfm.datasets import make_credit_bureau
from sklearn.frozen import FrozenEstimator


def check(condition, message):
    if not condition:
        raise SystemExit(f"error: {message}")


def explain(X, y, rows, queries):
    ids = np.array([f"case-{i}" for i in rows])
    model = TFMClassifier(model="kernel-fixture", random_state=0).fit(X.iloc[rows], y[rows], sample_ids=ids)
    explainer = ContextEvidenceExplainer(FrozenEstimator(model), target_class=1, method="exact").fit()
    return explainer.explain(X.iloc[queries], top_k=3, query_ids=["query-0", "query-1"])


def main():
    expected = sys.argv[1]
    check(version("modeva-tfm-core") == expected, f"found version {version('modeva-tfm-core')}")
    check(modeva_tfm.__version__ == expected, f"module reports {modeva_tfm.__version__}")
    check(EDITION == "core" and hasattr(modeva_tfm, "__compiled__"), "not a compiled Core build")
    X, y, _, _ = make_credit_bureau(122, random_state=0)
    y = np.asarray(y)
    queries = [120, 121]
    report = explain(X, y, np.arange(0, 80), queries)
    other = explain(X, y, np.arange(40, 120), queries)
    check(report.effects.shape == (2, 80) and np.isfinite(report.effects).all(), "unexpected evidence effects")
    check(len(compare_context_evidence([report, other], top_k=5).tables["stability"]) == 2, "unexpected stability table")
    with tempfile.TemporaryDirectory() as folder:
        report.save(Path(folder) / "evidence")
        check(np.array_equal(load_report(Path(folder) / "evidence").effects, report.effects), "saved report differs")
    print(f"ok  modeva-tfm-core {expected} on {sys.platform}, Python {sys.version.split()[0]}")


if __name__ == "__main__":
    main()
