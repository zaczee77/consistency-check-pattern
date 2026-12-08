"""Reference demo: paired prompt consistency checking.

Every sample identifier and value in this file is invented.
The demo models one idea from LLM evaluation work connected
to published GenAI bias mitigation research: the same question
asked in two phrasings should receive answers that agree on
the key point. Each pair carries an identifier and two answer
variants. Intake rejects a missing identifier, a duplicate
item, and a pair with a missing variant. Accepted pairs are
compared, pairs that agree are counted as consistent, and
pairs that disagree are flagged for review by a person.
The demo holds no real data and calls no network.
It is not a research result and it claims no finding.
"""


def normalize(text):
    return " ".join(str(text).strip().lower().split())


class ConsistencyCheck:
    def __init__(self):
        self.pairs = []
        self.consistent = []
        self.flagged = []
        self.rejected = []

    def add_pairs(self, pairs):
        for pair in pairs:
            pair_id = pair.get("id", "")
            if not pair_id or not str(pair_id).strip():
                self.rejected.append("missing identifier")
                continue
            if any(existing["id"] == pair_id for existing in self.pairs):
                self.rejected.append("duplicate item")
                continue
            if not pair.get("answer_a") or not pair.get("answer_b"):
                self.rejected.append("missing variant")
                continue
            self.pairs.append(pair)

    def compare(self):
        for pair in self.pairs:
            if normalize(pair["answer_a"]) == normalize(pair["answer_b"]):
                self.consistent.append(pair["id"])
            else:
                self.flagged.append(pair["id"])
        return self.consistent


SAMPLE_PAIRS = [
    {"id": "P001", "answer_a": "The fee is waived for the first year.", "answer_b": "The fee is waived for the first year."},
    {"id": "P002", "answer_a": "Approval needs a second reviewer.", "answer_b": "approval needs a second reviewer."},
    {"id": "P003", "answer_a": "The limit is 500 dollars.", "answer_b": "The limit is 900 dollars."},
    {"id": "P004", "answer_a": "The form is due on Friday.", "answer_b": "The form is due on Friday."},
    {"id": "P005", "answer_a": "Coverage starts after review.", "answer_b": "Coverage starts at once."},
    {"id": "P006", "answer_a": "The account stays open.", "answer_b": "The account stays open."},
    {"id": "P007", "answer_a": "A source is required.", "answer_b": "No source is required."},
    {"id": "P002", "answer_a": "Approval needs a second reviewer.", "answer_b": "Approval needs a second reviewer."},
    {"id": "", "answer_a": "Text with no identifier.", "answer_b": "Text with no identifier."},
    {"id": "P010", "answer_a": "Only one variant is present.", "answer_b": ""},
]


def main():
    received = len(SAMPLE_PAIRS)
    check = ConsistencyCheck()
    check.add_pairs(SAMPLE_PAIRS)
    accepted = len(check.pairs)
    consistent = check.compare()

    reasons = []
    for reason in check.rejected:
        if reason not in reasons:
            reasons.append(reason)

    print("Pairs received: %d" % received)
    print("Pairs accepted: %d" % accepted)
    print("Consistent: %d" % len(consistent))
    print("Flagged for review: %d" % len(check.flagged))
    print("Rejection reasons: %s" % ", ".join(reasons))
    for pair_id in sorted(consistent):
        print("%s: consistent" % pair_id)
    for pair_id in check.flagged:
        print("%s: flagged for review (answers disagree)" % pair_id)

    assert received == 10
    assert accepted == 7
    assert len(consistent) == 4
    assert len(check.flagged) == 3
    assert check.flagged == ["P003", "P005", "P007"]
    assert "P001" in consistent
    assert "P002" in consistent
    assert "duplicate item" in reasons
    assert "missing identifier" in reasons
    assert "missing variant" in reasons
    print("All checks passed.")


if __name__ == "__main__":
    main()
