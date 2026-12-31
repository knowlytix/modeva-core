# Installing MoDeVa Core

## Platform

All three packages in this release use the wheel tag `cp312-cp312-linux_aarch64`. Check the interpreter, machine and C library before installation.

```bash
python3.12 -c "import sys, platform; print(sys.implementation.name, sys.version, platform.system(), platform.machine())"
getconf GNU_LIBC_VERSION
```

The expected output includes `cpython`, Python 3.12, `Linux`, `aarch64` and glibc 2.38 or newer. The binaries were tested on glibc 2.39. This release has no wheels for x86-64, macOS, Windows or musl Linux.

## A new Python environment

Core and Pro share Python import names. Use a separate environment for each edition. From the root of this repository, run the following commands.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
python examples/check_installation.py
```

The check prints the distribution versions and verifies the compiled Core modules and public APIs. Pip needs access to GitHub release assets and a package index for dependencies. GMS uses PyTorch. For a GPU environment, install a compatible PyTorch build before installing the wheels.

## Local wheel files

Download the three `.whl` assets from the [release](https://github.com/knowlytix/modeva-core/releases/tag/core-2026.12.31) into a new directory named `wheels` beside this repository's `requirements.txt`. Verify the checksums and install from that directory.

```bash
(cd wheels && sha256sum --check ../SHA256SUMS)
python -m pip install wheels/*.whl
python examples/check_installation.py
```

Pip may still download dependencies. For an offline installation, first populate a separate local wheel directory with all dependencies for your platform and use `--no-index --find-links=/path/to/dependencies` with the install command.

## Individual packages

To install only TFM, use its wheel. For GBDT, install the TFM wheel alongside it. For GMS, use the GMS wheel. The installation check at the top of this guide expects all three.

| Distribution | Import | Optional extras |
|---|---|---|
| `modeva-tfm-core` | `modeva_tfm` | `temporal`, `kumo`, `chronos3`, `constraints`, `screening` |
| `modeva-gbdt-core` | `modeva_gbdt` | `xgboost`, `lightgbm`, `catboost`, `all` |
| `modeva-gms-core` | `modeva_gms` | `z3`, `llm`, `compiler`, `viz`, `pdf`, `entities`, `kgcheck-rdf`, `kgcheck-owl` |

For example, after installing the three packages, use `python -m pip install "modeva-gbdt-core[xgboost]==0.1.6"` to add the XGBoost backend. Provider packages, model weights and external services have their own availability and terms.
