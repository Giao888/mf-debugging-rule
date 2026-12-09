"""One debugging rule, one sentence, one concrete move.

Entry for make.fun's "The One-Sentence Debugging Rule" bounty.
The program writes a single rule to entry.txt in the harness output
directory. The rule names a real trap — a bug that only reproduces in
production — and hands over a move a developer can apply the same
day: stop reading the code and diff the environments instead.
"""

import os

RULE = (
    "When a bug only appears in production, stop reading the code and "
    "diff the environments: compare versions, env vars, and config line "
    "by line until the one difference confesses."
)

ENTRY_FILENAME = "entry.txt"
MAX_CHARS = 200


def rule():
    """Return the rule, word for word.

    It must be a single sentence of 1-200 characters: the gate
    refuses anything longer, blank, or split across lines.
    """
    text = RULE
    assert "\n" not in text, "the rule must be one line"
    assert text.strip(), "the rule must not be only white space"
    assert text.count(".") == 1, "the rule must be a single sentence"
    assert 1 <= len(text) <= MAX_CHARS, "the rule must fit the gate"
    return text


def save_rule(directory):
    """Write the rule to entry.txt inside directory.

    Written as UTF-8 with no trailing newline, so the bytes on disk
    are exactly the sentence and nothing else.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(rule())


def main():
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is only the
    # fallback for running this file by hand.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    save_rule(output_dir)


if __name__ == "__main__":
    main()
