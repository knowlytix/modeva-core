# Release history

## [tfm-core-0.1.4](https://github.com/knowlytix/modeva-core/releases/tag/tfm-core-0.1.4)

TFM 0.1.4 adds `ContextEvidenceExplainer` and `compare_context_evidence`. They measure how labelled context records change one score, test groups of records and compare results across contexts. The [guide](docs/context-evidence.md) explains the calls and their limits. The release has eight wheels for CPython 3.12 and 3.13 on Linux ARM64, Linux x86-64, Windows x64 and macOS 15 on Apple Silicon. Python 3.13.5 is excluded. The `modeva-core` bundle is unchanged and still requires TFM 0.1.3.post1.

## [core-0.1.0.post1-r2](https://github.com/knowlytix/modeva-core/releases/tag/core-0.1.0.post1-r2)

Six new wheels support macOS 15 or later on Apple Silicon with native CPython 3.12 and 3.13. The four PyPI descriptions now list supported systems, dependencies and measured resource budgets. The new metadata matches the exclusion of CPython 3.13.5 already enforced by PyPI for the three native packages on every platform. All 18 Linux and Windows extensions are byte-for-byte identical to the original 0.1.0 release. Existing notebook version pins still select the original releases.

## [core-0.1.0](https://github.com/knowlytix/modeva-core/releases/tag/core-0.1.0)

Six Windows x64 wheels extend the release to CPython 3.12 and 3.13 on Windows. The twelve Linux wheels and the umbrella package are identical to Linux revision 2. The [requirements file](requirements.txt) selects the matching downloads and checks their [SHA-256 digests](releases/core-0.1.0/SHA256SUMS).

## [core-0.1.0-linux-r2](https://github.com/knowlytix/modeva-core/releases/tag/core-0.1.0-linux-r2)

Revision 2 adds an installer check for Linux x86-64. CPython 3.13.5 is excluded on this platform after an import failure. The compiled binaries are unchanged.

The `modeva-core` metapackage installs TFM 0.1.3, GBDT 0.1.7 and GMS 0.1.5. Each compiled package has four Linux wheels for ARM64 and x86-64 on CPython 3.12 and 3.13. Core edition limits and licenses carry over from the preview. See the [release checksums](releases/core-0.1.0-linux-r2/SHA256SUMS).

## [core-2026.12.31](https://github.com/knowlytix/modeva-core/releases/tag/core-2026.12.31)

First combined preview for CPython 3.12 on Linux ARM64. Package versions remain independent.

- GBDT 0.1.6 adds reference contrasts with explicit groupings, weights and direction.
- TFM 0.1.2 adds decision reports, paired and independent comparisons, calibration error and repeated drift monitoring.
- GMS 0.1.3.dev23+g23691253f adds model-call recording and replay, evidence tracing, answer diagnosis, reviewed question variants and matched comparisons.

This preview included a development build of GMS. The [original installation files](https://github.com/knowlytix/modeva-core/tree/core-2026.12.31) remain available.
