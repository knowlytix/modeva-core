# Chapter 16. Logical Verification of Claims

Part V. Knowledge Representation, Verification and Testing · [All chapters](../README.md) · [Companion page](https://knowlytix.ai/books/notebooks/#chapter-16)

One notebook accompanies this chapter. It is a public adaptation on synthetic data and does not reproduce the results in the book. *Scope* states how each lab differs from the full study.

## Lab 08. Checking a debit card reply with a rule solver

Sections 16.8–16.10 · Day 6 · [Notebook](08-answer-verification.ipynb) · [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch16/08-answer-verification.ipynb)

Prove the most a customer can owe and let the verifier accept, correct or send a reply to a person.

**Scope.** Two invented rules and readings written by hand replace the full rule pack and a live language model, so the lab shows how decisions are made and not how well a model reads.

**MoDeVa Core.** `modeva_gms.knowledge.graph_builder.import_statements`, `modeva_gms.knowledge.graph_builder.edges`, `modeva_gms.discovery.ontodisc.assertions.review_assertion_store`, `modeva_gms.knowledge.rules.load_schema`, `modeva_gms.knowledge.rules.parse_rule`, `modeva_gms.knowledge.rules.render_rule`, `modeva_gms.knowledge.rules.maximize`, `modeva_gms.knowledge.rules.run_gates`, `modeva_gms.knowledge.rules.build_rules_document`, `modeva_gms.knowledge.verification.evidence_from_store`, `modeva_gms.knowledge.verification.RuleGroundedVerifier`

---

[Previous: Chapter 15](../ch15/README.md) · [Next: Chapter 17](../ch17/README.md)
