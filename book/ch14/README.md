# Chapter 14. Ontologies and Structured Information Extraction

Part V. Knowledge Representation, Verification and Testing · [All chapters](../README.md) · [Companion page](https://knowlytix.ai/books/notebooks/#chapter-14)

3 notebooks accompany this chapter. They are public adaptations on synthetic data and do not reproduce the results in the book. *Scope* states how each lab differs from the full study.

## Lab 03. Recording a rule with its condition and its source

Section 14.1 · Day 6 · [Notebook](03-extraction-schema.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch14/03-extraction-schema.ipynb)

Turn rule sentences into checked records with a vocabulary, conditions and exact quotations.

**Scope.** Uses an invented rule book, a vocabulary of 9 relations and six hand-written replies in place of recorded model output, and it imports finished records instead of also building a graph from raw text with a model.

**MoDeVa Core.** `modeva_gms.knowledge.graph_builder.import_statements`, `modeva_gms.knowledge.graph_builder.load_graph`, `modeva_gms.knowledge.graph_builder.edges`, `modeva_gms.knowledge.graph_builder.coverage`, `modeva_gms.knowledge.graph_builder.triplets`

## Lab 04. Improving an extraction prompt by discovery

Section 14.2 · Day 6 · [Notebook](04-prompt-discovery.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch14/04-prompt-discovery.ipynb)

Revise an extraction prompt from its errors, keep failed revisions and test the choice once on reserved sentences.

**Scope.** A small rule-based program that obeys only the instructions it finds in the prompt stands in for a language model, with 12 discovery and 6 reserved sentences; the scores are computed here but do not predict how any language model would respond.

**MoDeVa Core.** `modeva_gms.knowledge.graph_builder.import_statements`, `modeva_gms.knowledge.graph_builder.edges`, `modeva_gms.knowledge.graph_builder.coverage`

## Lab 05. Reviewing extracted rules before they are used

Section 14.3 · Day 6 · [Notebook](05-statement-review.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch14/05-statement-review.ipynb)

Review draft statements against their sentences, record verdicts and correct the faulty ones in a new version.

**Scope.** Uses an invented rule book and seven drafts written by hand, most of them deliberately faulty, instead of a model's graph; the verdicts were prepared for teaching and no expert reviewed them.

**MoDeVa Core.** `modeva_gms.knowledge.graph_builder.import_statements`, `modeva_gms.knowledge.graph_builder.load_graph`, `modeva_gms.knowledge.graph_builder.edges`, `modeva_gms.knowledge.graph_builder.triplets`, `modeva_gms.knowledge.graph_builder.coverage`, `modeva_gms.knowledge.assertions.audit_assertion_store`, `modeva_gms.discovery.ontodisc.assertions.review_assertion_store`

---

[Previous: Chapter 13](../ch13/README.md) · [Next: Chapter 15](../ch15/README.md)
