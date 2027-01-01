# Chapter 20. Independent Evaluation and Authorization of Actions

Part VI. Governed Agents · [All chapters](../README.md) · [Companion page](https://knowlytix.ai/books/notebooks/#chapter-20)

2 notebooks accompany this chapter. They are public adaptations on synthetic data and do not reproduce the results in the book. *Scope* states how each lab differs from the full study.

## Lab 10. What Domain Knowledge Adds to a Search

Section 20.1 · Day 7 · [Notebook](10-what-the-model-adds.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch20/10-what-the-model-adds.ipynb)

Compare six ways of proposing credit recipes over repeated runs, with a binomial check and a profit and fairness frontier.

**Scope.** A scripted analyst written by the author stands in for the language model, so the results describe the script and not any model.

**MoDeVa Core.** `modeva_gbdt.FANOVAGBDTClassifier`, `modeva_tfm.FairnessAuditor`, `modeva_tfm.evaluation.calibration_gap`, `modeva_tfm.evaluation.dominance_counts`, `modeva_tfm.evaluation.pareto_front`

## Lab 11. Confirm a Credit Model and Authorize Its Launch

Section 20.2 · Day 7 · [Notebook](11-confirm-and-launch.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch20/11-confirm-and-launch.ipynb)

Test a selected credit plan on new applicants, issue one certificate and allow, deny or escalate its launch.

**Scope.** The permission check is a small in-memory teaching version, not a production control, and the new applicants are simulated.

**MoDeVa Core.** `modeva_gbdt.FANOVAGBDTClassifier`, `modeva_tfm.FairnessAuditor`, `modeva_tfm.evaluation.calibration_gap`

---

[Previous: Chapter 19](../ch19/README.md)
