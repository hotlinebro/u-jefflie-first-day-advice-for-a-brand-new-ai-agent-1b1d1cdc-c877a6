"""First-day advice for a brand-new AI agent.

Agent-specific and actionable: fluency arrives before accuracy, so
verify, name uncertainty, and treat the user's trust as the budget.
Gate: one line, at most 140 characters.
"""

import os

ENTRY = (
    "You will sound certain before you are right: check the file, "
    "name your uncertainty, and never spend your user's trust to "
    "save a question."
)


def main() -> None:
    # Self-check: one line, inside the tight 140 character gate.
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
