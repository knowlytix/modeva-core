# Chapter 6. Feature Learning from Event Histories

Part II. Learning from Tables and Sequences · [All chapters](../README.md) · [Companion page](https://knowlytix.ai/books/notebooks/#chapter-6)

6 notebooks accompany this chapter. They are public adaptations on synthetic data and do not reproduce the results in the book. *Scope* states how each lab differs from the full study.

## Lab 01. Every History Summary Is a Weighted Sum

Section 6.1 · Day 3 · [Notebook](01-histories-and-fixed-heads.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch06/01-histories-and-fixed-heads.ipynb)

Compute means, extremes, changes, counts, recency and runs from one six-month history by changing only the rule for the weights.

**Scope.** The customer portfolio is a small simulation with four chosen rules; it checks the calculations and is not evidence about real borrowers.

**MoDeVa Core.** `modeva_tfm.FixedHeads`, `modeva_tfm.temporal.constraint_table`, `modeva_tfm.temporal.attention.window`, `modeva_tfm.temporal.attention.by_value`, `modeva_tfm.temporal.attention.fixed`, `modeva_tfm.temporal.attention.gate`, `modeva_tfm.temporal.attention.last`, `modeva_tfm.temporal.attention.first`, `modeva_tfm.temporal.attention.run`, `modeva_tfm.temporal.attention.since`, `modeva_tfm.temporal.attention.months_back`, `modeva_tfm.temporal.attention.pool`

## Lab 02. Learning Windows and Thresholds from Default Flags

Section 6.2 · Day 3 · [Notebook](02-learned-temporal-heads.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch06/02-learned-temporal-heads.ipynb)

Fit a logistic model whose history windows and thresholds are estimated from default outcomes, then compare them with the rules that generated the data.

**Scope.** Uses 10,000 simulated customers, four fields and a short penalty grid on a CPU; the full study uses a larger portfolio and a wider search.

**MoDeVa Core.** `modeva_tfm.HeadModel`, `modeva_tfm.FixedHeads`

## Lab 03. Conditions That Must Hold in the Same Month

Section 6.2 · Day 3 · [Notebook](03-pair-heads-and-interactions.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch06/03-pair-heads-and-interactions.ipynb)

Show why two separate counts miss a joint condition, then learn a product of two gates and follow it month by month for one customer.

**Scope.** Uses 10,000 simulated customers and one declared pair of fields, where the full study searches every pair in a larger portfolio.

**MoDeVa Core.** `modeva_tfm.HeadModel`

## Lab 04. Reading a History Score Term by Term

Section 6.3 · Day 3 · [Notebook](04-interpretation-and-model-handoff.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch06/04-interpretation-and-model-handoff.ipynb)

Split each customer's log-odds into named history terms, compare them with the true drivers, and test whether free-form attention adds anything.

**Scope.** Uses 10,000 simulated customers and one pair of fields; comparison with true terms is possible only because the data are simulated.

**MoDeVa Core.** `modeva_tfm.HeadModel`

## Lab 05. Passing Learned History Summaries to Gradient Boosting

Section 6.3 · Day 3 · [Notebook](05-temporal-features-into-gbdt-core.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch06/05-temporal-features-into-gbdt-core.ipynb)

Learn history summaries on one group of customers, fit boosted trees on another, and compare them with raw months and hand-made summaries.

**Scope.** Uses 13,000 simulated customers, one pair of fields and one split; the ranking of the tables can change with another sample.

**MoDeVa Core.** `modeva_tfm.HeadModel`, `modeva_tfm.FixedHeads`, `modeva_tfm.SplitLedger`, `modeva_gbdt.FANOVAGBDTClassifier`

## Lab 06. Transactions That Arrive at Irregular Times

Section 6.4 · Day 3 · [Notebook](06-irregular-time-and-regression.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch06/06-irregular-time-and-regression.ipynb)

Predict spending in the last 24 hours with weights based on transaction position and then on elapsed time, and read the learned window.

**Scope.** Uses 6,000 simulated card histories with 20 transactions each and a target built from one time window; real targets may need several windows.

**MoDeVa Core.** `modeva_tfm.HeadRegressor`

---

[Previous: Chapter 5](../ch05/README.md) · [Next: Chapter 7](../ch07/README.md)
