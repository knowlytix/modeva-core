"""Find which labelled context records raise or lower one applicant's score.

The credit records are synthetic. The CPU test backend stands in for a foundation
model, so the script needs no download. Its numbers only illustrate the calls.
"""

import tempfile
from pathlib import Path

import numpy as np
from sklearn.frozen import FrozenEstimator

from modeva_tfm import (
    ContextEvidenceExplainer,
    TFMClassifier,
    compare_context_evidence,
    load_report,
)
from modeva_tfm.datasets import make_credit_bureau


def main():
    X, y, _, _ = make_credit_bureau(242, random_state=0)
    y = np.asarray(y)
    ids = np.array([f"case-{i:03d}" for i in range(len(X))])
    X_new, new_ids = X.iloc[240:], ids[240:]

    def explainer(rows):
        model = TFMClassifier(model="kernel-fixture", random_state=0)
        model.fit(X.iloc[rows], y[rows], sample_ids=ids[rows])
        return ContextEvidenceExplainer(FrozenEstimator(model), target_class=1).fit()

    # Remove each of 120 past cases in turn, for the applicant and for an edited copy.
    halved = X_new.assign(revolving_utilization=X_new["revolving_utilization"] / 2)
    first = explainer(np.arange(0, 120))
    report = first.explain(
        X_new, top_k=3, query_ids=new_ids, contrasts={"half_utilization": halved}
    )
    columns = ["query_id", "side", "context_id", "label", "effect", "label_effect"]
    print(report.tables["ledger"][columns].round(4).to_string(index=False))

    # Remove the strongest records together and compare with random groups.
    groups = first.validate_groups(X_new, k=4, n_random=10, random_state=42)
    print(groups.summary().round(4).to_string(index=False))

    # Explain the same applicants with a context that shares 60 of the cases.
    second = explainer(np.arange(60, 180)).explain(X_new, query_ids=new_ids)
    stability = compare_context_evidence([report, second], top_k=10)
    print(stability.tables["stability"].round(3).T.to_string())

    with tempfile.TemporaryDirectory() as folder:
        report.save(Path(folder) / "evidence")
        loaded = load_report(Path(folder) / "evidence")
    assert np.array_equal(loaded.effects, report.effects)
    assert report.effects.shape == (2, 120) and report.verified.all()
    assert np.isfinite(report.effects).all() and np.abs(report.effects).max() > 0
    assert len(stability.tables["stability"]) == 2


if __name__ == "__main__":
    main()
