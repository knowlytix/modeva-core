# Chapter 15. Knowledge Graph Construction and Retrieval

Part V. Knowledge Representation, Verification and Testing · [All chapters](../README.md) · [Companion page](https://knowlytix.ai/books/notebooks/#chapter-15)

2 notebooks accompany this chapter. They are public adaptations on synthetic data and do not reproduce the results in the book. *Scope* states how each lab differs from the full study.

## Lab 06. Building a graph of bank rules that remembers its sources

Section 15.1 · Day 6 · [Notebook](06-building-the-graph.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch15/06-building-the-graph.ipynb)

Store bank rules as sourced statements, follow a citation, review a wrong reading and build statements from raw text.

**Scope.** Ten invented rules and extractor replies written by hand replace the full rule set and recorded model extractions, so no extraction error rate is measured.

**MoDeVa Core.** `modeva_gms.knowledge.graph_builder.import_statements`, `modeva_gms.knowledge.graph_builder.load_graph`, `modeva_gms.knowledge.graph_builder.edges`, `modeva_gms.knowledge.graph_builder.coverage`, `modeva_gms.knowledge.graph_builder.build_graph`, `modeva_gms.knowledge.legacy_graph.project_legacy_graph`, `modeva_gms.discovery.ontodisc.assertions.review_assertion_store`

## Lab 07. Finding the rules for a dispute: similar words or linked rules?

Section 15.2 · Day 6 · [Notebook](07-retrieval-comparison.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch15/07-retrieval-comparison.ipynb)

Compare dense and graph retrieval at equal length and separate missing evidence from a reader's error.

**Scope.** Nine questions over 22 invented rules use small vectors fitted on those rules instead of a pretrained embedding model, and the two replies are written by hand.

**MoDeVa Core.** `modeva_gms.knowledge.graph_builder.import_statements`, `modeva_gms.knowledge.graph_builder.edges`, `modeva_gms.knowledge.evidence.trace_evidence`, `modeva_gms.harness.diagnosis.diagnose_answer`

---

[Previous: Chapter 14](../ch14/README.md) · [Next: Chapter 16](../ch16/README.md)
