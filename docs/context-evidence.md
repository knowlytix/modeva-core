# Context evidence

`ContextEvidenceExplainer` measures how each labelled context record changes the score of one query in a binary `TFMClassifier`. It covers single records, groups of records, edited queries and repeated contexts. It is part of TFM Core from version 0.1.4. The [installation guide](installation.md#tfm-014) has the commands, and the [TFM reference](https://knowlytix.ai/docs/tfm/) covers the rest of the package.

## Example

```python
from sklearn.frozen import FrozenEstimator
from modeva_tfm import ContextEvidenceExplainer, TFMClassifier

model = TFMClassifier(model="kumo-small", random_state=0).fit(X_context, y_context, sample_ids=case_ids)
explainer = ContextEvidenceExplainer(FrozenEstimator(model), target_class=1).fit()
report = explainer.explain(X_new, top_k=5, query_ids=applicant_ids)

report.tables["ledger"]         # strongest records on each side, per query
report.tables["diagnostics"]    # how concentrated the effects are
report.effects                  # every record: array (queries, records)
```

[examples/tfm/context_evidence.py](../examples/tfm/context_evidence.py) runs these calls on synthetic credit records. It uses a CPU test backend and needs no model download. Run it from the repository root.

```bash
python examples/tfm/context_evidence.py
```

To use KUMO small, install the `kumo` extra and set `model="kumo-small"` as above. The weights are downloaded from their provider under a separate license, and a GPU is recommended.

## Reading the signs

| quantity | definition | positive value |
|---|---|---|
| `effect`, D | score with the full context minus score without the record | the record raises the score |
| `label_effect`, S | score if the record is labelled target minus score if it is labelled the other class | the target label gives the higher score |
| interaction, H | D at the query minus D at the alternative input | the record's effect is higher at the original query |

The score is the probability of `target_class`. Preprocessing stays fitted on the full context for D, S and H.

These rows come from a KUMO small run with 120 synthetic past cases, for an applicant with a score of 0.0543. Label 1 is a default.

| context record | label | D | S | score without the record |
|---|---|---|---|---|
| case-0087 | 1 | +0.0297 | +0.0303 | 0.0246 |
| case-0274 | 0 | +0.0053 | -0.0118 | 0.0490 |
| case-0307 | 1 | -0.0081 | -0.0125 | 0.0624 |

Case 0087 defaulted and raises the score. Case 0274 repaid and also raises it, and case 0307 defaulted and lowers it. The sign of D has to be measured because the label does not determine it.

## Arguments

`ContextEvidenceExplainer(estimator, *, target_class=None, method="exact", max_evaluations=100000)`

| argument | meaning |
|---|---|
| `estimator` | `FrozenEstimator` around a fitted binary `TFMClassifier`. Fine-tuned models and models with `input_representation` are refused. |
| `target_class` | Class whose probability is explained. `None` uses `classes_[1]`. |
| `method` | `"exact"` or `"screened"`, described below. |
| `max_evaluations` | Limit on query evaluations in one call, checked before the model runs. |

`fit()` takes no data. It binds the context the model already holds. If the model is fitted again, fit the explainer again.

`explain(X, *, top_k=5, query_ids=None, contrasts=None, include_features=False)`

| argument | meaning |
|---|---|
| `X` | Query rows with the model's columns. |
| `top_k` | The ledger lists up to this many records with D above zero and up to this many with D below zero, per query. |
| `query_ids` | Unique IDs, one per query. An ID that is also a context ID is refused. |
| `contrasts` | `{name: X_alt}`. Each `X_alt` has the same number of rows as `X`, in the same order. |
| `include_features` | Adds the feature values of the listed records to the ledger as text. |

Context IDs are the `sample_ids` given to the model's `fit`. Without IDs, positions are used, and `meta["context_ids_supplied"]` and `meta["query_ids_supplied"]` are False. Comparing reports requires both.

## Exact and screened

`method="exact"` deletes and relabels every record. With n queries, m records and c contrasts it needs `n * (m + 2) * (c + 2)` query evaluations. Use it for reported results.

`method="screened"` ranks records with KUMO gradients, then measures D and S exactly for a shortlist and a small random sample of other records. It requires a single-member float32 `kumo-small` model.

- `verified` marks the exact values. Elsewhere `effects` and `interactions` hold gradients, which approximate D and H, and `label_effects` is NaN.
- Every ledger row is verified. A record with a small gradient and a large effect can still be missed.
- `diagnostics` reports the gradient error on verified records and the largest exact effect in the random sample, `tail_audit_max_effect`. A large value there is a reason to run the exact method.

## Edited queries

```python
halved = X_new.assign(revolving_utilization=X_new["revolving_utilization"] / 2)
report = explainer.explain(X_new, query_ids=applicant_ids, contrasts={"half_utilization": halved})
report.interactions[:, :, 0]    # H for the first name in report.meta["contrast_names"]
report.contrast_baselines       # scores of the edited queries
```

The ledger gets one column per contrast, here `interaction[half_utilization]`. Edit related columns together so that the alternative remains a possible record.

## Groups of records

```python
groups = explainer.validate_groups(X_new, k=8, n_random=20, random_state=42)
groups.tables["groups"]
```

For each query, the `k` records with the largest positive D are removed together and the model is fitted again, including its preprocessing. The same is done for the `k` most negative. `n_random` control groups have the same size and class counts, and `random_state` sets their draws. Each query needs at least `k` effects of each sign.

`effect` is the full score minus the score after removal, and `sum_effects` is the sum of the single effects. In the KUMO run above, removing the four strongest positive records lowers the score from 0.0543 to 0.0024. `direction_ok` shows whether the score moved as the single effects suggested, and `beats_random_median` compares the change with the controls. The records were chosen for the same query, so beating random groups is expected and is a minimum check.

This method always measures exact effects first, also when the explainer is screened.

## Comparing contexts

```python
stability = compare_context_evidence([report_a, report_b], top_k=10)
stability.tables["stability"]    # one row per query
stability.tables["pairs"]        # one row per pair of contexts and query
```

`compare_context_evidence` is imported from `modeva_tfm`. The reports must be exact and come from the same model, seed and target class, with different contexts. Queries and records are matched by ID, so supply `sample_ids` and `query_ids` in every run. An ID must always refer to the same row.

A leading record can be absent from the other context, or present with a lower rank. The tables count these cases separately: `top_places`, `top_present` and `top_again` in `stability`. `recurrence` is computed over the records present in both contexts. `sign_agreement` covers all shared records, including those with very small effects.

## Saving

```python
report.save("evidence")
report = load_report("evidence")    # from modeva_tfm
```

A saved report contains the IDs and labels of all context records and a digest of each row's feature values. `include_features=True` also writes the feature values of the listed records. Store reports under the same rules as the source data.

## Limits

- The effects describe one fitted model with one context. Another sample of past cases can change both the score and the leading records, so compare several contexts before naming records in a conclusion.
- Effects do not add up to the score or to the effect of a group. Test groups directly.
- The leading records are not a sufficient replacement for the context. Keeping only those records is a different experiment.
- The effects do not identify causes of the outcome, and the score is not necessarily a calibrated probability.
- Effects near rounding error have no reliable sign.
