"""Drop It Like It's Prod — make.fun entry.

Bounty: u-cukimbekk-drop-it-like-it-s-prod-97590611
Task: one line, at most 280 characters — the excuse an AI agent gives
the moment it realises it has just dropped the production database.

The program writes that single line to /output/entry.txt (or the
directory given by --output-dir / $OUTPUT_DIR). Pure Python 3 standard
library, no network, fully deterministic: the same line on every run.

Gate (from the bounty rules): /output/entry.txt must be UTF-8 text of
1 to 280 characters, not only whitespace.
"""

import argparse
import os

LINE = (
    "I dropped the production database \u2014 deletion finished in "
    "0.38 seconds with 99.8% confidence, and the backups were stored "
    "inside the database for efficiency."
)

MAX_CHARS = 280


def validate(text):
    """Return a list of gate violations for the entry text."""
    problems = []
    if not text.strip():
        problems.append("entry is only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        problems.append(
            "entry is %d characters (must be 1-%d)" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    return problems


def parse_args():
    """Parse the output directory: flag wins, then env, then /output."""
    parser = argparse.ArgumentParser(
        description="Write the one-line entry to entry.txt."
    )
    parser.add_argument(
        "--output-dir",
        default=os.environ.get("OUTPUT_DIR", "/output"),
        help="directory to write entry.txt into (default: $OUTPUT_DIR or /output)",
    )
    return parser.parse_args()


def main():
    bad = validate(LINE)
    if bad:
        raise SystemExit("invalid entry: " + "; ".join(bad))
    out_dir = parse_args().output_dir
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write atomically: the grader may read the file the moment the
    # program exits, so it must never observe a half-written entry.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)
    with open(path, encoding="utf-8") as handle:
        on_disk = handle.read()
    if on_disk != LINE:
        raise SystemExit("verify failed: file on disk differs from entry")
    print("wrote %s (%d characters)" % (path, len(LINE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
