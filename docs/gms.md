# GMS Core for evidence and answer checks

`diagnose_answer` compares the evidence an answer requires with the units that were
retrieved and cited. The two flags identify different omissions.

- **Missing evidence** means a required unit was not retrieved.
- **Uncited evidence** means the answer omitted a citation for a required unit that was retrieved.

```python
from modeva_gms.harness.diagnosis import diagnose_answer
```

## Example

The example uses simple IDs for synthetic plant notes. It needs no language model,
graph or network connection. Run the example from the repository root.

```bash
python examples/gms/evidence.py
```

| Required note | Retrieved | Cited | Result |
| --- | --- | --- | --- |
| `light-note` | yes | yes | complete |
| `water-note` | yes | no | uncited |
| `soil-note` | no | no | missing |

The flags are `evidence_missing` and `evidence_uncited`. A missing unit points to
the retrieval step, while an uncited unit points to the answer step.

A flat list in `required` means that every ID is needed. A list of lists gives
alternatives, each sufficient by itself. Use `citations=[]` when the answer cites
nothing and `citations=None` when the citations are not known.

### Limitations

- The function compares IDs. It does not read the answer or judge whether it is correct.
- The user must supply the correct required evidence.
- Citation labels must match exactly.
- The flags describe what was observed. They do not prove a cause.

## Related APIs

```python
from modeva_gms.knowledge.evidence import trace_evidence
from modeva_gms.knowledge.model_session import ModelSession
from modeva_gms.harness.graphdoe import materialize_cases, paired_effects
```

### `trace_evidence`

This function finds the statements and source spans behind given answer paths in a
graph snapshot. Its result can be passed to `diagnose_answer` as `required`. It
traces only the paths it receives, and a supported path does not show that the
source itself is true.

### `ModelSession`

This class records model calls and replays them offline. Use `from_backend` and
`record` to save calls, and `replay` to read them back. Replay requires the same
messages and settings. An unrecorded request raises an error. Replay repeats saved
replies and does not test how a live model would respond. Recordings may contain
sensitive prompts and replies, so review them before sharing.

### `materialize_cases` and `paired_effects`

`materialize_cases` writes variants of base questions from a design and attaches
reviews of their exact text. `paired_effects` compares answers to accepted variants
of the same base question that differ in exactly one factor.

Failed cases remain in the case set, and unmatched cases are reported. The reviews
are supplied by the user. The estimated effects apply to the tested questions and
responses, and they may not extend to other questions or models.
