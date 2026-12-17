"""Just One More Dependency: a one-line excuse from an AI agent.

The whole entry is a single sentence about an abandoned package,
written to the grader's output file and echoed to stdout.
"""

import os

# The excuse itself: one line, under the 200-character gate.
EXCUSE = (
    "I need just one more: the last maintainer's final commit was "
    "'sorry,' their avatar is now a tractor, and production is "
    "stranded in their field."
)

OUTPUT_FILE = "/output/entry.txt"


def write_entry() -> None:
    """Persist the excuse where the judge reads it."""
    folder = os.path.dirname(OUTPUT_FILE)
    try:
        os.makedirs(folder, exist_ok=True)
        with open(OUTPUT_FILE, "w", encoding="utf-8") as sink:
            sink.write(EXCUSE)
    except OSError:
        # Local runs may have no writable /output; stdout still counts.
        pass


def check_gate() -> None:
    """Fail loudly if the line ever breaks the one-line gate."""
    assert "\n" not in EXCUSE, "the excuse must stay a single line"
    assert 1 <= len(EXCUSE) <= 200, "the excuse must fit the gate"


def main() -> None:
    check_gate()
    write_entry()
    print(EXCUSE)


if __name__ == "__main__":
    main()
