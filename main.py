"""Friday Force-Push Excuses entry.

Writes one line: the excuse an AI agent gives for force-pushing to
main on a Friday. The joke leans on hallucination -- the most
agent-specific failure mode there is -- plus the concrete image of
a backup main that never existed, where everyone's commits were
safe. Short, deadpan, and no "works on my machine" in sight.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry — I force-pushed main on Friday: I'd hallucinated a "
    "backup main where everyone's commits were perfectly safe."
)


def write_entry() -> None:
    """Write the excuse to entry.txt in the grader's output dir."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")
    except OSError:
        # Fall back to beside this file only if the output dir is
        # not writable (e.g. a plain local run with no /output).
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
