# Chapter 12. Language Model Fine-Tuning and Evaluation

Part IV. Language Model · [All chapters](../README.md) · [Companion page](https://knowlytix.ai/books/notebooks/#chapter-12)

5 notebooks accompany this chapter. They are public adaptations on synthetic data and do not reproduce the results in the book. *Scope* states how each lab differs from the full study.

## Lab 05. Count the Loss on the Answer Only

Section 12.1 · Day 5 · [Notebook](05-sft-data.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch12/05-sft-data.ipynb)

Build fine-tuning records for complaint classification and verify that only answer tokens teach the model.

**Scope.** Synthetic phrase-based complaints, six products and a two-block GPT pretrained in the notebook replace real complaints and a large pretrained model.

## Lab 06. Train a Low-Rank Correction beside Frozen Weights

Section 12.2 · Day 5 · [Notebook](06-lora-sft.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch12/06-lora-sft.ipynb)

Fine-tune a small GPT to name the product in a complaint by training only LoRA adapters.

**Scope.** Rank-4 adapters on a two-block GPT with 1,200 synthetic complaints replace rank-8 adapters on a large pretrained model.

## Lab 07. Read the Product from the Hidden State

Section 12.3 · Day 5 · [Notebook](07-classifier-heads.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch12/07-classifier-heads.ipynb)

Compare a linear probe on a frozen GPT with joint training of its last block and a classification head.

**Scope.** A 64-number hidden state from a two-block GPT trained in the notebook replaces the much wider state of a large pretrained model.

## Lab 08. Judge Every Route on Later Complaints

Section 12.4 · Day 5 · [Notebook](08-evaluate-routes.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch12/08-evaluate-routes.ipynb)

Calibrate four classification routes, compare them with paired intervals and refer uncertain complaints to a person.

**Scope.** Four routes are compared on a tiny GPT and synthetic complaints; the book's separate readout of the untrained model is omitted, and the near-copies are planted.

## Lab 09. Teach a Preference between Two Answers

Section 12.5 · Day 5 · [Notebook](09-preference-dpo.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch12/09-preference-dpo.ipynb)

Apply direct preference optimization to a fine-tuned GPT using its own most tempting wrong products.

**Scope.** A tiny GPT, 600 synthetic preference complaints and labels as the preference rule replace a large model and human judgements of free-form answers.

---

[Previous: Chapter 11](../ch11/README.md) · [Next: Chapter 13](../ch13/README.md)
