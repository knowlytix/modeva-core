# Chapter 13. Retrieval-Augmented Generation

Part IV. Language Model · [All chapters](../README.md) · [Companion page](https://knowlytix.ai/books/notebooks/#chapter-13)

2 notebooks accompany this chapter. They are public adaptations on synthetic data and do not reproduce the results in the book. *Scope* states how each lab differs from the full study.

## Lab 01. Can the reply to a customer be defended?

Section 13.1 · Day 6 · [Notebook](01-customer-questions.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch13/01-customer-questions.ipynb)

Trace a customer decision through linked rules and compare replies written with and without those rules.

**Scope.** Uses an invented 26-sentence rule book and 15 replies written by hand for teaching instead of recorded model replies, so the counts show the checking method and say nothing about any model.

**MoDeVa Core.** `modeva_gms.harness.diagnosis.diagnose_answer`

## Lab 02. Finding the rules that a question needs

Section 13.2 · Day 6 · [Notebook](02-dense-retrieval.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch13/02-dense-retrieval.ipynb)

Fit small text embeddings, rank 26 rules by cosine and measure how many required rules reach the reader.

**Scope.** Fits 12-number embeddings by latent semantic analysis on a small text instead of using a pretrained sentence model, so the ranks illustrate dense search and do not predict the ranks of a larger model.

**MoDeVa Core.** `modeva_gms.harness.diagnosis.diagnose_answer`

---

[Previous: Chapter 12](../ch12/README.md) · [Next: Chapter 14](../ch14/README.md)
