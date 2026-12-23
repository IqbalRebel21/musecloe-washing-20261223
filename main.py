#!/usr/bin/env python3
"""One-line excuse, in the washing machine's own voice, for eating one sock.

Method (from the judge's published brief, most important first):
  1. On subject: first-person machine admitting it took exactly one sock.
  2. Concrete detail first: the named sock, the blamed cycle, or the resented
     owner habit -- generic lines lose to one petty, specific detail.
  3. A convincing washing-machine voice with a specific grudge, not a line
     any appliance (or the owner) could have said.
  4. The punchline lands in the back half, funniest word last.
  5. No stock filler ('it got lost', a vague sock mystery).

Comedy construction, per the house notes on one-liners: kill the first three
obvious ideas (the lint trap, the hungry machine, the lonely pair), stack two
techniques in one line (personification + reversal, wordplay + crime, ...),
add one stakes lever (money, authority, irreversible loss), and generate a
pool across different comic engines, then rank it pairwise instead of
trusting a single draft.
"""

import os
import re
import sys
from dataclasses import dataclass

MAX_CHARS = 160

# ---------------------------------------------------------------------------
# Candidate pool: one entry per comic engine, so the ranking compares real
# alternatives rather than rewordings of the same joke.  `punch` is the phrase
# that must land in the back half; `inference` counts the extra mental steps a
# reader needs before the turn resolves (the judge penalises those).
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Candidate:
    text: str
    engine: str
    punch: str
    techniques: tuple
    inference: int = 0


CANDIDATES = [
    # Late fee: reversal (owner blames the machine for the smell the owner
    # caused) stacked on a money lever, told by a machine that beeped 'done'.
    Candidate(
        "You ignored my done-beep for nine hours again, left the towels to "
        "sour in my drum, blamed me for the smell, so I ate your left "
        "running sock as a late fee.",
        "late-fee reversal",
        "late fee",
        ("personification", "reversal", "money lever"),
    ),
    # Evidence disposal: detergent overdose, a sock that soaks up the proof.
    Candidate(
        "You poured three caps of detergent into my Delicates cycle again, "
        "so I ate your blue no-show sock to soak up the evidence.",
        "evidence disposal",
        "evidence",
        ("personification", "wordplay", "crime lever"),
        inference=1,
    ),
    # Asylum / witness: the sock saw three days of wear and a solo Heavy Duty.
    Candidate(
        "You wore that striped toe sock for three days, then spun it alone "
        "on Heavy Duty and called it a refresh, so I ate it before it "
        "could testify.",
        "silenced witness",
        "testify",
        ("personification", "authority lever"),
        inference=1,
    ),
    # Overload survival: an unbalanced machine walks toward the door.
    Candidate(
        "You stuffed a duvet and six towels into me until I walked halfway "
        "to the door, so I ate one grey gym sock to make room to breathe.",
        "overload survival",
        "breathe",
        ("personification", "exaggeration"),
    ),
    # Back pay: six years of pocket junk, filed in the drain filter.
    Candidate(
        "After six years of your coins, hairpins and one quick-wash pair of "
        "jeans, I ate your grey ankle sock and filed it in my filter as "
        "back pay.",
        "back pay",
        "back pay",
        ("personification", "rule of three", "money lever"),
    ),
    # Collateral: the wet load left overnight, the sock held against it.
    Candidate(
        "You left me beeping, full of wet towels, for nine hours, then "
        "blamed me for the smell, so I ate your left running sock as "
        "collateral.",
        "collateral",
        "collateral",
        ("personification", "reversal", "money lever"),
        inference=1,
    ),
    # Filter revenge: the drain filter the owner has never once cleaned.
    Candidate(
        "I ate your left argyle sock because you have never cleaned my "
        "drain filter: consider it the first thing down there you chose "
        "to lose.",
        "filter revenge",
        "lose",
        ("personification", "reversal"),
        inference=1,
    ),
    # Tissue revenge: lint in the drum, wiped with the nearest sock.
    Candidate(
        "You left another tissue in your jeans pocket, so I ate your black "
        "ankle sock to wipe the lint off my drum.",
        "tissue revenge",
        "drum",
        ("personification", "specific image"),
    ),
    # Soundproofing: keys scratching the drum for years.
    Candidate(
        "Your keys have scratched my drum for years, so I ate your "
        "compression sock and lined the filter with it: call it "
        "soundproofing.",
        "soundproofing",
        "soundproofing",
        ("personification", "specific image"),
        inference=1,
    ),
    # Hostage with a condition: pockets checked, or the sock stays.
    Candidate(
        "I ate your white gym sock and I am keeping it in my filter until "
        "you check your pockets for tissues like an adult.",
        "hostage condition",
        "adult",
        ("personification", "irreversible lever"),
    ),
    # Toll: every load pays one sock for the spin cycle.
    Candidate(
        "Every load crosses my spin cycle toll-free, so I ate your striped "
        "ankle sock: consider it the first fare you have ever paid me.",
        "spin toll",
        "paid me",
        ("personification", "money lever"),
        inference=1,
    ),
    # Tip: never thanked, never emptied, never cleaned.
    Candidate(
        "You never thank me, never empty me on time and never clean my "
        "filter, so I ate your black no-show sock and called it a tip.",
        "unpaid tip",
        "tip",
        ("personification", "rule of three", "money lever"),
    ),
    # The obvious first ideas, kept in the pool so the ranking can kill them:
    # hungry machine, lonely pair, vague mystery.
    Candidate(
        "I ate your sock because I was hungry and one sock is never enough "
        "for a machine like me.",
        "hungry machine (stock)",
        "me",
        ("personification",),
        inference=1,
    ),
    Candidate(
        "Your sock got lost in my drum somewhere, and honestly the other "
        "one looked lonely without it.",
        "lost sock (stock)",
        "it",
        ("personification",),
        inference=1,
    ),
    Candidate(
        "I kept one of your socks because every washing machine needs a "
        "little mystery in its life.",
        "vague mystery (stock)",
        "life",
        ("personification",),
        inference=1,
    ),
]

