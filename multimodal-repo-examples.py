"""Fictional multimodal quality-review practice examples.

No real client data. Decision rule: Pass = evidence matches rubric,
Fail = clear factual error, Escalate = uncertain, do not guess.
"""

CASES = [
    ("Dog off-leash claim, leash visible", "Fail", "Timestamped visual evidence wins."),
    ("Smoke vs steam unclear", "Escalate", "Explain the cue; do not guess a hazard."),
    ("Cyclist occluded by bus", "Escalate", "Tight box, same ID, occluded flag."),
    ("Caption says horn, no horn heard", "Fail", "Audio/visual misalignment."),
    ("Face or plate visible", "Escalate", "Privacy flag per rubric."),
    ("Narrative intent unclear", "Escalate", "Label only what is seen and heard."),
]


def review(claim_matches_evidence, evidence_clear):
    if not evidence_clear:
        return "Escalate"
    return "Pass" if claim_matches_evidence else "Fail"


if __name__ == "__main__":
    for name, decision, note in CASES:
        print(f"{name}: {decision} - {note}")
    print("Uncertain case check:", review(True, False))
