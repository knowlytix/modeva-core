# Chapter 10. Fairness Assessment and Policy Evaluation

Part III. Model Validation and Monitoring · [All chapters](../README.md) · [Companion page](https://knowlytix.ai/books/notebooks/#chapter-10)

3 notebooks accompany this chapter. They are public adaptations on synthetic data and do not reproduce the results in the book. *Scope* states how each lab differs from the full study.

## Lab 07. The Adverse Impact Ratio and an Accurate Score

Section 10.1 · Day 4 · [Notebook](07-fairness-basics.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch10/07-fairness-basics.ipynb)

Compute approval-rate ratios, audit a credit score at several cut-offs and see how context weights change what a model is taught.

**Scope.** One synthetic group label tied to two fields stands in for real protected-class data, and the 0.9 limit is an exercise value, not a legal standard.

**MoDeVa Core.** `modeva_gbdt.FANOVAGBDTClassifier`, `modeva_tfm.FairnessAuditor`, `modeva_tfm.FairContextClassifier`, `modeva_tfm.FANOVAClassifier`, `modeva_tfm.testing.KernelContextRegressor`

## Lab 08. Searching for a Context That Narrows the Approval Gap

Section 10.2 · Day 4 · [Notebook](08-context-search.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch10/08-context-search.ipynb)

Fit an interpretable model on reweighted contexts and choose the most profitable policy that meets an approval-ratio requirement.

**Scope.** The functional ANOVA model is built on a small kernel regression instead of a pretrained tabular model, and it has no monotonicity constraints.

**MoDeVa Core.** `modeva_gbdt.FANOVAGBDTClassifier`, `modeva_tfm.FANOVAClassifier`, `modeva_tfm.FairContextClassifier`, `modeva_tfm.FairContextSearch`, `modeva_tfm.FairnessAuditor`, `modeva_tfm.evaluation.pareto_front`, `modeva_tfm.testing.KernelContextRegressor`

## Lab 09. Confirming the Policy on New Applicants and under Drift

Section 10.3 · Day 4 · [Notebook](09-confirm-under-drift.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch10/09-confirm-under-drift.ipynb)

Redraw the context, score new applicants and audit the frozen policy under four kinds of drift, without changing it.

**Scope.** The search of Lab 08 is repeated inside the notebook because files do not carry over, and a kernel-based functional ANOVA replaces the pretrained model.

**MoDeVa Core.** `modeva_gbdt.FANOVAGBDTClassifier`, `modeva_tfm.FANOVAClassifier`, `modeva_tfm.FairContextClassifier`, `modeva_tfm.FairContextSearch`, `modeva_tfm.FairnessAuditor`, `modeva_tfm.SplitLedger`, `modeva_tfm.testing.KernelContextRegressor`

---

[Previous: Chapter 9](../ch09/README.md) · [Next: Chapter 11](../ch11/README.md)
