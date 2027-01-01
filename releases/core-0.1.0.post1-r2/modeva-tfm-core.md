# MoDeVa-TFM Core

Use tabular and time-series foundation models to make interpretable predictions, identify model weaknesses and evaluate decision policies.

TFM creates named features from event histories and helps select which records a foundation model uses as context. You can examine how features influence a prediction, find groups for which predictions are less reliable and compare potential corrections. To assess a decision policy, specify the costs of possible outcomes and compare the actions that different thresholds would produce.

The package includes context selection, drift monitoring, uncertainty estimates and model distillation. Import it as `modeva_tfm`.

## Core edition limits

| Area | Core | Pro |
|---|---|---|
| fANOVA interactions | main effects and two-way interactions; a saved model with a three-way term cannot be loaded | up to three-way |
| Context selection (`RandomBlock*`, `ContextSelector`, `ContextStability`) | contexts of at most 6,000 rows; at most 20,000 candidate rows (larger pools are sampled down); for `RandomBlock*`, at most 8 blocks per search batch and blocks of at most 128 rows | no limits |
| Context fairness (`FairContextClassifier`, `FairContextSearch`) | contexts of at most 6,000 rows; pools of at most 20,000 rows (larger pools are refused) | no limits |
| Weakness detection and shift regions | at most 4 clusters | no limit |
| Foundation models | KUMO small (tabular); Chronos-3 tiny (time series) | also TabICL v2, TabDPT, Mitra-v2, KUMO Forecast, Timestral, Chronos-2 and the larger Chronos-3 models |
| Distillation | `DistilledStudent` of width at most 256, depth at most 2, at most 2,000 steps; no label fine-tuning | larger students, label fine-tuning, `FrozenMemoryFineTuner` |

A request above a limit raises `ValueError`; a request exactly at a limit is accepted, and nothing is silently
clamped. The one exception is the candidate pool of `RandomBlock*`, `ContextSelector` and `ContextStability`: with more than
20,000 candidate rows they draw from a seeded random sample of 20,000 (`candidates_sampled_` and `n_candidates_` record it).

## System requirements

Use **64-bit CPython 3.12 or 3.13**. Python **3.13.5 is excluded on every platform**. For a new environment we recommend Python 3.12. Wheels are available for macOS 15 or later on Apple Silicon, Windows x64 and Linux on x86-64 or ARM64. Linux requires glibc 2.28 or later. On a Mac, use native ARM64 Python. Intel Macs and Python running under Rosetta are unsupported.

pip installs NumPy, SciPy, pandas, scikit-learn and Plotly. The optional `temporal`, `kumo` and `chronos3` backends also use PyTorch.

The CPU example passed with a 512 MiB RAM limit. We recommend 1 GiB of available RAM and 2 GiB of free disk space to get started. A fresh installation with default dependencies took 0.46 GiB on Linux ARM64 with Python 3.12. Allow extra space for optional packages, data and model weights. See the [installation guide](https://github.com/knowlytix/modeva-core/blob/main/docs/installation.md#system-requirements) for details.

The CPU examples need **no GPU or dedicated video memory**. For GPU workloads, install a [compatible PyTorch build](https://pytorch.org/get-started/locally/) first. Memory needs depend on model size, batch size and context length.

In a Kumo Small context selection test with 6,000 selected rows and 20,000 candidates, PyTorch allocated a peak of 408 MiB and reserved 490 MiB on an NVIDIA GB10 with shared memory. These figures exclude driver overhead and do not establish a minimum GPU size.

## Install

```bash
python -m pip install modeva-tfm-core
```

Use the `kumo`, `chronos3`, `temporal`, `constraints` and `screening` extras for the corresponding optional backends.

## Example

```python
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.frozen import FrozenEstimator
from modeva_tfm import FANOVARegressor, TFMRegressor, WeaknessDetector

base = GradientBoostingRegressor().fit(X_train, y_train)
wd = WeaknessDetector(FrozenEstimator(base), TFMRegressor(model="kumo-small"), n_regions=4, random_state=1)
wd.fit(X_diag, y_diag)
wd.discovery_regions_.to_frame()             # clusters ranked by calibrated width

gam = FANOVARegressor(TFMRegressor(model="kumo-small"), random_state=0).fit(X_train, y_train)
gam.predict_components(X_test).to_frame()    # intercept, main effects, pairs; sums to predict
```

```python
from modeva_tfm import TFMForecaster

forecaster = TFMForecaster(model="chronos-3-tiny")
```

### Stratified context search

For an imbalanced target, `RandomBlockClassifier(stratify_target=True)` keeps the class shares of the candidate rows in
every context the search proposes: the initial contexts, the random restarts and the block replacements, not only the
first draw. `target_tolerance` allows each class count to differ from its intended count by that share of the context;
0 (default) keeps the counts exactly, up to rounding.

```python
from modeva_tfm import RandomBlockClassifier, TFMClassifier

search = RandomBlockClassifier(TFMClassifier(model="kumo-small", random_state=0),   # Core defaults: 1,024 rows, 8 blocks
                               stratify_target=True, target_tolerance=0.0, random_state=0)
search.fit(X_train, y_train, eval_set=(X_val, y_val))
search.report().to_frame("composition")      # candidate, intended and observed rows per class

largest = RandomBlockClassifier(TFMClassifier(model="kumo-small", random_state=0), context_size=6000,
                                initial_block_fraction=0.02, stratify_target=True, target_tolerance=0.005)
```

Core limits the first block, `ceil(initial_block_fraction * context_size)`, to 128 rows; later blocks are never larger.
The default fraction 0.125 reaches that limit at 1,024 rows, so a larger context needs a smaller fraction: 0.02 gives a
first block of 120 rows at 6,000. Stratification does not change this limit. With more than 20,000 candidate rows, the
class shares are those of the 20,000 sampled rows, a sample that is itself stratified by class where possible.
Stratification is off by default, does not calibrate probabilities and need not lower the loss.

## License

The Core edition is free for internal use. PolyForm Internal Use License 1.0.0; see `LICENSE-PolyForm-Internal-Use-1.0.0.md` and `NOTICE` in the wheel's metadata. It allows any organization, commercial ones included, to use the software for its internal business operations, and does not allow redistribution. The Pro edition lifts the limits above; it is free for noncommercial use under the PolyForm Noncommercial License 1.0.0, and commercial use of Pro requires a commercial license. The foundation-model
weights are downloaded from their providers under their own licenses.
