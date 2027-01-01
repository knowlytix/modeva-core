# Chapter 11. Classification by Prompting

Part IV. Language Model · [All chapters](../README.md) · [Companion page](https://knowlytix.ai/books/notebooks/#chapter-11)

5 notebooks accompany this chapter. They are public adaptations on synthetic data and do not reproduce the results in the book. *Scope* states how each lab differs from the full study.

## Lab 01. Tokens and Next-Token Prediction in a Small Language Model

Section 11.1 · Day 5 · [Notebook](01-pretrained-slm.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch11/01-pretrained-slm.ipynb)

Learns byte-pair merges, trains a small language model on unlabeled text, and tests its next-token loss, its look-back property and its free-text answers.

**Scope.** A model of about one hundred thousand weights trained on synthetic text replaces the downloaded pretrained model, so its losses and answers describe this small model only.

## Lab 02. Preparing Complaint Data for a Fair Test

Section 11.2 · Day 5 · [Notebook](02-complaint-data.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch11/02-complaint-data.ipynb)

Turns an unbalanced complaint stream into four dated, balanced sets and tests them for copies, near-copies and lost text.

**Scope.** A synthetic stream and sets about one tenth of the size used in the book, with copies and renamed products planted on purpose.

**MoDeVa Core.** `modeva_tfm.evaluation.SplitLedger`

## Lab 03. A Prompted Baseline from Answer Probabilities

Section 11.3 · Day 5 · [Notebook](03-prompted-baseline.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch11/03-prompted-baseline.ipynb)

Reads eight product probabilities and the label mass at the answer position of a small language model, then studies its errors.

**Scope.** A small word-level language model trained in the notebook on synthetic text replaces the pretrained model, so the accuracy and bias shown are its own.

## Lab 03B. Prompt Optimization by Discovery

Section 11.4 · Day 5 · [Notebook](03b-prompt-discovery.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch11/03b-prompt-discovery.ipynb)

Runs a reflective and a blind prompt search with separate discovery, selection and assessment complaints, then measures the frozen choices once.

**Scope.** A small text model fitted in the notebook reads the prompts in place of a pretrained language model, and a rule-based program proposes the revisions; gains do not transfer to language models.

**MoDeVa Core.** `modeva_tfm.evaluation.SplitLedger`, `modeva_tfm.evaluation.TopClassPolicy`, `modeva_tfm.evaluation.compare_decisions`, `modeva_tfm.evaluation.evaluate_decisions`, `modeva_tfm.evaluation.referral_costs`

## Lab 04. Calibrated Decisions from Lettered Options

Section 11.5 · Day 5 · [Notebook](04-calibrated-decisions.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch11/04-calibrated-decisions.ipynb)

Reads lettered options in eight orders, removes letter and product preferences, calibrates the result, and compares the cost of acting with the cost of referral.

**Scope.** A fitted text model supplies the evidence, and letter and product preferences of known size are added to imitate a language model; the size of the gains is illustrative.

**MoDeVa Core.** `modeva_tfm.evaluation.TopClassPolicy`, `modeva_tfm.evaluation.compare_decisions`, `modeva_tfm.evaluation.evaluate_decisions`, `modeva_tfm.evaluation.expected_calibration_error`, `modeva_tfm.evaluation.referral_costs`, `modeva_tfm.evaluation.reliability_table`

---

[Previous: Chapter 10](../ch10/README.md) · [Next: Chapter 12](../ch12/README.md)
