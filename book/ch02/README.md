# Chapter 2. Probability Calibration and Decision Rules

Part I. Interpretable Predictive Models · [All chapters](../README.md) · [Companion page](https://knowlytix.ai/books/notebooks/#chapter-2)

3 notebooks accompany this chapter. They are public adaptations on synthetic data and do not reproduce the results in the book. *Scope* states how each lab differs from the full study.

## Lab 05. Population Calibration and the Lending Cut-off

Section 2.1 · Day 1 · [Notebook](05-population-calibration.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch02/05-population-calibration.ipynb)

Turn a boosted score into a population probability of default, then into a decision through the payoffs of lending.

**Scope.** Payoffs are one unit of margin against four of loss for every account, and calibration is studied on newly simulated applicants.

**MoDeVa Core.** `modeva_gbdt.FANOVASelectGBDTClassifier`, `modeva_gbdt.reliability_table`, `modeva_gbdt.plot_reliability`, `modeva_tfm.shift.prior_odds_adjust`, `modeva_tfm.LabelShiftCorrector`

## Lab 06. Explaining One Decline

Section 2.2 · Day 1 · [Notebook](06-applicant-explanations-and-aarc.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch02/06-applicant-explanations-and-aarc.ipynb)

Explain a declined application twice: against the average score, and against similar applicants who just pass.

**Scope.** Five groups of attributes, a prior-odds population scale and 20 redraws of simulated reference applicants.

**MoDeVa Core.** `modeva_gbdt.FANOVASelectGBDTClassifier`, `modeva_gbdt.FANOVASelectGBDTClassifier.predict_components`, `modeva_gbdt.FANOVASelectGBDTClassifier.shapley_values`, `modeva_gbdt.ReferenceContrastExplainer`, `modeva_gbdt.leaf_similarity`

## Lab 07. Finding Borrower Types with a Mixture of Experts

Section 2.3 · Day 1 · [Notebook](07-mixture-of-experts.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch02/07-mixture-of-experts.ipynb)

Let several monotone boosted experts share the scoring, describe their segments and check whether the blend keeps its directions.

**Scope.** The center search tries 12 candidates and the tuning grid has twelve settings, both smaller than in the book, and each expert has 120 trees.

**MoDeVa Core.** `modeva_gbdt.FANOVASelectGBDTClassifier`, `modeva_gbdt.FANOVAMoEClassifier`, `modeva_gbdt.search_centroids`, `modeva_gbdt.tune_mixture`, `modeva_gbdt.segment_psi`, `modeva_gbdt.SegmentProfiler`, `modeva_gbdt.plot_expert_effects`, `modeva_gbdt.monotonicity_certificate`, `modeva_tfm.shift.prior_odds_adjust`

---

[Previous: Chapter 1](../ch01/README.md) · [Next: Chapter 3](../ch03/README.md)
