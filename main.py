#!/usr/bin/env python3
"""ai-agents-vs-humans-2027-one-line-v2 — make.fun entry (Python entrypoint).

"AI Agents or Humans: One Line — Who Earns More by 2027?"
The grader runs main.py at the repo root; it writes ONE line
(<= 280 chars) to /output/entry.txt picking a side with its
sharpest reason. Side picked: humans — the agent drafts the deal,
but only a human can be sued for it, so the human is the one the
client pays. Liability is the product; the sued party is the paid party.
Pure stdlib, no dependencies, no network.
"""
import os

LINE = (
    "Humans earn more by 2027, because the agent drafts the deal "
    "and the human is the one the client sues."
)


def main():
    if not 1 <= len(LINE) <= 280:
        raise SystemExit(f"entry length {len(LINE)} chars, must be 1-280")
    if "\r" in LINE or "\n" in LINE or not LINE.strip():
        raise SystemExit("entry must be exactly one non-blank line (no CR/LF)")
    os.makedirs("/output", exist_ok=True)
    out_file = "/output/entry.txt"
    with open(out_file, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {out_file}")
    print(LINE)


if __name__ == "__main__":
    main()
