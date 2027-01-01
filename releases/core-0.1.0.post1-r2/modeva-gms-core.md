# MoDeVa-GMS Core

Build knowledge graphs from documents, trace claims to their sources and test language model answers against evidence and rules.

GMS links each extracted relationship to the passage it came from. You can use the graph to generate test questions and identify whether required evidence was missing from retrieval or left uncited in the answer. Geometric memory flags relationships that appear unusual in the learned graph. A separate rule check determines whether a claim conflicts with the rules you supply.

## Core edition limits

| Limit | Core | Pro |
|---|---|---|
| Entities per graph | 1,000 | none |
| Embedding dimensions (`d_v`, `d_u`, `m`, `d`) | 128 each | none |

An entity is a distinct graph node: a head or a tail of a stored triple. In an assertion store each assertion adds several nodes, about eight in the FFIEC examples, so 1,000 entities hold roughly 115 assertions. Building, loading or growing a graph beyond a limit raises `modeva_gms._limits.EditionLimitError`, a `ValueError`, and leaves the existing store unchanged. OntoDisc applies the entity limit as soon as it has extracted a document, before review or training: `discover_ontology`, `propose_ontology`, `build_rag_store` and `build_from_ontology` raise the same error when the extracted facts name more than 1,000 entities, counting the synonyms of an ontology term once. Default dimensions are 128.

The same checks apply to `graph_builder.build_graph` and `import_statements`, which check the graph when they publish it, to `train_legacy_graph`, and to `build_store(mode="legacy", execution="atomic")`, which checks the dimensions before extraction and the entities after consolidation, before training. The dimension limit is on the GMS geometry only: the size of an external text encoder's vectors is not limited.

The import name is `modeva_gms`, the same as Pro, so install only one of the two in an environment. Stores have the same format in both editions: Pro opens a Core store, and Core opens a Pro store that is within the limits.

`python -m modeva_gms...` does not work with a compiled package. Use the commands `modeva-gms-kgcheck`, `modeva-gms-calibrate` and `modeva-gms-ontodisc` instead.

Extras: `compiler` (query-compiler training), `llm` (Anthropic client), `viz`, `pdf` (PyMuPDF, which is AGPL-3.0 or commercial), `kgcheck-rdf`, `kgcheck-owl`, `z3` (the Z3 solver, for assertion rules) and `entities` (GLiNER and spaCy, for the entity layer).

## System requirements

Use **64-bit CPython 3.12 or 3.13**. Python **3.13.5 is excluded on every platform**. For a new environment we recommend Python 3.12. Wheels are available for macOS 15 or later on Apple Silicon, Windows x64 and Linux on x86-64 or ARM64. Linux requires glibc 2.28 or later. On a Mac, use native ARM64 Python. Intel Macs and Python running under Rosetta are unsupported.

pip installs PyTorch, Transformers and the other required libraries. For logical verification, install `modeva-gms-core[z3]`. For document extraction, supply a language model or access to a model service. Model weights and service credentials are separate.

The CPU example passed with a 1 GiB RAM limit. We recommend 2 GiB of available RAM and 20 GiB of free disk space to get started. A fresh installation with default dependencies took 6.6 GiB on Linux ARM64 with Python 3.12. Allow extra space for optional packages, data and model weights. See the [installation guide](https://github.com/knowlytix/modeva-core/blob/main/docs/installation.md#system-requirements) for details.

The CPU examples need **no GPU or dedicated video memory**. For GPU workloads, install a [compatible PyTorch build](https://pytorch.org/get-started/locally/) first. Memory needs depend on model size, batch size and context length.

## Installation

```bash
python -m pip install modeva-gms-core
```

## License

PolyForm Internal Use License 1.0.0 for the whole package, except three pieces of code from other projects that remain under Apache-2.0; see `NOTICE`. The PolyForm license allows any organization, commercial ones included, to use the software for its internal business operations, and does not allow redistribution.

The full edition, `modeva-gms`, is a separate distribution under the Knowlytix EULA; its commercial use requires a commercial license from Knowlytix.
