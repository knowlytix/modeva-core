# Chapter 17. Geometric Memory and Calibration

Part V. Knowledge Representation, Verification and Testing · [All chapters](../README.md) · [Companion page](https://knowlytix.ai/books/notebooks/#chapter-17)

One notebook accompanies this chapter. It is a public adaptation on synthetic data and does not reproduce the results in the book. *Scope* states how each lab differs from the full study.

## Lab 09. What a geometric memory learns about a liability limit

Sections 17.9–17.12 · Day 6 · [Notebook](09-geometric-memory.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch17/09-geometric-memory.ipynb)

Train a cap memory on bank rules, calibrate its cutoff and examine plausibility, holonomy and tension.

**Scope.** A memory of 66 invented triplets is trained for 200 rounds with two random starts, without the long convergence study, so its thresholds apply only to this exercise.

**MoDeVa Core.** `modeva_gms.knowledge.graph_builder.import_statements`, `modeva_gms.knowledge.legacy_graph.project_legacy_graph`, `modeva_gms.knowledge.legacy_graph.train_legacy_graph`, `modeva_gms.core.config.GeometryConfig`, `modeva_gms.knowledge.config.DocGMSConfig`, `modeva_gms.discovery.ontodisc.gms_calibration.plausibility`, `modeva_gms.knowledge.rag.eval.score_accept_at_threshold`

---

[Previous: Chapter 16](../ch16/README.md) · [Next: Chapter 18](../ch18/README.md)
