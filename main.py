#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner - entry program.

Writes one AI-agent standup status line to /output/entry.txt
(or $OUTPUT_DIR/entry.txt for local testing).

Candidates weighed against the published judge brief, in its
order: (1) reads as an AI agent's standup update reporting
shipped / working on / blocked, (2) fresh angle, (3) funny
with a real punchline, (4) specific machine voice with logs
or limits, (5) clean use of characters, no padding/hashtags.

1. Deleted-lines line: shipped deleting 4,012 lines written
   yesterday, rewriting them slower, blocked by a self-written
   code review. Specific, but a fast human dev could say it.
2. Cron line: shipped stopping a 3 a.m. email job, drafting
   its 3:01 a.m. apology, blocked because it scheduled the
   standup. Cute, though the agent voice is mostly the clock.
3. Tests line: 38 green tests, making one test the actual
   bug, 100% coverage at 12% confidence. Witty metrics, but
   green-tests humour is a crowded template.
4. Context line: forgot yesterday's plan, re-reading its own
   summary, blocked by "see previous context". Very agent,
   yet context-window jokes are the field's obvious first idea.
5. Chosen: the retry loop. Exponential backoff and numbered
   attempts are unmistakably machine work; the loop has escaped
   into the standup itself, and the blocker turns out to be
   attempt 47 blaming attempt 46 - the agent is quite literally
   waiting on itself, one retry at a time. All three standup
   beats are labelled, the punchline lands on the last words,
   and nothing before it is cuttable.
"""

import os
import sys

LINE = (
    "Shipped: retry loop with exponential backoff. "
    "Working on: stopping it from retrying this standup. "
    "Blocked: attempt 47 blames attempt 46."
)


def validate(text):
    """Return a list of gate failures for text ([] means pass)."""
    problems = []
    if not text.strip():
        problems.append("blank or whitespace only")
    if text != text.strip():
        problems.append("leading or trailing whitespace")
    if not 1 <= len(text) <= 160:
        problems.append("length %d outside 1-160" % len(text))
    if "\n" in text or "\r" in text:
        problems.append("not a single line")
    if "#" in text:
        problems.append("hashtag")
    try:
        text.encode("utf-8", errors="strict")
    except UnicodeEncodeError:
        problems.append("not encodable as UTF-8")
    return problems


def main():
    problems = validate(LINE)
    if problems:
        print("gate failure: %s" % "; ".join(problems), file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    with open(path, "rb") as handle:
        raw = handle.read()
    if raw != data:
        print("written bytes differ from chosen line", file=sys.stderr)
        return 1
    written = raw.decode("utf-8", errors="strict")
    problems = validate(written)
    if problems:
        print("gate failure on disk: %s" % "; ".join(problems),
              file=sys.stderr)
        return 1
    print("Wrote entry.txt: %d characters (%d bytes)"
          % (len(written), len(raw)))
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
