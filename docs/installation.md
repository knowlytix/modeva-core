# Installing MoDeVa Core

## PyPI installation

In a new virtual environment, run the following command to install [MoDeVa Core](https://pypi.org/project/modeva-core/).

```bash
python -m pip install modeva-core
```

For the exact versions in this release, use `python -m pip install modeva-core==0.1.0.post1`. For GPU work, install the matching PyTorch build first.

## System requirements

Use **64-bit CPython 3.12 or 3.13**. Python **3.13.5 is excluded on every platform**. For a new environment we recommend Python 3.12. Wheels are available for macOS 15 or later on Apple Silicon, Windows x64 and Linux on x86-64 or ARM64. Linux requires glibc 2.28 or later. On a Mac, use native ARM64 Python. Intel Macs and Python running under Rosetta are unsupported.

To check the installed release, run `python -m pip show modeva-core modeva-tfm-core modeva-gbdt-core modeva-gms-core`. The compiled TFM and GBDT modules report the underlying code version in `__version__`. The package version shown by pip includes the packaging revision `.post1`.

### RAM and disk space

| Package | RAM tested / recommended | Installed size | Free disk recommended |
|---|---|---|---|
| TFM | 512 MiB / 1 GiB | 0.46 GiB | 2 GiB |
| GBDT including TFM | 512 MiB / 1 GiB | 0.46 GiB | 2 GiB |
| GMS | 1 GiB / 2 GiB | 6.6 GiB | 20 GiB |
| All three together | 1 GiB / 2 GiB | 6.7 GiB | 20 GiB |

These figures cover the [CPU examples](https://github.com/knowlytix/modeva-core/tree/main/examples) on Linux ARM64 with Python 3.12. RAM is the budget for a single example. Disk estimates include the environment and its default dependencies. Allow extra space for data, optional packages and model weights.

We used a fresh virtual environment for each row and measured its disk usage after pip installed the default dependencies. GMS and the bundle used PyTorch 2.16.0 with CUDA libraries. A CPU-only build can take less space. The free disk recommendations allow room for downloads, unpacking and the pip cache.

We ran the examples separately with GPU access disabled, swap disabled for each process and the RAM limits in the table. The tested limits are sufficient for these examples. They are not minimum system specifications. Reserve additional RAM for the operating system, notebook kernels and any other applications. Measure your own workload before sizing a production deployment.

### CPU and GPU use

The CPU examples need **no GPU or dedicated video memory**. For GPU workloads, install a [compatible PyTorch build](https://pytorch.org/get-started/locally/) first. Memory needs depend on model size, batch size and context length.

In a Kumo Small context selection test with 6,000 selected rows and 20,000 candidates, PyTorch allocated a peak of 408 MiB and reserved 490 MiB on an NVIDIA GB10 with shared memory. These figures exclude driver overhead and do not establish a minimum GPU size.

GBDT can use a GPU through a compatible tree library. TFM can use it with backends that support PyTorch acceleration. GMS evidence tracing runs on a CPU. Training geometric memory or running a local language model can require substantially more memory. Check the selected backend and driver on the target machine.

### Check your environment

On Linux, check the interpreter and glibc version before creating the environment.

```bash
python -c "import sys, platform; print(sys.implementation.name, sys.version, platform.system(), platform.machine())"
getconf GNU_LIBC_VERSION
```

## A new Python environment

Core and Pro share Python import names. Use a separate environment for each edition. On Linux, run these commands from the root of this repository.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install modeva-core==0.1.0.post1
python -m pip check
python examples/check_installation.py
```

To use the GitHub release directly, run `python -m pip install -r requirements.txt` in the repository. The requirements file selects the three matching native wheels and the umbrella package by Python version and architecture. Pip may ignore every entry on an unsupported platform. The check prints the distribution versions and verifies the compiled Core modules and public APIs. Pip needs access to GitHub release assets and a package index for dependencies.

### Apple Silicon

On macOS 15 or later, check that the interpreter reports `arm64`. The following commands install the complete suite in a new environment. The examples run on the CPU.

```bash
python3.12 -c "import platform; print(platform.machine())"
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install modeva-core==0.1.0.post1
python -m pip check
```

From a checkout of this release, run `python examples/check_installation.py` to verify all three modules. If you use the optional XGBoost backend, install its OpenMP runtime first with `brew install libomp`. The Linux disk measurements above include CUDA libraries and will differ on a Mac.

### Windows PowerShell

Use the 64-bit Python launcher. Replace `-3.12` with `-3.13` if needed. The commands use the virtual environment directly.

```powershell
git clone --branch core-0.1.0.post1-r2 --depth 1 https://github.com/knowlytix/modeva-core.git
cd modeva-core
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install modeva-core==0.1.0.post1
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe examples\check_installation.py
```

## Local wheel files

Download the [release wheels](https://github.com/knowlytix/modeva-core/releases/tag/core-0.1.0.post1-r2) into a new directory named `wheels` in the repository root. Choose the universal `modeva_core` wheel and three matching native wheels with the same Python and platform tags. For example, a Linux ARM64 machine with CPython 3.12 needs `cp312` and `aarch64`. The following Linux commands also work if you downloaded all 25 wheels.

```bash
(cd wheels && sha256sum --check --ignore-missing ../SHA256SUMS)
python -m pip install --find-links=./wheels ./wheels/modeva_core-0.1.0.post1-py3-none-any.whl
python examples/check_installation.py
```

On a Mac with all 25 wheels, use `(cd wheels && shasum -a 256 -c ../SHA256SUMS)` for the checksum step. Pip may still download dependencies. For an offline installation, first populate a separate local wheel directory with all dependencies for your platform and use `--no-index --find-links=/path/to/dependencies` with the install command.

## TFM 0.1.4

TFM 0.1.4 is released without the other packages. `modeva-core` 0.1.0.post1 requires TFM 0.1.3.post1, so create a new environment that does not contain `modeva-core`. From the root of this repository on Linux or macOS, run the following commands.

```bash
python3.12 -m venv .venv-tfm
source .venv-tfm/bin/activate
python -m pip install modeva-tfm-core==0.1.4
python -m pip check
python examples/tfm/context_evidence.py
```

On Windows, create the environment with `py -3.12 -m venv .venv-tfm` and use `.\.venv-tfm\Scripts\python.exe` in place of `python`.

To install the wheel from GitHub, use `python -m pip install -r releases/tfm-core-0.1.4/requirements.txt`. The [requirements file](../releases/tfm-core-0.1.4/requirements.txt) selects one of eight wheels from the [GitHub release](https://github.com/knowlytix/modeva-core/releases/tag/tfm-core-0.1.4) and checks its SHA-256 digest. Dependencies come from PyPI.

To add an optional backend to this environment, keep the version pin. For GPU work, install the matching PyTorch build first.

```bash
python -m pip install "modeva-tfm-core[kumo]==0.1.4"
```

The [TFM reference](https://knowlytix.ai/docs/tfm/) describes the package.

## Individual packages

Use `python -m pip install` followed by a distribution name below. GBDT also installs TFM. The installation check expects the umbrella package and all three native packages.

| Distribution | Import | Optional extras |
|---|---|---|
| [`modeva-tfm-core`](https://pypi.org/project/modeva-tfm-core/) | `modeva_tfm` | `temporal`, `kumo`, `chronos3`, `constraints`, `screening` |
| [`modeva-gbdt-core`](https://pypi.org/project/modeva-gbdt-core/) | `modeva_gbdt` | `xgboost`, `lightgbm`, `catboost`, `all` |
| [`modeva-gms-core`](https://pypi.org/project/modeva-gms-core/) | `modeva_gms` | `z3`, `llm`, `compiler`, `viz`, `pdf`, `entities`, `kgcheck-rdf`, `kgcheck-owl` |

For example, after installing the three packages, use `python -m pip install "modeva-gbdt-core[xgboost]==0.1.7.post1"` to add the XGBoost backend. Provider packages, model weights and external services have their own availability and terms.
