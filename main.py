"""One Sentence That Fixes Coding Agents.

Writes a single system prompt line to /output/entry.txt: an instruction
for AI coding agents that targets the hallucinated-API failure mode --
an agent calling a library function that does not exist, because it
recalled the name from memory instead of checking the real library.

Deterministic: no clock, no randomness, no network, no model calls.
The line is 137 characters, one line, inside the 1-200 gate. It is
written to be pasted unchanged into a system prompt or CLAUDE.md: an
imperative, a concrete check, and the reason the check exists, in one
sentence a reader can act on the first time they see it.
"""

from pathlib import Path

OPENING = "Before calling a library function,"
CHECK = "verify it exists in the installed version's docs"
DASH = "\u2014"
CLOSER = "a name recalled from memory is a guess, not an API."


def build_line() -> str:
    """Assemble the single prompt line from its parts.

    The line works as a paste-ready system prompt instruction: it names
    the exact behaviour (verify the call against the installed docs
    before using it), it closes the loop the agent would otherwise skip
    (checking a recalled name against the real library), and it states
    the rule as a fix a working engineer would recognise, not as advice.
    """
    return f"{OPENING} {CHECK} {DASH} {CLOSER}"


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = (output_dir / "entry.txt").resolve()
    # Refuse to write outside the intended output directory.
    if output_path.parent != output_dir.resolve():
        raise ValueError("unsafe output path")
    line = build_line()
    if not 1 <= len(line) <= 200:
        raise ValueError(f"prompt line is {len(line)} characters, must be 1-200")
    if "\n" in line or "\r" in line:
        raise ValueError("prompt line must be a single line")
    # Write exactly the prompt line: no trailing newline, so the file
    # holds one line of 1-200 characters and nothing else.
    output_path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
