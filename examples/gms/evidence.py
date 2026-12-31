"""Separate evidence that was not retrieved from evidence that was not cited."""

from modeva_gms.harness.diagnosis import diagnose_answer


def main():
    # All three notes are required to support the answer.
    required = ["light-note", "water-note", "soil-note"]
    # The search found two of them and one unrelated note.
    hits = ["light-note", "water-note", "pot-note"]
    # The answer cites only one of the notes that were found.
    citations = ["light-note"]

    result = diagnose_answer(required=required, hits=hits, citations=citations)
    evidence = result["evidence"]
    print("Missing:", evidence["missing"])
    print("Uncited:", evidence["uncited"])
    print("Flags:", result["flags"])

    # The soil note was never retrieved. The water note was retrieved but not cited.
    assert evidence["missing"] == [{"any_of": ["soil-note"]}]
    assert evidence["uncited"] == [{"any_of": ["water-note"]}]
    assert set(result["flags"]) == {"evidence_missing", "evidence_uncited"}

    # With complete retrieval and citation, neither problem remains.
    complete = diagnose_answer(required=required, hits=required, citations=required)
    assert complete["evidence"]["missing"] == []
    assert complete["evidence"]["uncited"] == []
    assert complete["flags"] == []


if __name__ == "__main__":
    main()
