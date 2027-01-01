# Chapter 3. Attention and In-Context Learning

Part II. Learning from Tables and Sequences · [All chapters](../README.md) · [Companion page](https://knowlytix.ai/books/notebooks/#chapter-3)

3 notebooks accompany this chapter. They are public adaptations on synthetic data and do not reproduce the results in the book. *Scope* states how each lab differs from the full study.

## Lab 01. Attention as a Kernel-Weighted Average

Section 3.1 · Day 2 · [Notebook](01-attention-as-kernel.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch03/01-attention-as-kernel.ipynb)

Compute attention weights by hand, vary the temperature, and learn a similarity from data.

**Scope.** The values averaged here are observed outcomes; in a pretrained network they are learned vectors passed through many layers.

**MoDeVa Core.** `modeva_tfm.temporal.attention.by_value`, `modeva_tfm.temporal.attention.pool`

## Lab 02. In-Context Learning and Residual Attention

Section 3.2 · Day 2 · [Notebook](02-icl-and-residual-attention.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch03/02-icl-and-residual-attention.ipynb)

Change a task by changing its labels, then correct a smoother with its own residuals.

**Scope.** A fixed similarity rule stands in for a pretrained network, so the lab shows the principle of in-context learning and not the accuracy of a large model.

**MoDeVa Core.** `modeva_tfm.temporal.attention.by_value`, `modeva_tfm.temporal.attention.pool`

## Lab 03. Inside a Tabular In-Context Model

Section 3.3 · Day 2 · [Notebook](03-kumo-architecture-and-icl.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch03/03-kumo-architecture-and-icl.ipynb)

Pretrain a small tabular transformer on invented tables and apply it to simulated credit data.

**Scope.** The network has about 45 thousand parameters and learns from simple invented tables in seconds; the book studies a far larger pretrained model, so the scores here say nothing about that model.

**MoDeVa Core.** `modeva_tfm.make_credit_bureau`, `modeva_gbdt.FANOVAGBDTClassifier`

---

[Previous: Chapter 2](../ch02/README.md) · [Next: Chapter 4](../ch04/README.md)
