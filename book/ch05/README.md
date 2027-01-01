# Chapter 5. Time Series Forecasting and Conformal Prediction

Part II. Learning from Tables and Sequences · [All chapters](../README.md) · [Companion page](https://knowlytix.ai/books/notebooks/#chapter-5)

3 notebooks accompany this chapter. They are public adaptations on synthetic data and do not reproduce the results in the book. *Scope* states how each lab differs from the full study.

## Lab 09. Forecasting Electricity Load with Time Columns and Safe Lags

Section 5.1 · Day 2 · [Notebook](09-kumo-time-and-lags.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch05/09-kumo-time-and-lags.ipynb)

Turn an hourly load history into regression rows, keep every lag at or before the origin, and score one day of forecasts.

**Scope.** Uses a simulated load series and a small kernel-attention regressor in place of a pretrained tabular model, so the errors say nothing about a pretrained model's accuracy.

**MoDeVa Core.** `modeva_tfm.TabularForecaster`, `modeva_tfm.SeasonalNaiveForecaster`, `modeva_tfm.RollingOriginSplit`, `modeva_tfm.backtest`, `modeva_tfm.register_tabular_backend`, `modeva_tfm.testing.KernelBackend`

## Lab 10. A Small Patch Transformer and the Rolling Origin

Section 5.1 · Day 2 · [Notebook](10-chronos3.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch05/10-chronos3.ipynb)

Train a tiny quantile patch transformer on simulated series, freeze it, and compare its forecasts with two baselines at many origins.

**Scope.** The transformer has two small layers and is trained here on simulated series from the same family as the test series, so its results do not represent Chronos-3 or any released checkpoint.

**MoDeVa Core.** `modeva_tfm.TFMForecaster`, `modeva_tfm.TabularForecaster`, `modeva_tfm.SeasonalNaiveForecaster`, `modeva_tfm.RollingOriginSplit`, `modeva_tfm.backtest`, `modeva_tfm.register_forecast_backend`, `modeva_tfm.register_tabular_backend`, `modeva_tfm.testing.KernelBackend`

## Lab 11. Prediction Intervals That Hold within Groups

Section 5.2 · Day 2 · [Notebook](11-conditional-conformal.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch05/11-conditional-conformal.ipynb)

Calibrate 90% intervals for simulated branch cash demand, once for all rows and once per declared group, and compare coverage.

**Scope.** Uses simulated independent branch-days and small scikit-learn and kernel models in place of a pretrained tabular model; the calibration rule is the same, and it does not cover dependent forecast errors.

**MoDeVa Core.** `modeva_tfm.ConditionalConformalRegressor`, `modeva_tfm.SplitLedger`, `modeva_tfm.testing.KernelContextRegressor`

---

[Previous: Chapter 4](../ch04/README.md) · [Next: Chapter 6](../ch06/README.md)
