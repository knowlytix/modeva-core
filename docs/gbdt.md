# GBDT Core for reference contrasts

`ReferenceContrastExplainer` explains why the score of one case differs from the
mean score of a chosen reference group. It works with a fitted model or with a
custom score function.

```python
from modeva_gbdt import ReferenceContrastExplainer
```

## Example

The example scores synthetic plants with a known formula, so no model is trained.
Run the example from the repository root.

```bash
python examples/gbdt/reference_contrast.py
```

The following lines define the feature groups and compute their contributions.

```python
explainer = ReferenceContrastExplainer(
    score=growth_score,
    groups={"climate": ["temperature", "humidity"]},
    method="exact",
)
explainer.fit(references)
result = explainer.explain(case)
```

- `score` receives rows and returns one number per row. The rows are a DataFrame
  when the references are a DataFrame.
- `groups` lists features that are replaced together. A feature in no group forms
  its own group.
- `fit` stores the reference rows. It does not train a model.

| Group | Contribution |
| --- | ---: |
| light | 8.25 |
| water | 2.75 |
| climate | 0.70 |
| **Score difference** | **11.70** |

A positive contribution raises the case score relative to the references. The
contributions sum to `score_difference`. The light-water interaction is shared
between the two features.

## Choosing references

All four reference plants have equal weight here. Use `sample_ids` and `eligible`
in `fit` to name the rows and state which may be used. Use `select` to choose
references by similarity before computing contributions.

## Limitations

- Contributions describe the score. They do not identify causes of an outcome.
- The result depends on the references and the groups. Report both.
- Features must be numeric. Missing values are allowed if the score accepts them.
- Mixing case and reference values can create unrealistic rows.
- Exact enumeration grows quickly with the number of groups. `max_evaluations`
  limits the work, and `method="sampled"` gives an approximation with standard errors.
- If no reference qualifies, `status` is `"no_references"` and the contributions are
  reported as NaN.
