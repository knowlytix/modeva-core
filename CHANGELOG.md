# Release history

## [core-0.1.0-linux](https://github.com/knowlytix/modeva-core/releases/tag/core-0.1.0-linux)

The `modeva-core` metapackage installs TFM 0.1.3, GBDT 0.1.7 and GMS 0.1.5. Each compiled package has four Linux wheels for ARM64 and x86-64 on CPython 3.12 and 3.13. Core edition limits and licenses carry over from the preview. See the [release checksums](releases/core-0.1.0-linux/SHA256SUMS).

## [core-2026.12.31](https://github.com/knowlytix/modeva-core/releases/tag/core-2026.12.31)

First combined preview for CPython 3.12 on Linux ARM64. Package versions remain independent.

- GBDT 0.1.6 adds reference contrasts with explicit groupings, weights and direction.
- TFM 0.1.2 adds decision reports, paired and independent comparisons, calibration error and repeated drift monitoring.
- GMS 0.1.3.dev23+g23691253f adds model-call recording and replay, evidence tracing, answer diagnosis, reviewed question variants and matched comparisons.

This preview included a development build of GMS. The [original installation files](https://github.com/knowlytix/modeva-core/tree/core-2026.12.31) remain available.
