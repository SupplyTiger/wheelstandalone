#!/usr/bin/env python3
"""Fail if old gatekeeping returns outside archive/ (GATE-REMOVAL-RULE.md).

Scans every tracked text file. Exits 1 and lists file:line for each hit.
Allowed: archive/, this script, the gate-guard workflow, GATE-REMOVAL-RULE.md.

    python3 tools/gate_guard.py           # scan the repo
    python3 tools/gate_guard.py --self-test
"""
import re
import subprocess
import sys

PATTERNS = [
    r"\bVAS\b", r"\bvas[_-]",
    r"score[ _-]?gate", r"gate[ _-]scores?\b",
    r"auto[ _-]?accept[ _-]scorecard", r"scorecard[ _-](threshold|gate|decides|pass|rollout)",
    r"pass(es|ed)? the scorecard",
    r"\bclassifier\b", r"classification[ _-](review|hold|gate|notice|escalat|floor)",
    r"(restricted|provisional|human) classification",
    r"\bveto", r"dissent (is|as) a",
    r"step[ _-]?15\b", r"showstopper", r"gatekeeper",
    r"unanimous pass", r"mandatory gate",
    r"(min(imum)?|pass(ing)?)[ _-]score", r"score[ _-]threshold",
    r"routing gate", r"fix\s+blocks", r"blocks shipping",
    r"budget:(continue|stop|cancel)", r"over[_-]budget", r"budget andon",
    r"budget-holds",
]
# Case-sensitive: "striker" in lowercase is the fight-animation field for the
# character landing a hit; the removed risk score is "Striker" / striker.py.
CASED = [r"\bStriker\b", r"\bSTRIKER", r"\bstriker(_v2|_score|\.py)"]
BANNED = re.compile("|".join(f"(?:{p})" for p in PATTERNS), re.IGNORECASE)
BANNED_CASED = re.compile("|".join(f"(?:{p})" for p in CASED))
ALLOWED_PREFIXES = ("archive/",)
ALLOWED_FILES = {"tools/gate_guard.py", ".github/workflows/gate-guard.yml", "GATE-REMOVAL-RULE.md"}


def allowed(path):
    return path in ALLOWED_FILES or path.startswith(ALLOWED_PREFIXES)


def tracked_files():
    out = subprocess.run(["git", "ls-files", "-z"], capture_output=True, check=True).stdout
    return [p for p in out.decode("utf-8", "surrogateescape").split("\0") if p]


def scan(paths, read=lambda p: open(p, "rb").read()):
    hits = []
    for path in paths:
        if allowed(path):
            continue
        try:
            data = read(path)
        except (FileNotFoundError, IsADirectoryError):
            continue
        if b"\0" in data[:8192]:
            continue  # binary
        for number, line in enumerate(data.decode("utf-8", "replace").splitlines(), 1):
            match = BANNED.search(line) or BANNED_CASED.search(line)
            if match:
                hits.append(f"{path}:{number}: {match.group(0)!r}: {line.strip()[:160]}")
    return hits


def self_test():
    files = {"a.md": b"VAS >= 70 to publish", "archive/old.md": b"Striker 4.2",
             "b.py": b"score_gate.check(spec)", "c.md": b"Held: restricted classification review",
             "d.md": b"a written dissent is a veto", "e.md": b"no duplicates, receipts, stop orders",
             "f.md": b"threshold for the image mask", "g.bin": b"\0VAS",
             "h.py": b'e.get("striker") lands the hit', "i.md": b"STRIKER-SCORE-V2.md spec", "j.md": b"any FIX blocks shipping",
             "k.md": b"held over_budget, add budget:continue"}
    hits = scan(files, read=files.__getitem__)
    flagged = {h.split(":", 1)[0] for h in hits}
    assert flagged == {"a.md", "b.py", "c.md", "d.md", "i.md", "j.md", "k.md"}, flagged
    print("gate_guard self-test OK")


def main(argv):
    if "--self-test" in argv:
        self_test()
        return 0
    hits = scan(tracked_files())
    if hits:
        print("Old gatekeeping found outside archive/ (see GATE-REMOVAL-RULE.md):")
        print("\n".join(hits))
        return 1
    print("gate_guard: clean")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
