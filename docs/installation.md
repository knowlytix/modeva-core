# Installing MoDeVa Core

## Platform

The Linux release targets CPython 3.12 and 3.13 on ARM64 (`aarch64`) and x86-64 (`x86_64`). Use glibc 2.28 or later for the supported configuration. These wheels cannot be installed on Windows, macOS or musl Linux.

```bash
python -c "import sys, platform; print(sys.implementation.name, sys.version, platform.system(), platform.machine())"
getconf GNU_LIBC_VERSION
```

## Interpreter compatibility

The x86-64 Linux build excludes Python 3.13.5 because the system interpreter on one AMD workstation crashed during garbage collection. The same wheel passed on CPython 3.13.18 with ROCm. Use 3.12 or 3.13.18 for x86-64. Create a new environment instead of changing the operating system's Python.

## A new Python environment

Core and Pro share Python import names. Use a separate environment for each edition. From the root of this repository, run the following commands.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
python examples/check_installation.py
```

The requirements file selects the three matching Linux wheels and the umbrella package by Python version and architecture. Pip may ignore every entry on an unsupported platform. The check prints the distribution versions and verifies the compiled Core modules and public APIs. Pip needs access to GitHub release assets and a package index for dependencies. GMS uses PyTorch. For a GPU environment, install a compatible PyTorch build before installing the wheels.

## Local wheel files

Download the [release wheels](https://github.com/knowlytix/modeva-core/releases/tag/core-0.1.0-linux-r2) into a new directory named `wheels` in the repository root. Choose the universal `modeva_core` wheel and three matching native wheels with the same Python and platform tags. For example, a Linux ARM64 machine with CPython 3.12 needs `cp312` and `aarch64`. The following commands also work if you downloaded all 13 wheels.

```bash
(cd wheels && sha256sum --check --ignore-missing ../SHA256SUMS)
python -m pip install --find-links=./wheels ./wheels/modeva_core-0.1.0-py3-none-any.whl
python examples/check_installation.py
```

Pip may still download dependencies. For an offline installation, first populate a separate local wheel directory with all dependencies for your platform and use `--no-index --find-links=/path/to/dependencies` with the install command.

## Individual packages

To install only TFM, use its wheel. For GBDT, install the TFM wheel alongside it. For GMS, use the GMS wheel. The installation check expects the umbrella package and all three native packages.

| Distribution | Import | Optional extras |
|---|---|---|
| `modeva-tfm-core` | `modeva_tfm` | `temporal`, `kumo`, `chronos3`, `constraints`, `screening` |
| `modeva-gbdt-core` | `modeva_gbdt` | `xgboost`, `lightgbm`, `catboost`, `all` |
| `modeva-gms-core` | `modeva_gms` | `z3`, `llm`, `compiler`, `viz`, `pdf`, `entities`, `kgcheck-rdf`, `kgcheck-owl` |

For example, after installing the three packages, use `python -m pip install "modeva-gbdt-core[xgboost]==0.1.7"` to add the XGBoost backend. Provider packages, model weights and external services have their own availability and terms.
