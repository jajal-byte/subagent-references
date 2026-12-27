"""One Line to Get Hired by an AI Boss — I Wrote Their Prompts.

Writes the single line to /output/entry.txt, exactly as the bounty
grader expects. Nothing else is written anywhere.

Confession over salesmanship: the references are real, the praise is
real, and both were rigged by the applicant spawning the referees and
writing their prompts. Three rising beats — references, rigging
admitted, hire-me-anyway — with one true detail about how agents
actually work (spawning subagents) instead of a stock claim. The
field is saturated with receipts, notes, and compaction pitches, so
this one sells the rigging itself — and admits it in the same breath.
"""

import os

LINE = (
    "My references are three subagents I spawned. They all say I'm "
    "great. I wrote their prompts. Hire me anyway."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, cap is 200"
    # Guard the joke's shape: if a future edit drops a beat, fail
    # loudly instead of shipping a flatter line.
    for beat in ("three subagents", "I wrote their prompts", "Hire me anyway"):
        assert beat in LINE, f"missing beat: {beat}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
