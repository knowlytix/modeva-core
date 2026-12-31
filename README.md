# MoDeVa Core

**Model Development and Validation** · [Download the ARM64 preview](https://github.com/knowlytix/modeva-core/releases/tag/core-2026.12.31) · [Installation](docs/installation.md) · [Edition limits](docs/core-vs-pro.md)

MoDeVa Core provides three compiled Python packages. Use GBDT to explain a tree model, TFM to evaluate decisions and monitor changes in a population, and GMS to trace the evidence behind an answer.

| Package | Version | Example |
|---|---|---|
| [`modeva-gbdt-core`](docs/gbdt.md) | 0.1.6 | [Explain a score relative to selected observations](examples/gbdt/reference_contrast.py) |
| [`modeva-tfm-core`](docs/tfm.md) | 0.1.2 | [Compare two policies on the same observations](examples/tfm/decisions.py) |
| [`modeva-gms-core`](docs/gms.md) | 0.1.3.dev23+g23691253f | [Distinguish missing evidence from missing citations](examples/gms/evidence.py) |

## Installation

The **31 December 2026 preview** includes wheels for **CPython 3.12 on Linux ARM64** (`aarch64`, glibc 2.38 or later). The GMS package is a development build. For more information, see the [release notes](CHANGELOG.md).

Run these commands from a new working directory on a compatible machine.

```bash
git clone --branch core-2026.12.31 --depth 1 https://github.com/knowlytix/modeva-core.git
cd modeva-core
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python examples/check_installation.py
```

The [requirements file](requirements.txt) gives the release URL and SHA-256 digest for each wheel. Pip resolves other dependencies separately. The [installation guide](docs/installation.md) also covers local wheel files and optional dependencies.

## Examples

Each example uses synthetic data and runs without provider credentials or a model download.

```bash
python examples/gbdt/reference_contrast.py
python examples/tfm/decisions.py
python examples/gms/evidence.py
```

## Distribution and licensing

GitHub Releases hosts the compiled packages. The repository contains documentation, installation files and examples. The package implementations remain private.

Core is available for internal use under the [PolyForm Internal Use License 1.0.0](LICENSE.md). The [package notices](NOTICE) identify the GMS components covered by the [Apache License 2.0](LICENSE-APACHE). For MoDeVa Pro and commercial licensing, contact KnowlytiX.

Please use [GitHub Issues](https://github.com/knowlytix/modeva-core/issues) for installation problems. Include the package version, Python version, operating system and processor architecture. Use synthetic examples and omit credentials and private data.

## Release maintainers

The [publishing guide](docs/publishing.md) covers project registration, wheel checks and the release workflow. The PyPI release is in preparation.
