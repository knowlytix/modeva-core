# Chapter 8. Weakness Detection and Repair

Part III. Model Validation and Monitoring · [All chapters](../README.md) · [Companion page](https://knowlytix.ai/books/notebooks/#chapter-8)

3 notebooks accompany this chapter. They are public adaptations on synthetic data and do not reproduce the results in the book. *Scope* states how each lab differs from the full study.

## Lab 01. Applicant Roles and a Baseline Credit Score

Section 8.1 · Day 4 · [Notebook](01-roles-and-baseline.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch08/01-roles-and-baseline.ipynb)

Give each applicant sample one job, then fit, calibrate and measure an additive credit score.

**Scope.** A five-field synthetic population and a 150-tree score replace the larger credit study, so the numbers differ from the book.

**MoDeVa Core.** `modeva_gbdt.FANOVAGBDTClassifier`, `modeva_tfm.SplitLedger`, `modeva_tfm.evaluation.ThresholdPolicy`, `modeva_tfm.evaluation.evaluate_decisions`, `modeva_tfm.evaluation.reliability_table`

## Lab 02. Finding a Weak Region and Confirming It

Section 8.2 · Day 4 · [Notebook](02-find-weak-regions.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch08/02-find-weak-regions.ipynb)

Search for a group of applicants with high loss, confirm it on new applicants and split its loss into noise and avoidable error.

**Scope.** A small kernel regression replaces the pretrained tabular model as the diagnostic, and regions are formed on its predicted loss instead of its hidden layer.

**MoDeVa Core.** `modeva_gbdt.FANOVAGBDTClassifier`, `modeva_tfm.WeaknessDetector`, `modeva_tfm.testing.KernelContextRegressor`

## Lab 03. Testing a Model Repair with a Rule Fixed in Advance

Section 8.3 · Day 4 · [Notebook](03-test-repairs.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch08/03-test-repairs.ipynb)

Compare two challengers with the score in every region, correct for eight tests and check the verdict once on audit applicants.

**Scope.** A kernel classifier replaces the pretrained tabular challenger, and the regions come from a kernel diagnostic model.

**MoDeVa Core.** `modeva_gbdt.FANOVAGBDTClassifier`, `modeva_tfm.WeaknessDetector`, `modeva_tfm.RegionModelComparison`, `modeva_tfm.testing.KernelContextClassifier`, `modeva_tfm.testing.KernelContextRegressor`

---

[Previous: Chapter 7](../ch07/README.md) · [Next: Chapter 9](../ch09/README.md)
