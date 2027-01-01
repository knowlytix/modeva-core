# Chapter 9. Distribution Shift and Model Monitoring

Part III. Model Validation and Monitoring · [All chapters](../README.md) · [Companion page](https://knowlytix.ai/books/notebooks/#chapter-9)

3 notebooks accompany this chapter. They are public adaptations on synthetic data and do not reproduce the results in the book. *Scope* states how each lab differs from the full study.

## Lab 04. Measuring Three Kinds of Drift

Section 9.1 · Day 4 · [Notebook](04-measure-drift.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch09/04-measure-drift.ipynb)

Apply field-by-field measures and a period classifier to covariate shift, label shift and concept drift.

**Scope.** Period regions are formed on a kernel classifier's period score instead of the hidden layer of a pretrained tabular model.

**MoDeVa Core.** `modeva_gbdt.FANOVAGBDTClassifier`, `modeva_tfm.CovariateShiftDetector`, `modeva_tfm.testing.KernelContextClassifier`, `modeva_tfm.weakness.PSIBins`, `modeva_tfm.weakness.psi_profiles`

## Lab 05. When Does Drift Damage the Score?

Section 9.2 · Day 4 · [Notebook](05-drift-damage.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch09/05-drift-damage.ipynb)

Stress a frozen score with four kinds of drift, then locate the excess loss that concept drift creates.

**Scope.** A kernel regression replaces the pretrained tabular model inside the excess-loss detector, and outcomes are available at once.

**MoDeVa Core.** `modeva_gbdt.FANOVAGBDTClassifier`, `modeva_tfm.ExcessLossDetector`, `modeva_tfm.evaluation.reliability_table`, `modeva_tfm.testing.KernelContextRegressor`, `modeva_tfm.weakness.PSIBins`, `modeva_tfm.weakness.psi_profiles`

## Lab 06. Responding to Drift and Setting Alarm Thresholds

Section 9.3 · Day 4 · [Notebook](06-monitor-and-respond.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch09/06-monitor-and-respond.ipynb)

Match four responses to three kinds of drift, and calibrate a PSI alarm for a whole year of monthly looks.

**Scope.** Small synthetic cohorts and five repeated label samples are used; outcome delay is simulated as a fixed 12 months.

**MoDeVa Core.** `modeva_gbdt.FANOVAGBDTClassifier`, `modeva_tfm.LabelShiftCorrector`, `modeva_tfm.shift.DriftMonitor`, `modeva_tfm.shift.PSIMetric`, `modeva_tfm.shift.prior_odds_adjust`

---

[Previous: Chapter 8](../ch08/README.md) · [Next: Chapter 10](../ch10/README.md)
