# MoDeVa Core

MoDeVa Core installs three Python packages for developing and validating AI systems. GBDT explains how a tree model arrives at a score. TFM helps identify where predictions are unreliable and how a change in decision policy would affect outcomes. GMS connects claims in generated answers to source material and checks them against explicit rules.

| Package | Version | Import | Purpose |
|---|---|---|---|
| `modeva-tfm-core` | 0.1.3.post1 | `modeva_tfm` | Interpret predictions and detect model weaknesses |
| `modeva-gbdt-core` | 0.1.7.post1 | `modeva_gbdt` | Build and explain interpretable tree models |
| `modeva-gms-core` | 0.1.5.post1 | `modeva_gms` | Build knowledge graphs and verify answers |

## System requirements

Use **64-bit CPython 3.12 or 3.13**. Python **3.13.5 is excluded on every platform**. For a new environment we recommend Python 3.12. Wheels are available for macOS 15 or later on Apple Silicon, Windows x64 and Linux on x86-64 or ARM64. Linux requires glibc 2.28 or later. On a Mac, use native ARM64 Python. Intel Macs and Python running under Rosetta are unsupported.

pip installs the three packages listed above and their required dependencies, including PyTorch. Optional backends and model weights are separate. See the [installation guide](https://github.com/knowlytix/modeva-core/blob/main/docs/installation.md#system-requirements) for extras and platform checks.

| Package | RAM tested / recommended | Installed size | Free disk recommended |
|---|---|---|---|
| TFM | 512 MiB / 1 GiB | 0.46 GiB | 2 GiB |
| GBDT including TFM | 512 MiB / 1 GiB | 0.46 GiB | 2 GiB |
| GMS | 1 GiB / 2 GiB | 6.6 GiB | 20 GiB |
| All three together | 1 GiB / 2 GiB | 6.7 GiB | 20 GiB |

These figures cover the [CPU examples](https://github.com/knowlytix/modeva-core/tree/main/examples) on Linux ARM64 with Python 3.12. RAM is the budget for a single example. Disk estimates include the environment and its default dependencies. Allow extra space for data, optional packages and model weights.

The CPU examples need **no GPU or dedicated video memory**. For GPU workloads, install a [compatible PyTorch build](https://pytorch.org/get-started/locally/) first. Memory needs depend on model size, batch size and context length.

In a Kumo Small context selection test with 6,000 selected rows and 20,000 candidates, PyTorch allocated a peak of 408 MiB and reserved 490 MiB on an NVIDIA GB10 with shared memory. These figures exclude driver overhead and do not establish a minimum GPU size.

## Installation

```bash
python -m pip install modeva-core==0.1.0.post1
```

Core and Pro share Python import names. Use a separate environment for each edition.

Documentation and examples are in the [MoDeVa Core repository](https://github.com/knowlytix/modeva-core). Please report installation problems through [GitHub Issues](https://github.com/knowlytix/modeva-core/issues).

## License

Core is available for internal use under the [PolyForm Internal Use License 1.0.0](https://github.com/knowlytix/modeva-core/blob/main/LICENSE.md). The [package notices](https://github.com/knowlytix/modeva-core/blob/main/NOTICE) identify the GMS components covered by the [Apache License 2.0](https://github.com/knowlytix/modeva-core/blob/main/LICENSE-APACHE).
