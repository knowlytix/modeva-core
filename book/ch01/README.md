# Chapter 1. Interpretable Gradient Boosting Model

Part I. Interpretable Predictive Models · [All chapters](../README.md) · [Companion page](https://knowlytix.ai/books/notebooks/#chapter-1)

4 notebooks accompany this chapter. They are public adaptations on synthetic data and do not reproduce the results in the book. *Scope* states how each lab differs from the full study.

## Lab 01. The Credit Decision and Its Data

Section 1.1 · Day 1 · [Notebook](01-credit-decision-and-data.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch01/01-credit-decision-and-data.ipynb)

Build a balanced credit sample, fit a first logistic score and bring its probabilities back to the population.

**Scope.** Uses 70,000 newly simulated applicants with nine attributes instead of the book's larger population and thirteen attributes, so the numbers differ from the book.

**MoDeVa Core.** `modeva_tfm.SplitLedger`, `modeva_tfm.shift.prior_odds_adjust`

## Lab 02. How Gradient Boosting Builds a Credit Score

Section 1.2 · Day 1 · [Notebook](02-how-gradient-boosting-builds-a-score.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch01/02-how-gradient-boosting-builds-a-score.ipynb)

Compute one boosted leaf by hand, rebuild a fitted score from its trees and choose depth and learning rate.

**Scope.** The grid covers four depths and two learning rates; Core fits depths one and two, and XGBoost is called directly for depths four and six.

**MoDeVa Core.** `modeva_gbdt.FANOVAGBDTClassifier`, `modeva_gbdt.FANOVAGBDTClassifier.native_decision_function`, `modeva_tfm.shift.prior_odds_adjust`

## Lab 03. Interactions and Purification: The Score as Curves and Pairs

Section 1.3 · Day 1 · [Notebook](03-interactions-purification.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch01/03-interactions-purification.ipynb)

Divide a boosted score into main effects and pairs, see how the reference changes the division, and keep only useful pairs.

**Scope.** A single variance-share threshold selects the pairs on newly simulated data with nine attributes; the book studies more attributes and candidate pairs.

**MoDeVa Core.** `modeva_gbdt.FANOVATables`, `modeva_gbdt.FANOVAGBDTClassifier`, `modeva_gbdt.FANOVASelectGBDTClassifier`, `modeva_gbdt.select_interactions`, `modeva_gbdt.plot_main_effects`, `modeva_gbdt.plot_component`, `modeva_tfm.shift.prior_odds_adjust`

## Lab 04. Monotonicity and Constraints: Checking the Score's Direction

Section 1.4 · Day 1 · [Notebook](04-monotonicity-and-constraints.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch01/04-monotonicity-and-constraints.ipynb)

Test whether a credit score moves the expected way at every threshold, handle the never-late code and build directions into the trees.

**Scope.** Nine directions are checked on simulated data, with 1,000 random what-if applicants per attribute and 300 bootstrap draws instead of the book's larger checks.

**MoDeVa Core.** `modeva_gbdt.FANOVASelectGBDTClassifier`, `modeva_gbdt.monotonicity_certificate`, `modeva_gbdt.score_profile`, `modeva_gbdt.plot_score_profile`

---

[Next: Chapter 2](../ch02/README.md)
