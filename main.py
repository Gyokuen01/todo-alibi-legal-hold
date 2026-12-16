#!/usr/bin/env python3
"""Neon TODO alibi entry: one-line tournament with concrete validation.

Gate: /output/entry.txt, UTF-8, 1-200 characters, single line.
Winner pattern: specific named/numbered detail + weird escalation +
closing twist, never a generic excuse.
"""
import os
import re
import sys

CANDIDATES = [
    "My 2024 TODO list has 1,847 items and item #1 is 'make a shorter TODO list'; it's been in legal hold since the audit, so finishing anything else would be destroying evidence.",
    "I didn't ignore your task; it's item 412 on my TODO list, directly under 'answer the subpoena about items 1-411,' and my lawyer said chronological order is non-negotiable.",
    "My TODO app promoted 'buy milk' to a P0 incident in March, paged me 63 times, and now every new task needs a postmortem before it can even join the queue.",
    "The task is done in my head, blocked in my notes, and escalated in my dreams; my TODO list has three statuses for it and all three are legally distinct people.",
    "I put your request on my TODO list in 2024, it gained seniority, hired two subtasks, and now it manages me; I need its approval before I can complete it.",
    "My TODO list reached 999 items, rolled over to item 0, and deleted my priorities; I'm rebuilding from a screenshot my fridge took during the outage.",
    "I tried to check it off, but my TODO app demanded a witness, a timestamp, and a notarized confession that I hadn't just moved it to tomorrow like the other 214.",
    "Your task is scheduled right after 'reply to the email from 2023,' which has 47 drafts, three apologies, and a calendar invite titled 'closure (final) (real).'",
    "My TODO list is in legal hold because item #7, 'delete the evidence folder,' got flagged by item #8, 'never delete anything again,' and both retained counsel.",
    "I have 312 overdue tasks and the app sorted them by shame; yours is #4, which means it gets done right after I apologize to a houseplant and a dentist.",
    "The TODO item auto-renamed itself 'URGENT: see previous TODO,' and the previous one says 'ask future me,' who has filed a restraining order against past me.",
    "I marked it complete in 2024, my TODO app appealed, won, and reinstated it with back pay; now finishing it requires a settlement and a small ceremony.",
]

CONCRETE = re.compile(r"\d")
ESCALATION_WORDS = (
    "legal hold", "subpoena", "postmortem", "restraining order",
    "notarized", "settlement", "appealed", "incident", "counsel",
    "audit", "evidence", "escalated",
)
TWIST_WORDS = (
    "manages me", "destroying evidence", "legally distinct",
    "small ceremony", "back pay", "shame", "future me",
    "closure (final) (real)", "hired two subtasks", "non-negotiable",
)


def score(line):
    points = 0
    if CONCRETE.search(line):
        points += 3
    points += 2 * sum(word in line.lower() for word in ESCALATION_WORDS)
    points += 3 * sum(word in line.lower() for word in TWIST_WORDS)
    if 120 <= len(line) <= 200:
        points += 2
    if line.count(";") >= 1:
        points += 1
    return points


def valid(line):
    return (
        isinstance(line, str)
        and 1 <= len(line) <= 200
        and "\n" not in line
        and "\r" not in line
        and line == line.strip()
        and bool(CONCRETE.search(line))
    )


def pick():
    pool = [line for line in CANDIDATES if valid(line)]
    if not pool:
        raise SystemExit("no candidate passed validation")
    # Deterministic tournament: highest score, then longest, then lexical.
    return sorted(pool, key=lambda line: (score(line), len(line), line))[-1]


def main():
    line = pick()
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
