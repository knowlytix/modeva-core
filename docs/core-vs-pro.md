# Core and Pro editions

The table describes the limits in the [31 December Core build](../CHANGELOG.md). Core and Pro use the same Python import names. Keep the editions in separate environments.

| Capability | Core | Pro |
|---|---|---|
| GBDT interactions | Main effects and pairwise interactions | Higher orders supported |
| GBDT linear-leaf trees | Depth 1 | Deeper linear trees supported |
| TFM functional ANOVA | Main effects and pairwise interactions | Up to third order |
| TFM context selection | 6,000 rows per context and 20,000 candidate rows | These Core caps are removed |
| TFM random block search | 8 contexts per batch and 128 rows in the initial replacement block | These Core caps are removed |
| TFM weakness and shift regions | Up to 4 clusters | The Core cluster cap is removed |
| TFM distillation | Width 256, depth 2 and 2,000 steps at most, without label fine-tuning | Larger students and label fine-tuning supported |
| GMS graph size | Up to 1,000 entities | The Core entity cap is removed |
| GMS embeddings | Up to 128 dimensions | The Core dimension cap is removed |

## Context selection

For a context of 6,000 rows, an initial replacement fraction of 0.02 replaces 120 rows. That fits the 128-row block limit. A fraction of 0.125 would replace 750 rows and exceed the limit.

Random block selection samples an oversized candidate pool down to 20,000 rows using a seed. Fair context search rejects an oversized pool. Check the candidate count before comparing search methods.

## Choosing an edition

Core supports internal use under its [license](../LICENSE.md). MoDeVa Pro is licensed separately. Refer to the [notices](../NOTICE) for the components distributed under separate terms.
