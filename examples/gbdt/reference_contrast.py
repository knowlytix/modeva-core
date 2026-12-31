"""Explain why one plant scores higher than a small reference group."""

import numpy as np
import pandas as pd

from modeva_gbdt import ReferenceContrastExplainer


def growth_score(rows):
    """Return one synthetic growth score per row, with a light-water interaction."""
    return (
        2.0 * rows["light"]
        + 0.5 * rows["water"]
        + rows["light"] * rows["water"]
        + 0.1 * rows["temperature"]
        + 0.05 * rows["humidity"]
    ).to_numpy()


def main():
    columns = ["light", "water", "temperature", "humidity"]
    references = pd.DataFrame(
        [[1, 2, 20, 50], [2, 2, 20, 50], [1, 4, 18, 60], [2, 4, 22, 40]],
        columns=columns,
        index=["plant-1", "plant-2", "plant-3", "plant-4"],
        dtype=float,
    )
    case = pd.DataFrame([[3, 4, 22, 60]], columns=columns, dtype=float)

    # Temperature and humidity are replaced together, as one group.
    explainer = ReferenceContrastExplainer(
        score=growth_score,
        groups={"climate": ["temperature", "humidity"]},
        method="exact",
    )
    explainer.fit(references)
    result = explainer.explain(case)

    print(result.to_frame())
    print(f"Case score: {result.case_score:.2f}")
    print(f"Reference score: {result.reference_score:.2f}")
    print(f"Difference: {result.score_difference:.2f}")

    # These values can be derived by hand from the score above.
    expected = {"light": 8.25, "water": 2.75, "climate": 0.70}
    assert result.status == "ok"
    assert set(result.contributions.index) == set(expected)
    for name, value in expected.items():
        assert np.isclose(result.contributions[name], value)
    assert np.isclose(result.score_difference, 11.70)
    assert np.isclose(result.contributions.sum(), result.score_difference)


if __name__ == "__main__":
    main()
