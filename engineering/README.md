# Engineering book companion

These 39 notebooks accompany *Enterprise AI Engineering and Governed Deployment* by Agus Sudjianto. They contain 36 numbered labs and 3 supplements. A supplement is a second notebook for the same lab. The [companion page](https://knowlytix.ai/books/engineering/notebooks/) lists the same notebooks.

**These are public adaptations.** Each notebook explains one method from the book with new code and small synthetic examples. Its results differ from those printed in the book. Servers, language models and bank systems are represented by short Python programs. Each entry in the [catalog](catalog.json) has a summary of the notebook and a *scope* that states what was simplified.

The notebooks for the first book are in a [separate folder](../book/README.md).

## Running a notebook

**In Colab**, choose *Open in Colab*, sign in with a Google account and select *Run all*. Colab is a Google service that runs notebooks in a web browser.

**On your own computer**, use Python 3.12 or 3.13. The following commands use a Linux or macOS shell. They install JupyterLab, the program that opens the notebooks.

```bash
git clone --depth 1 https://github.com/knowlytix/modeva-core.git
cd modeva-core
python3 -m venv .venv
source .venv/bin/activate
python -m pip install jupyterlab
jupyter lab engineering
```

The notebooks import only the standard library, which is the set of modules included with Python. Their code needs no GPU, API key, model download or network access.

## Labs by chapter

The notebooks appear in the order of the book. The section column gives the section that explains the method.

### Chapter 1. From Notebook to Enterprise AI Service

A credit score computed in a notebook must become a service that other programs can call. These labs cover the files that travel with a model, the interface that receives a request and the container that holds the program with the software it needs.

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 1.1 | E01 | [Model Package](ch01/e01-package-credit-score.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch01/e01-package-credit-score.ipynb) |
| 1.3 | E02 | [Inference API](ch01/e02-inference-api.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch01/e02-inference-api.ipynb) |
| 1.4 | E03 | [Container](ch01/e03-container.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch01/e03-container.ipynb) |

### Chapter 2. Language Model Serving and Inference Optimization

A language model writes its answer one token at a time. A token is a word or a piece of a word. These labs study the memory and time that this takes, the effect of storing numbers with fewer bits, and adapters, which are small sets of weights added to a shared model.

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 2.4 | E04 | [Memory](ch02/e04-memory.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch02/e04-memory.ipynb) |
| 2.6 | E05 | [Private Serving](ch02/e05-private-serving.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch02/e05-private-serving.ipynb) |
| 2.6 | E06 | [Precision](ch02/e06-precision.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch02/e06-precision.ipynb) |
| 2.8 | E07 | [Batching](ch02/e07-batching.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch02/e07-batching.ipynb) |
| 2.7 | E08 | [Adapters](ch02/e08-adapters.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch02/e08-adapters.ipynb) |

### Chapter 3. Inference Gateway and API Management

A gateway is a program that receives every request before a model does. These labs examine how it selects a model, checks the caller, limits spending and responds when a model fails.

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 3.4 | E09 | [Gateway](ch03/e09-gateway.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch03/e09-gateway.ipynb) |
| 3.4 | E09 supplement | [Gateway Decisions with Two Models](ch03/e09-live-gateway.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch03/e09-live-gateway.ipynb) |
| 3.5 | E10 | [Access and Budgets](ch03/e10-access-budgets.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch03/e10-access-budgets.ipynb) |
| 3.6 | E11 | [Fallback](ch03/e11-fallback.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch03/e11-fallback.ipynb) |

### Chapter 4. Security, Guardrails and Trust Boundaries

A trust boundary is a point where data passes from a source we do not control into a system we do. These labs list the threats at such points and test defensive rules on fictitious records.

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 4.1 | E12 | [Threat Model](ch04/e12-threat-model.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch04/e12-threat-model.ipynb) |
| 4.4 | E13 | [Defensive Regression](ch04/e13-untrusted-text.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch04/e13-untrusted-text.ipynb) |
| 4.5 | E14 | [Tool Isolation](ch04/e14-tool-isolation.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch04/e14-tool-isolation.ipynb) |

### Chapter 5. Enterprise Retrieval and Knowledge Services

A retrieval service finds the documents that support an answer. These labs store documents, select the version in force on a given date and apply entitlements, which state who may read each document.

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 5.2 | E15 | [Persistent Knowledge](ch05/e15-persistent-knowledge.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch05/e15-persistent-knowledge.ipynb) |
| 5.3 | E16 | [Effective Dates](ch05/e16-effective-dates.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch05/e16-effective-dates.ipynb) |
| 5.5 | E17 | [Entitlements](ch05/e17-entitlements.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch05/e17-entitlements.ipynb) |

### Chapter 6. LLM Harness and Runtime Assurance

LLM stands for large language model. A harness is the program around the model that checks each answer before it is used. These labs check the form of an answer, compare its claims with evidence and decide whether an action may proceed.

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 6.2 | E18 | [Typed Harness](ch06/e18-typed-harness.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch06/e18-typed-harness.ipynb) |
| 6.5 | E19 | [Verification Services](ch06/e19-verification-services.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch06/e19-verification-services.ipynb) |
| 6.6 | E20 | [Residual Semantics](ch06/e20-residual-semantics.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch06/e20-residual-semantics.ipynb) |
| 6.8 | E21 | [Assurance Gate](ch06/e21-assurance-gate.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch06/e21-assurance-gate.ipynb) |

### Chapter 7. Agent Orchestration and Governed Execution

An agent is a program that chooses its next step from earlier results. These labs record a search, compare methods that propose candidates, resume interrupted work and confirm a result on data that the search did not use.

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 7.2 | E22 | [Persistent Search](ch07/e22-persistent-search.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch07/e22-persistent-search.ipynb) |
| 7.4 | E23 | [Proposer Comparison](ch07/e23-proposer-comparison.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch07/e23-proposer-comparison.ipynb) |
| 7.7 | E24 | [Interrupted Work](ch07/e24-recovery.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch07/e24-recovery.ipynb) |
| 7.10 | E25 | [Independent Confirmation](ch07/e25-confirmation.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch07/e25-confirmation.ipynb) |

### Chapter 8. System Evaluation and Observability

An evaluation of a system covers every step from the request to the final action. These labs measure complete systems, follow one request through its steps with a trace and search for the conditions under which a system fails.

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 8.1 | E26 | [System Evaluation](ch08/e26-system-evaluation.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch08/e26-system-evaluation.ipynb) |
| 8.1 | E26 supplement | [Paired Evaluation of Three Answering Methods](ch08/e26-paired-qa.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch08/e26-paired-qa.ipynb) |
| 8.5 | E27 | [Tracing](ch08/e27-tracing.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch08/e27-tracing.ipynb) |
| 8.4 | E28 | [Failure Discovery](ch08/e28-failure-discovery.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch08/e28-failure-discovery.ipynb) |
| 8.9 | E29 | [Dashboard](ch08/e29-dashboard.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch08/e29-dashboard.ipynb) |

### Chapter 9. MLOps, LLMOps and Release Governance

MLOps and LLMOps are the practices for releasing and maintaining machine learning models and language models. These labs list the exact parts of a release, test it against stated limits and send it a small share of requests before full use. This last step is called a canary release.

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 9.2 | E30 | [Release Manifest](ch09/e30-release-manifest.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch09/e30-release-manifest.ipynb) |
| 9.6 | E31 | [Release Gates](ch09/e31-release-gates.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch09/e31-release-gates.ipynb) |
| 9.7 | E32 | [Canary and Rollback](ch09/e32-canary-and-rollback.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch09/e32-canary-and-rollback.ipynb) |

### Chapter 10. Enterprise Integration and Capstone Implementation

The last chapter connects the earlier parts to the other systems of a bank. These labs exchange records between systems, keep a registry of the AI systems in use, plan a model validation and decide whether the evidence is sufficient for acceptance.

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 10.2 | E33 | [Enterprise Integration](ch10/e33-enterprise-integration.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch10/e33-enterprise-integration.ipynb) |
| 10.4 | E34 | [Active Registry](ch10/e34-active-registry.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch10/e34-active-registry.ipynb) |
| 10.7 | E35 | [Validation Assistant](ch10/e35-validation-assistant.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch10/e35-validation-assistant.ipynb) |
| 10.7 | E35 supplement | [Testing a Model’s Proposed Plan](ch10/e35-model-planner.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch10/e35-model-planner.ipynb) |
| 10.8 | E36 | [Enterprise Acceptance](ch10/e36-enterprise-acceptance.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/engineering/ch10/e36-enterprise-acceptance.ipynb) |

## Checks and corrections

The [engineering workflow](../.github/workflows/engineering.yml) runs every notebook from the first cell to the last with Python 3.12 and Python 3.13 on Linux. Please report a problem through [GitHub Issues](https://github.com/knowlytix/modeva-core/issues).