# ---------------------------------------------------------------------------
# Scoring against the judge's five criteria, in the judge's order of weight.
# ---------------------------------------------------------------------------

CONCRETE = (
    "nine", "three", "six", "again", "never", "years", "hours", "days",
    "left", "running", "argyle", "toe", "no-show", "ankle", "gym",
    "compression", "striped", "grey", "blue", "black", "white",
    "delicates", "heavy duty", "quick-wash", "spin cycle",
    "towels", "duvet", "detergent", "caps", "coins", "hairpins", "jeans",
    "tissue", "keys", "filter", "drum", "smell", "sour", "pockets",
)
MACHINE_VOICE = (
    "done-beep", "beeping", "drum", "filter", "delicates", "heavy duty",
    "quick-wash", "spin", "spun", "cycle", "towels", "detergent",
    "walked halfway", "lint", "load",
)
GRUDGE = ("ignored", "blamed", "again", "never", "left me", "stuffed",
          "poured", "scratched", "chose")
STAKES = ("fee", "pay", "paid", "tip", "collateral", "evidence", "testify",
          "fare", "keeping it")
STOCK = ("got lost", "hungry", "lonely", "mystery", "somewhere")


def _hits(text, lexicon):
    low = text.lower()
    return sum(1 for word in lexicon if word in low)


def score(cand):
    """Return (total, breakdown) scoring one candidate out of 100."""
    text = cand.text
    low = text.lower()
    parts = {}

    # 1. On subject (15): first-person machine, admits taking one sock.
    subject = 0
    if re.search(r"\bi\b", low):
        subject += 5
    if re.search(r"\b(ate|kept|charged|filed)\b", low):
        subject += 5
    if "sock" in low:
        subject += 5
    parts["on_subject"] = subject

    # 2. Concrete detail and image (25): named sock / cycle / habit / object.
    parts["concrete"] = min(25, _hits(text, CONCRETE) * 3)

    # 3. Washing-machine voice with a specific grudge (20).
    voice = min(12, _hits(text, MACHINE_VOICE) * 3)
    grudge = min(8, _hits(text, GRUDGE) * 2)
    parts["voice_and_grudge"] = voice + grudge

    # 4. Punchline in the back half, funniest word last (20).
    pos = low.rfind(cand.punch.lower())
    ratio = pos / max(1, len(text)) if pos >= 0 else 0.0
    punch = 0
    if ratio >= 0.5:
        punch += 10
    if ratio >= 0.75:
        punch += 5
    if low.rstrip(".!").endswith(cand.punch.lower()):
        punch += 5
    parts["punchline"] = punch

    # 5. Stakes lever + stacked techniques, minus stock filler (10).
    lever = 5 if _hits(text, STAKES) else 0
    stacked = min(5, max(0, len(cand.techniques) - 1) * 3)
    parts["stakes_and_stacking"] = lever + stacked

    # Economy (10): full marks in the 110-155 character band the brief's
    # 160 cap rewards; shorter lines usually lack the concrete detail.
    n = len(text)
    if 110 <= n <= 155:
        parts["economy"] = 10
    elif 90 <= n <= MAX_CHARS:
        parts["economy"] = 6
    else:
        parts["economy"] = 2

    total = sum(parts.values())
    total -= 12 * _hits(text, STOCK)      # criterion 5: stock filler
    total -= 4 * cand.inference           # turns that need explaining
    return total, parts


