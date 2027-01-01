# Chapter 4. Context Selection and Model Adaptation

Part II. Learning from Tables and Sequences · [All chapters](../README.md) · [Companion page](https://knowlytix.ai/books/notebooks/#chapter-4)

5 notebooks accompany this chapter. They are public adaptations on synthetic data and do not reproduce the results in the book. *Scope* states how each lab differs from the full study.

## Lab 04. Choosing a Context for Credit Decisions

Section 4.1 · Day 2 · [Notebook](04-context-selection.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch04/04-context-selection.ipynb)

Compare random, stratified and searched contexts, and follow one applicant across redraws.

**Scope.** A Gaussian-kernel classifier stands in for a pretrained in-context model, so the amount of variation shown belongs to the kernel model.

**MoDeVa Core.** `modeva_tfm.ContextSelector`, `modeva_tfm.ContextStability`, `modeva_tfm.RandomBlockClassifier`, `modeva_tfm.make_credit_bureau`, `modeva_tfm.testing.KernelContextClassifier`

## Lab 05. Which Past Applicants Moved a Prediction?

Section 4.2 · Day 2 · [Notebook](05-deletion-and-gradient.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch04/05-deletion-and-gradient.ipynb)

Measure the influence of context records by deletion and by gradient, and see where the two differ.

**Scope.** Deletion and gradients are computed for a kernel classifier, where both can be checked by formula; deep in-context models need their own gradient definition.

**MoDeVa Core.** `modeva_tfm.ContextInfluenceExplainer`, `modeva_tfm.make_credit_bureau`, `modeva_tfm.temporal.attention.by_value`, `modeva_tfm.temporal.attention.pool`, `modeva_tfm.testing.KernelContextClassifier`

## Lab 06. Functional ANOVA Fitted Directly

Section 4.3 · Day 2 · [Notebook](06-fanova-direct.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch04/06-fanova-direct.ipynb)

Fit curves and one pair surface, purify them, and read variance shares and Shapley values.

**Scope.** Random Fourier features replace the hidden layer of a pretrained model as the source of the curves, and the three features are synthetic.

**MoDeVa Core.** `modeva_tfm.FANOVADirectRegressor`, `modeva_tfm.fanova_shapley_values`, `modeva_tfm.interpretable.grid.tensor_purify`, `modeva_tfm.interpretable.grid.tensor_variance`, `modeva_tfm.testing.FourierFeatureRegressor`

## Lab 07. Functional ANOVA Stored as Tables

Section 4.3 · Day 2 · [Notebook](07-fanova-projection.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch04/07-fanova-projection.ipynb)

Store a fitted model as curves and a surface on a grid, reload it, and compare it with boosted trees.

**Scope.** Random Fourier features replace the hidden layer of a pretrained model as the source of the curves, and the three features are synthetic.

**MoDeVa Core.** `modeva_tfm.FANOVARegressor`, `modeva_tfm.fanova_shapley_values`, `modeva_tfm.load_interpretable_model`, `modeva_tfm.testing.FourierFeatureRegressor`, `modeva_gbdt.FANOVAGBDTRegressor`

## Lab 08. When Fine-Tuning Helps

Section 4.4 · Day 2 · [Notebook](08-fine-tuning.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch04/08-fine-tuning.ipynb)

Fine-tune a small in-context model on a table it reads badly, then on simulated credit data.

**Scope.** A network of about 45 thousand parameters replaces the large pretrained model, and the checkerboard is a two-class, two-by-two version, so the size of the gains does not transfer.

**MoDeVa Core.** `modeva_tfm.FineTuning`, `modeva_tfm.make_credit_bureau`

---

[Previous: Chapter 3](../ch03/README.md) · [Next: Chapter 5](../ch05/README.md)
