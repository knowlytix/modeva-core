"""Compare two watering thresholds on the same synthetic plants."""

import numpy as np

from modeva_tfm.evaluation import (
    ThresholdPolicy,
    compare_decisions,
    evaluate_decisions,
)


def main():
    # Outcome 1 means that the plant was dry. The probabilities are given, not fitted.
    dry = [0, 0, 0, 1, 0, 1, 1, 1]
    probabilities = [0.05, 0.15, 0.30, 0.35, 0.45, 0.60, 0.80, 0.90]
    settings = {
        "classes": [0, 1],
        "sample_ids": [f"plant-{i}" for i in range(1, 9)],
        # Penalty points: a missed dry plant is worse than an unneeded watering.
        "costs": {"wait": {0: 0, 1: 5}, "water": {0: 1, 1: 0}},
        "calibration": None,  # Eight rows are too few for a calibration table.
    }

    early = evaluate_decisions(
        dry, probabilities, policy=ThresholdPolicy(0.25, "wait", "water"), **settings
    )
    late = evaluate_decisions(
        dry, probabilities, policy=ThresholdPolicy(0.50, "wait", "water"), **settings
    )
    comparison = compare_decisions(
        early, late, design="paired", metric="cost", n_bootstrap=500, seed=7
    )

    summary = comparison.tables["summary"].iloc[0]
    print(early.tables["actions"])
    print(late.tables["actions"])
    print(comparison.tables["summary"])

    # Early watering has two unneeded waterings; late watering misses one dry plant.
    assert np.isclose(summary["mean_a"], 2 / 8)
    assert np.isclose(summary["mean_b"], 5 / 8)
    assert np.isclose(summary["difference"], -3 / 8)
    assert np.isclose(summary["changed_actions"], 3 / 8)
    # The interval contains zero, so eight plants do not settle the choice.
    assert summary["ci_low"] < 0 < summary["ci_high"]


if __name__ == "__main__":
    main()
