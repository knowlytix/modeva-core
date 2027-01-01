# MoDeVa-GBDT Core

Build interpretable gradient-boosted trees and explain how individual features and feature pairs contribute to a prediction.

GBDT expresses a fitted model score as a baseline plus the effects of individual features and interactions between pairs of features. These contributions add up to the original score. You can also explain why a particular score differs from the average score of a reference group you select.

## Model structure

GBDT supports XGBoost, LightGBM and CatBoost. It uses functional analysis of variance (fANOVA) to decompose the fitted score exactly. Each component has mean zero under the product of the training marginals. Its variance share measures how much of the variation in the score it explains under that distribution.

## Core edition limits

The Core edition is limited to two-way interactions. A request that implies an interaction of three or more
features raises `ValueError`, and so does a fitted or loaded model that contains one, for example through
`backend_params`. Trees deeper than two are allowed when their interactions are restricted to pairs,
which is what the two-stage `FANOVASelect*` estimators do: a depth-2 screen picks the pairs, and the final trees
may use only those pairs. Linear-leaf trees (`FANOVALinearGBDT*`, LightGBM) are limited to depth 1, so their
components are main effects.

Mixtures of experts are included. `FANOVAMoEClassifier` and `FANOVAMoERegressor` combine K purified GBDT experts
through a gate on centroids, and every expert is held to the same two-way limit. The limit applies to each expert: the
gate weights also depend on the gate attributes, so the mixture's score can combine more than two attributes. `search_centroids`,
`select_gate_features` and `tune_mixture` search the gate, the gate attributes, and the number of experts and
temperature; `segment_psi` describes each segment by the population stability index of every attribute; and
`mixture_monotonicity` checks the mixture. `SegmentProfiler` compares one segment with all other rows: `plot_psi` ranks the
attributes by PSI and `plot_distribution` draws histograms and smoothed densities. `plot_gate`, `plot_expert_effects` (optionally against a single
model), `plot_segment_distributions`, `plot_centroid_search`, `plot_gate_selection`, `plot_mixture_tuning` and
`plot_mixture_monotonicity` draw the results.

`ReferenceContrastExplainer` explains why a case scores differently from a chosen reference population. `select` picks and
weights the references, by shared leaves (`leaf_similarity`), a custom similarity or given weights, and `explain` splits the
score difference into signed contributions of feature groups. The split is exact for the purified models; for any other
score it enumerates the groups, and it samples only on request.

Plot utilities work with any fitted model. `modeva_gbdt.style` holds the plot style (`figure`, `fmt`, `label`,
`reference_line` and the palette, such as `SERIES`), and `save_figure` writes a figure to PNG, SVG or PDF with kaleido (`pip install kaleido`).
`score_profile` and `plot_score_profile` trace the score of one row as one attribute moves, for several models and
scenarios; `plot_interaction_screen` draws the variance shares from `select_interactions` with noise levels and
selection flags; `reliability_table` and `plot_reliability` compare observed rates with predicted probabilities.

It is distributed as compiled wheels under the PolyForm Internal Use License 1.0.0 and builds on
[`modeva-tfm-core`](https://github.com/knowlytix/modeva-core), the Core edition of modeva-tfm, which pip
installs with it. Plotting (plotly) is included: every component plot, the main-effects grid and the effects report
work out of the box.

## System requirements

Use **64-bit CPython 3.12 or 3.13**. Python **3.13.5 is excluded on every platform**. For a new environment we recommend Python 3.12. Wheels are available for macOS 15 or later on Apple Silicon, Windows x64 and Linux on x86-64 or ARM64. Linux requires glibc 2.28 or later. On a Mac, use native ARM64 Python. Intel Macs and Python running under Rosetta are unsupported.

pip installs MoDeVa-TFM Core, NumPy, SciPy, pandas, scikit-learn, joblib and Plotly. Tree libraries are optional. On macOS, install the OpenMP runtime with `brew install libomp` before using XGBoost. Choose the `xgboost`, `lightgbm` or `catboost` extra for your model.

The CPU example passed with a 512 MiB RAM limit. We recommend 1 GiB of available RAM and 2 GiB of free disk space to get started. A fresh installation with default dependencies took 0.46 GiB on Linux ARM64 with Python 3.12. Allow extra space for optional packages, data and model weights. See the [installation guide](https://github.com/knowlytix/modeva-core/blob/main/docs/installation.md#system-requirements) for details.

The CPU examples need **no GPU or dedicated video memory**. For GPU workloads, install a [compatible PyTorch build](https://pytorch.org/get-started/locally/) first. Memory needs depend on model size, batch size and context length.

## Install

```bash
python -m pip install modeva-gbdt-core xgboost
```

The example uses XGBoost. Install LightGBM or CatBoost separately if required.

## Example

```python
from modeva_gbdt import FANOVAGBDTClassifier, FANOVASelectGBDTClassifier

# main effects and all pairs; non-decreasing in "utilization", non-increasing in "income"
m = FANOVAGBDTClassifier("xgboost", max_depth=2, monotonic_cst={"utilization": 1, "income": -1},
                         n_estimators=3000, early_stopping_rounds=100, random_state=0).fit(X, y)
m.effect_importance()            # variance share of every component
m.monotonicity_certificate_      # exact check of the constraints on the fitted score

# depth-2 screen selects pairs; final trees of depth 4 restricted to them
s = FANOVASelectGBDTClassifier("xgboost", screen_depth=2, final_depth=4, min_variance_share=0.001,
                               early_stopping_rounds=100, random_state=0).fit(X, y)
s.selected_interactions_
s.predict_components(X)          # per-row value of every component

from modeva_gbdt import plot_component, plot_main_effects
plot_main_effects(m, X=X)        # every main effect on one grid
plot_component(m, ("utilization", "income"), X=X)   # a pair as a heatmap
m.report(X, y)                   # effects report (variance shares by component and order)
```

## License

PolyForm Internal Use License 1.0.0; see `LICENSE-PolyForm-Internal-Use-1.0.0.md` and `NOTICE` in the wheel's metadata. It allows any organization, commercial ones included, to use the software for its internal business operations, and does not allow redistribution. Higher-order interactions and the other Pro features are in modeva-gbdt Pro, which is free for noncommercial use under the PolyForm Noncommercial License 1.0.0; commercial use of Pro requires a commercial license.
