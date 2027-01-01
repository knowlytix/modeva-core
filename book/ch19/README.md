# Chapter 19. The Discovery Loop for Governed Agents

Part VI. Governed Agents · [All chapters](../README.md) · [Companion page](https://knowlytix.ai/books/notebooks/#chapter-19)

5 notebooks accompany this chapter. They are public adaptations on synthetic data and do not reproduce the results in the book. *Scope* states how each lab differs from the full study.

## Lab 05. The Champion and the Recipe

Section 19.1 · Day 7 · [Notebook](05-champion-and-recipe.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch19/05-champion-and-recipe.ipynb)

Measure a credit model's profit and approval ratio, find the region behind its errors, and define what a search may change.

**Scope.** Uses a synthetic population and a boosted additive model, so the figures differ from the full study.

**MoDeVa Core.** `modeva_gbdt.FANOVAGBDTClassifier`, `modeva_tfm.evaluation.ThresholdPolicy`, `modeva_tfm.evaluation.calibration_gap`, `modeva_tfm.evaluation.evaluate_decisions`

## Lab 06. From Policy Text to Rules the Search Must Obey

Section 19.2 · Day 7 · [Notebook](06-policy-graph-and-rules.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch19/06-policy-graph-and-rules.ipynb)

Turn a bank policy into a reviewed statement graph and exact rules, then test credit plans against them.

**Scope.** Uses a short fictional policy and extracted statements written by the author in place of a language model's output.

**MoDeVa Core.** `modeva_gbdt.FANOVAGBDTClassifier`, `modeva_gms.discovery.ontodisc.assertions.review_assertion_store`, `modeva_gms.knowledge.graph_builder.coverage`, `modeva_gms.knowledge.graph_builder.edges`, `modeva_gms.knowledge.graph_builder.import_statements`, `modeva_tfm.FairnessAuditor`, `modeva_tfm.evaluation.calibration_gap`

## Lab 07. One Round of the Search Loop

Section 19.3 · Day 7 · [Notebook](07-one-round-of-the-loop.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch19/07-one-round-of-the-loop.ipynb)

Score credit plans over five scenarios, draw a parent by coverage and run a random proposer under fixed rules.

**Scope.** Uses a smaller set of controls and a boosted additive model on synthetic applicants.

**MoDeVa Core.** `modeva_gbdt.FANOVAGBDTClassifier`, `modeva_tfm.evaluation.calibration_gap`

## Lab 08. A Language Model as the Proposer

Section 19.4 · Day 7 · [Notebook](08-qwen4-proposer.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch19/08-qwen4-proposer.ipynb)

Give a proposer the measured evidence, check the numbers it cites and test one of its claims by measurement.

**Scope.** The replies are illustrative text written by the author and no language model is run, so the lab shows the procedure and not a model's skill.

**MoDeVa Core.** `modeva_gbdt.FANOVAGBDTClassifier`, `modeva_tfm.evaluation.calibration_gap`

## Lab 09. Bayesian Optimization of the Credit Recipe

Section 19.5 · Day 7 · [Notebook](09-bayesian-optimization.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch19/09-bayesian-optimization.ipynb)

Work one optimizer step by hand, then let it search credit recipes from scores alone.

**Scope.** Uses a compact tree-structured Parzen estimator that treats controls separately, in place of a full optimization library.

**MoDeVa Core.** `modeva_gbdt.FANOVAGBDTClassifier`, `modeva_tfm.evaluation.calibration_gap`

---

[Previous: Chapter 18](../ch18/README.md) · [Next: Chapter 20](../ch20/README.md)