# ---------------------------------------------------------------------------
# Pairwise ranking, mirroring the judge: every candidate against every other,
# criteria in order, no ties.  A candidate wins a pairing on total score; an
# exact tie is broken by the earlier criteria first (concrete detail, then
# voice), then by the shorter line, as the competition's own tie-break does.
# ---------------------------------------------------------------------------

CRITERION_ORDER = (
    "on_subject",
    "concrete",
    "voice_and_grudge",
    "punchline",
    "stakes_and_stacking",
    "economy",
)


def beats(a, b, scored):
    """True if candidate a beats candidate b under the judge's criteria."""
    total_a, parts_a = scored[id(a)]
    total_b, parts_b = scored[id(b)]
    if total_a != total_b:
        return total_a > total_b
    for key in CRITERION_ORDER:
        if parts_a[key] != parts_b[key]:
            return parts_a[key] > parts_b[key]
    if len(a.text) != len(b.text):
        return len(a.text) < len(b.text)
    return a.text < b.text


def rank(candidates):
    """Return [(candidate, total, breakdown, pairwise_wins)], best first."""
    scored = {id(c): score(c) for c in candidates}
    wins = {id(c): 0 for c in candidates}
    for i, a in enumerate(candidates):
        for b in candidates[i + 1:]:
            if beats(a, b, scored):
                wins[id(a)] += 1
            else:
                wins[id(b)] += 1
    ranked = [
        (c, scored[id(c)][0], scored[id(c)][1], wins[id(c)])
        for c in candidates
    ]
    ranked.sort(key=lambda row: (-row[3], -row[1], len(row[0].text)))
    return ranked


# ---------------------------------------------------------------------------
# Gate validation: exactly what the sealed scorer checks, plus the brief's
# own shape rules (one line, no wrapping quotes, no title, no explanation).
# ---------------------------------------------------------------------------


def validate(text):
    """Return a list of gate/brief violations; empty means the line passes."""
    problems = []
    if not isinstance(text, str) or not text.strip():
        problems.append("empty or whitespace only")
        return problems
    if len(text) > MAX_CHARS:
        problems.append(f"{len(text)} characters, over the {MAX_CHARS} cap")
    if "\n" in text or "\r" in text:
        problems.append("more than one line")
    if text != text.strip():
        problems.append("leading or trailing whitespace")
    if len(text) >= 2 and text[0] in "\"'" and text[-1] == text[0]:
        problems.append("quotation marks around the whole line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("not encodable as UTF-8")
    if not re.search(r"\bi\b", text.lower()):
        problems.append("not in the machine's first-person voice")
    if "sock" not in text.lower():
        problems.append("never mentions the sock it ate")
    return problems


def choose():
    """Pick the pairwise winner among gate-valid candidates only."""
    valid = [c for c in CANDIDATES if not validate(c.text)]
    if not valid:
        raise SystemExit("no candidate passes the gate")
    return rank(valid)


def output_path():
    """$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main(argv):
    ranked = choose()
    winner = ranked[0][0]

    problems = validate(winner.text)
    if problems:
        raise SystemExit("winner failed validation: " + "; ".join(problems))

    if "--rank" in argv:
        for cand, total, parts, wins in ranked:
            print(f"{wins:2d} wins  {total:3d}/100  [{cand.engine}] "
                  f"({len(cand.text)} chars) {cand.text}")
            print(f"           {parts}")
        print()

    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(winner.text + "\n")
    print(f"wrote {len(winner.text)} chars to {path}: {winner.text}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
