# Chapter 7. Generative Models for Event Sequences

Part II. Learning from Tables and Sequences · [All chapters](../README.md) · [Companion page](https://knowlytix.ai/books/notebooks/#chapter-7)

5 notebooks accompany this chapter. They are public adaptations on synthetic data and do not reproduce the results in the book. *Scope* states how each lab differs from the full study.

## Lab 07. Card Transactions as Tokens

Section 7.1 · Day 3 · [Notebook](07-transactions-to-tokens.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch07/07-transactions-to-tokens.ipynb)

Turn simulated card events into tokens and measure a count model against the exact next-token forecast.

**Scope.** Uses 12 events per customer and fewer bins than the book's 24-event study.

## Lab 08. Causal Attention over Earlier Tokens

Section 7.2 · Day 3 · [Notebook](08-causal-attention.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch07/08-causal-attention.ipynb)

Compute one attention head by hand and test that no prediction reads a later token.

**Scope.** Examines an untrained two-block model on the first three events of two simulated customers.

## Lab 09. Training a Small Generative Transformer

Section 7.3 · Day 3 · [Notebook](09-train-and-check-gpt.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch07/09-train-and-check-gpt.ipynb)

Train a small transformer on card histories and compare its loss by field with the exact forecast.

**Scope.** Trains a narrower model for fewer updates on shorter histories than the book's study.

## Lab 10. Generating Card Histories and Reusing Past Work

Section 7.4 · Day 3 · [Notebook](10-generate-and-cache.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch07/10-generate-and-cache.ipynb)

Write the second half of card histories, check them against the planted rules, and reuse stored keys and values.

**Scope.** Writes six events after six real ones with a small model trained in the notebook.

## Lab 11. Fraud Scores from Learned Summaries and from a Generative Transformer

Section 7.5 · Day 3 · [Notebook](11-fraud-gpt-against-heads.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch07/11-fraud-gpt-against-heads.ipynb)

Compare fraud scores from learned summaries and a fine-tuned transformer, then swap two events to test the order.

**Scope.** Uses fewer customers, events and label draws than the book, and omits the pretrained tabular model.

**MoDeVa Core.** `modeva_tfm.HeadModel`, `modeva_gbdt.FANOVAGBDTClassifier`

---

[Previous: Chapter 6](../ch06/README.md) · [Next: Chapter 8](../ch08/README.md)
