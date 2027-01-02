# MoDeVa Core

**Model Development and Validation** · [PyPI](https://pypi.org/project/modeva-core/) · [Download macOS, Linux and Windows wheels](https://github.com/knowlytix/modeva-core/releases/tag/core-0.1.0.post1-r2) · [Installation](docs/installation.md) · [Edition limits](docs/core-vs-pro.md)

MoDeVa Core installs three Python packages for developing and validating AI systems. GBDT explains how a tree model arrives at a score. TFM helps identify where predictions are unreliable and how a change in decision policy would affect outcomes. GMS connects claims in generated answers to source material and checks them against explicit rules.

| Package | Version | Example |
|---|---|---|
| [`modeva-gbdt-core`](docs/gbdt.md) | 0.1.7.post1 | [Explain a score relative to selected observations](examples/gbdt/reference_contrast.py) |
| [`modeva-tfm-core`](docs/tfm.md) | 0.1.3.post1 | [Compare two policies on the same observations](examples/tfm/decisions.py) |
| [`modeva-gms-core`](docs/gms.md) | 0.1.5.post1 | [Distinguish missing evidence from missing citations](examples/gms/evidence.py) |

## Installation

Use **64-bit CPython 3.12 or 3.13**. Python **3.13.5 is excluded on every platform**. For a new environment we recommend Python 3.12. Wheels are available for macOS 15 or later on Apple Silicon, Windows x64 and Linux on x86-64 or ARM64. Linux requires glibc 2.28 or later. On a Mac, use native ARM64 Python. Intel Macs and Python running under Rosetta are unsupported. See the [system requirements](docs/installation.md#system-requirements) for memory, disk and GPU guidance.

In a new virtual environment on a supported machine, install all three packages with one command.

```bash
python -m pip install modeva-core
```

To run the installation check and the examples, clone the repository in a new directory. The following commands use a Linux or macOS shell. See the [Windows PowerShell instructions](docs/installation.md#windows-powershell) for Windows.

```bash
git clone --branch core-0.1.0.post1-r2 --depth 1 https://github.com/knowlytix/modeva-core.git
cd modeva-core
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install modeva-core==0.1.0.post1
python examples/check_installation.py
```

For installation directly from GitHub, use `python -m pip install -r requirements.txt`. The [requirements file](requirements.txt) gives the release URL and SHA-256 digest for each wheel. Pip resolves other dependencies separately. The [installation guide](docs/installation.md) also covers local wheel files and optional dependencies.

### TFM 0.1.4

TFM 0.1.4 is released separately and adds [context evidence](docs/context-evidence.md), which measures how each labelled context record changes one prediction. The `modeva-core` bundle still installs TFM 0.1.3.post1. Use a new environment without the bundle and follow the [TFM 0.1.4 instructions](docs/installation.md#tfm-014).

## Book companions

Agus Sudjianto’s two books use banking examples to study how models are built, tested and put into service. The public notebooks use synthetic data. Each chapter has links to the notebooks on GitHub and in Google Colab.

| Book | Notebooks by chapter |
|---|---|
| [Statistical Learning, Language Models, and Governed Agents](https://knowlytix.ai/books/statistical-learning/) | [68 notebooks](book/README.md) |
| [Enterprise AI Engineering and Governed Deployment](https://knowlytix.ai/books/engineering/) | [36 labs and 3 supplements](engineering/README.md) |

## Examples

Each example uses synthetic data and runs without provider credentials or a model download.

```bash
python examples/gbdt/reference_contrast.py
python examples/tfm/decisions.py
python examples/gms/evidence.py
```

## Notebooks

The [notebook directory](notebooks/README.md) has 19 short tutorials with synthetic data, and each one opens in Colab. Begin with [Getting Started](notebooks/Getting_Started.ipynb), or [open it in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/notebooks/Getting_Started.ipynb). The [API reference](https://knowlytix.ai/docs/) covers [GBDT](https://knowlytix.ai/docs/gbdt/), [TFM](https://knowlytix.ai/docs/tfm/) and [GMS](https://knowlytix.ai/docs/gms/).

## Distribution and licensing

PyPI and GitHub Releases host the compiled packages. The repository contains documentation, installation files and examples. The package implementations remain private.

Core is available for internal use under the [PolyForm Internal Use License 1.0.0](LICENSE.md). The [package notices](NOTICE) identify the GMS components covered by the [Apache License 2.0](LICENSE-APACHE). For MoDeVa Pro and commercial licensing, contact KnowlytiX.

Please use [GitHub Issues](https://github.com/knowlytix/modeva-core/issues) for installation problems. Include the package version, Python version, operating system and processor architecture. Use synthetic examples and omit credentials and private data.

## Release maintainers

The [publishing guide](docs/publishing.md) covers project registration, wheel checks and the release workflow.
