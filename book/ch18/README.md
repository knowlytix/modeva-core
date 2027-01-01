# Chapter 18. Experimental Design and Adversarial Testing

Part V. Knowledge Representation, Verification and Testing · [All chapters](../README.md) · [Companion page](https://knowlytix.ai/books/notebooks/#chapter-18)

4 notebooks accompany this chapter. They are public adaptations on synthetic data and do not reproduce the results in the book. *Scope* states how each lab differs from the full study.

## Lab 01. Generating Test Questions from a Graph

Section 18.1 · Day 7 · [Notebook](01-test-scenarios.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch18/01-test-scenarios.ipynb)

Generate question candidates from a small rule graph, recalculate their answers, and review them against the source sentences.

**Scope.** Ten invented rule sentences with hand-entered triplets replace the larger course graph, so counts are small and the author is the only reviewer.

**MoDeVa Core.** `modeva_gms.knowledge.graph_builder.import_statements`, `modeva_gms.knowledge.legacy_graph.project_legacy_graph`, `modeva_gms.benchmark.graph.DocumentGraph`, `modeva_gms.harness.suite.Catalog.load`, `modeva_gms.harness.suite.resolve`, `modeva_gms.harness.suite.CatalogBaseSource`, `modeva_gms.harness.suite.UserBaseSource`, `modeva_gms.knowledge.evidence.trace_evidence`

## Lab 02. Designing and Writing Question Variants

Section 18.2 · Day 7 · [Notebook](02-experimental-design.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch18/02-experimental-design.ipynb)

Plan a two-factor wording experiment, write and review the variants, and count the controlled pairs that remain.

**Scope.** Hand-written replies stand in for the language model that writes variants, so the faults shown are examples and not measured model behavior.

**MoDeVa Core.** `modeva_gms.harness.graphdoe.FactorLoader`, `modeva_gms.harness.graphdoe.DesignMatrix`, `modeva_gms.harness.graphdoe.materialize_cases`, `modeva_gms.harness.graphdoe.paired_effects`, `modeva_gms.harness.graphdoe.design`, `modeva_gms.harness.suite.FactorSpec`, `modeva_gms.harness.suite.ResolvedSuite`, `modeva_gms.harness.suite.UserBaseSource`, `modeva_gms.harness.suite.compose`

## Lab 03. Testing a Dense Retrieval System and Locating Failures

Section 18.3 · Day 7 · [Notebook](03-failure-analysis.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch18/03-failure-analysis.ipynb)

Grade the answers of a small retrieval system, locate the first faulty stage, compare controlled pairs, and retest one repair.

**Scope.** A fitted TF-IDF and SVD search and a rule-based extractive reader replace the neural encoder and language model, and grades come from fixed phrases.

**MoDeVa Core.** `modeva_gms.harness.graphdoe.materialize_cases`, `modeva_gms.harness.graphdoe.paired_effects`, `modeva_gms.harness.diagnosis.diagnose_answer`

## Lab 04. Adversarial Testing with Matched Controls

Section 18.4 · Day 7 · [Notebook](04-adversarial-testing.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch18/04-adversarial-testing.ipynb)

Attack a small retrieval system with traps, distractors and pressure in one or two messages, then confirm and repair a weakness.

**Scope.** Hand-written attacks and a trained word-overlap reader replace the two language models, so resistance rates do not describe any language model.

**MoDeVa Core.** `modeva_gms.harness.graphdoe.materialize_cases`, `modeva_gms.harness.diagnosis.diagnose_answer`

---

[Previous: Chapter 17](../ch17/README.md) · [Next: Chapter 19](../ch19/README.md)
