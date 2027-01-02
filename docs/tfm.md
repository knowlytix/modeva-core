# TFM Core for decisions and drift

`evaluate_decisions` applies a policy to class probabilities and scores the
resulting actions. `compare_decisions` estimates the difference between two such
reports. Both accept probabilities from any classifier.

```python
from modeva_tfm.evaluation import (
    ThresholdPolicy,
    compare_decisions,
    evaluate_decisions,
)
```

## Example

The example decides whether to water eight synthetic plants. The probabilities are
given, so no model is fitted or downloaded. Run the example from the repository root.

```bash
python examples/tfm/decisions.py
```

`ThresholdPolicy(0.25, "wait", "water")` waits when the probability of a dry plant
is below 0.25 and waters otherwise. The second policy uses a threshold of 0.50.
An unneeded watering costs 1 penalty point, and a missed dry plant costs 5.

| Policy | Mean cost |
| --- | ---: |
| Early watering, threshold 0.25 | 0.250 |
| Late watering, threshold 0.50 | 0.625 |
| **Difference, early minus late** | **-0.375** |

A negative cost difference favors the first report. The bootstrap interval contains
zero, so this small sample does not establish that early watering is better.

The policies are applied to the same plants, so the design is `"paired"`. It
requires the same `sample_ids` and outcomes in both reports. Use `"independent"`
for two separate cohorts. Results are stored as DataFrames in `report.tables`.

### Limitations

- The conclusion depends on the costs, which the user must justify.
- The bootstrap resamples rows. It does not account for dependence between rows or
  for uncertainty from model training.
- Choose a threshold on separate data. Reusing the evaluation data gives an
  optimistic result.

## Context evidence

From version 0.1.4, `ContextEvidenceExplainer` shows which labelled context records
raise or lower the score of one query in a binary `TFMClassifier`. See the
[context evidence guide](context-evidence.md), the
[example](../examples/tfm/context_evidence.py) and the
[installation commands](installation.md#tfm-014).

## Drift monitoring with `DriftMonitor`

```python
from modeva_tfm.shift import DriftMonitor
```

`DriftMonitor` sets alarm thresholds for drift statistics that are checked
repeatedly. Its `horizon` is the number of consecutive windows over which the risk
of any alarm is controlled, and `alpha` is the target risk.

- `fit` calibrates the thresholds on sequences without change.
- `backtest` measures false alarms on other sequences without change.
- `evaluate` reports alarms for one current sequence.

The thresholds are only as good as the null sequences. These sequences should be
numerous and representative of stable conditions. An alarm shows a change in the
monitored statistic. It does not show the cause or a loss of model performance, and
the absence of an alarm does not prove stability.
