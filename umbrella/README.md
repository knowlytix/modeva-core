# MoDeVa Core

`modeva-core` installs a tested set of the three MoDeVa Core packages. The wheel holds metadata and license files, and pip resolves the compiled packages as dependencies.

| Package | Version | Import | Purpose |
|---|---|---|---|
| `modeva-tfm-core` | 0.1.3 | `modeva_tfm` | Evaluate decisions and monitor changes in a population |
| `modeva-gbdt-core` | 0.1.7 | `modeva_gbdt` | Explain tree models |
| `modeva-gms-core` | 0.1.5 | `modeva_gms` | Trace the evidence behind an answer |

## Installation

```bash
python -m pip install modeva-core==0.1.0
```

Use CPython 3.12 or 3.13. For Linux x86-64 and ARM64, use glibc 2.28 or later. Check the [release files](https://github.com/knowlytix/modeva-core/releases) for the available platforms. A Windows x86-64 installation requires a matching `win_amd64` wheel for each package.

Core and Pro share Python import names. Use a separate environment for each edition.

Documentation and examples are in the [MoDeVa Core repository](https://github.com/knowlytix/modeva-core). Please report installation problems through [GitHub Issues](https://github.com/knowlytix/modeva-core/issues).

## License

Core is available for internal use under the [PolyForm Internal Use License 1.0.0](https://github.com/knowlytix/modeva-core/blob/main/LICENSE.md). The [package notices](https://github.com/knowlytix/modeva-core/blob/main/NOTICE) identify the GMS components covered by the [Apache License 2.0](https://github.com/knowlytix/modeva-core/blob/main/LICENSE-APACHE).
