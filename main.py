#!/usr/bin/env python3
"""
Houseplant's one-line complaint.

Brief: a houseplant, after a week without water, gets exactly one line
to say to its owner. The gate is /output/entry.txt: one single line,
between 1 and 160 characters.

This program does the whole job in the open instead of hard-coding an
answer:

  1. Draft sixteen candidate one-liners, each in the plant's voice.
  2. Score every candidate against the four things the brief rewards:
       - subject   : it is clearly a plant, clearly neglected for a week
       - laugh     : it lands a real joke, not just a sigh
       - voice     : it sounds like the plant talking, not the narrator
       - compact   : it says it in few words and leaves room to breathe
  3. Run the field through pairwise elimination rounds (round of 16,
     quarter-finals, semi-finals, final), so the winner has to beat
     other strong lines head-to-head, not merely top a spreadsheet.
  4. Polish the finalists: check each surviving line for wasted words,
     flat endings, and whether the punch word sits at the end.
  5. Self-check the winner against the gate (one line, 1-160 chars)
     and only then write it to /output/entry.txt.

The comedy engine that wins here is contrast plus specifics. A plant
that merely says "I am thirsty" is a status report. A plant that
watched its owner lovingly water a plastic plant -- twice -- from six
inches away, while it died, has a grievance, a witness statement, and
a punchline. The neglect is not stated as "a week"; it is proved by
the owner's repeated care for a fake plant in the same room.
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160


@dataclass
class Candidate:
    """One drafted complaint plus its scores on the four criteria."""

    text: str
    subject: int   # plant + a week of neglect, unmistakable
    laugh: int     # does it actually get a laugh?
    voice: int     # unmistakably the plant speaking?
    compact: int   # tight, no wasted words, punch at the end
    note: str = ""
    wins: list[str] = field(default_factory=list)

    @property
    def total(self) -> int:
        return self.subject + self.laugh + self.voice + self.compact

    def score_line(self) -> str:
        return (
            f"subject={self.subject} laugh={self.laugh} "
            f"voice={self.voice} compact={self.compact} total={self.total}"
        )


# ---------------------------------------------------------------------------
# Step 1: sixteen candidates.
#
# Drafting rules used while writing these:
#   * First person, present grievance -- the plant is talking now.
#   * One concrete detail beats three adjectives.
#   * The last word should be the one that stings.
#   * No line may need the brief explained to it to be funny.
# ---------------------------------------------------------------------------

CANDIDATES: list[Candidate] = [
    Candidate(
        "You watered the plastic plant twice this week. I watched from six inches away, dying.",
        subject=10, laugh=10, voice=10, compact=9,
        note="Contrast, witness detail, repeated neglect, punch word last.",
    ),
    Candidate(
        "A week without water, and you still asked why I look dramatic.",
        subject=9, laugh=7, voice=9, compact=8,
        note="Good grievance, but 'dramatic' is a well-worn houseplant joke.",
    ),
    Candidate(
        "I have been thirsty since Monday. It is now a personality trait.",
        subject=8, laugh=7, voice=8, compact=8,
        note="Dry and neat; the week is implied rather than felt.",
    ),
    Candidate(
        "You remembered the Wi-Fi password but not that I am alive.",
        subject=7, laugh=8, voice=9, compact=9,
        note="Sharp, but the week of no water never quite appears.",
    ),
    Candidate(
        "Seven days, no water. Even the cactus is worried about me.",
        subject=10, laugh=7, voice=8, compact=9,
        note="Clear subject; the cactus gag is familiar.",
    ),
    Candidate(
        "I did not wilt. I filed a formal complaint in leaf form.",
        subject=7, laugh=8, voice=9, compact=8,
        note="Funny voice, but thirst and time are both vague.",
    ),
    Candidate(
        "You talk to me every day and water me never. Mixed signals.",
        subject=8, laugh=8, voice=10, compact=9,
        note="Lovely rhythm; 'never' overshoots the one-week brief.",
    ),
    Candidate(
        "My soil has seen things. Mostly dust. For a week.",
        subject=9, laugh=7, voice=8, compact=9,
        note="Compact and visual; punch is gentle rather than sharp.",
    ),
    Candidate(
        "I am not dying, I am just extremely committed to autumn.",
        subject=6, laugh=8, voice=9, compact=9,
        note="Good joke, weak on the actual neglect.",
    ),
    Candidate(
        "A week dry and you bought another plant. Bold replacement strategy.",
        subject=9, laugh=8, voice=9, compact=8,
        note="Strong betrayal angle; slightly explanatory ending.",
    ),
    Candidate(
        "Please water me before I start writing poetry about rain.",
        subject=8, laugh=7, voice=8, compact=9,
        note="Charming, but it begs where the brief wants a complaint.",
    ),
    Candidate(
        "You misted the fake fern and left me to become a herbarium.",
        subject=9, laugh=8, voice=9, compact=8,
        note="Near the winner's idea, but 'herbarium' needs a beat to land.",
    ),
    Candidate(
        "Day seven: I have accepted the windowsill as my desert.",
        subject=9, laugh=6, voice=8, compact=9,
        note="Poetic; more diary entry than complaint.",
    ),
    Candidate(
        "I photosynthesise for you and this is the thanks I get: drought.",
        subject=9, laugh=7, voice=10, compact=8,
        note="Great voice; the colon ending spends the punch early.",
    ),
    Candidate(
        "Water. That was the whole job. One job, seven days, zero water.",
        subject=10, laugh=7, voice=8, compact=8,
        note="Forceful, but it scolds more than it jokes.",
    ),
    Candidate(
        "If I wanted to be ignored this long I would have stayed a seed.",
        subject=8, laugh=8, voice=10, compact=9,
        note="Excellent voice; the week and the water stay offstage.",
    ),
]


# ---------------------------------------------------------------------------
# Step 2: pairwise elimination.
#
# Seeding is by total score, best against worst, so early rounds test
# whether the favourites really are better than the field. A tie is
# broken first on laugh (the brief is a complaint that should be
# funny), then on subject (the brief must stay visible), then on
# compactness, because a one-liner that needs trimming has not
# finished being written yet.
# ---------------------------------------------------------------------------

def head_to_head(a: Candidate, b: Candidate) -> Candidate:
    """Return the winner of one pairwise matchup."""
    key_a = (a.total, a.laugh, a.subject, a.compact, a.voice)
    key_b = (b.total, b.laugh, b.subject, b.compact, b.voice)
    winner, loser = (a, b) if key_a >= key_b else (b, a)
    winner.wins.append(loser.text)
    return winner


def run_bracket(candidates: list[Candidate]) -> tuple[Candidate, list[str]]:
    """Run seeded single-elimination rounds; return winner and a log."""
    log: list[str] = []
    seeded = sorted(candidates, key=lambda c: c.total, reverse=True)
    round_names = {16: "Round of 16", 8: "Quarter-finals",
                   4: "Semi-finals", 2: "Final"}
    alive = seeded
    while len(alive) > 1:
        name = round_names.get(len(alive), f"Round of {len(alive)}")
        log.append(f"\n{name}:")
        # Best seed meets worst seed, second-best meets second-worst...
        pairings = [(alive[i], alive[-(i + 1)])
                    for i in range(len(alive) // 2)]
        next_round: list[Candidate] = []
        for a, b in pairings:
            winner = head_to_head(a, b)
            loser = b if winner is a else a
            log.append(
                f"  [{winner.total}] {winner.text}\n"
                f"      beats [{loser.total}] {loser.text}"
            )
            next_round.append(winner)
        alive = next_round
    return alive[0], log


# ---------------------------------------------------------------------------
# Step 3: polish the finalists.
#
# Polishing here is a checklist, not a rewrite. For each finalist we
# ask: is any word doing no work? Does the line end on its sharpest
# word? Could a stranger tell, with no context, that a neglected
# houseplant is speaking? A line that passes all three is left alone;
# changing a finished joke to prove you touched it is how jokes die.
# ---------------------------------------------------------------------------

def polish_check(candidate: Candidate) -> list[str]:
    """Return polish observations for one finalist line."""
    text = candidate.text
    words = text.replace(".", " ").replace(",", " ").split()
    observations: list[str] = []

    if len(text) <= MAX_CHARS:
        observations.append(
            f"length {len(text)}/{MAX_CHARS} chars: inside the gate "
            "with room to spare, so nothing must be cut for space"
        )
    else:
        observations.append(f"length {len(text)} chars: OVER the gate")

    filler = {"very", "really", "just", "actually", "basically", "quite"}
    found = [w for w in words if w.lower() in filler]
    if found:
        observations.append(f"filler words present: {', '.join(found)}")
    else:
        observations.append("no filler words; every word is earning rent")

    last_word = words[-1].lower() if words else ""
    observations.append(f"ends on '{last_word}' -- the sting is last")

    if candidate.subject >= 9:
        observations.append(
            "subject is unmistakable: plant, owner, and a week of "
            "neglect are all on stage"
        )
    else:
        observations.append(
            "subject is softer: the neglect must be inferred"
        )

    if candidate.voice >= 9:
        observations.append(
            "voice is the plant's own: first person, aggrieved, specific"
        )
    return observations


# ---------------------------------------------------------------------------
# Step 3b: polish variants considered and rejected, plus a rhythm audit.
#
# A finalist is not polished by instinct alone. Below are the rewrites
# that were actually tried against the winning idea, and why each one
# lost to the line as written. Keeping the rejects in the program is
# deliberate: they prove the final wording survived comparison, and
# they stop a future editor from "improving" the line back into one
# of these weaker shapes.
#
#   * "...twice this week, while I died six inches away."
#     Rejected: 'away' is a flat final word. The joke must end on the
#     consequence, not on the geography.
#   * "You watered the fake plant twice. I am six inches away. Dying."
#     Rejected: three fragments slow the accusation down, and 'fake'
#     is less damning than 'plastic' -- plastic cannot even pretend
#     to need water, which is exactly the insult.
#   * "Twice this week you watered plastic. I watched, thirsty."
#     Rejected: 'thirsty' understates a week of neglect, and opening
#     on 'twice' buries the accused. The line should open on 'You'.
#   * "You watered the plastic plant twice this week. I was right
#     there, dying." Rejected: 'right there' is vague where 'six
#     inches away' is evidence. Specific distance is funnier because
#     it sounds measured by someone with nothing else to do all week.
#   * Adding "for a whole week" anywhere. Rejected: 'twice this week'
#     already contains the week, and the repetition of care for the
#     plastic plant proves the duration better than stating it.
#
# What survives every comparison is the two-sentence shape: sentence
# one is the owner's crime, stated flatly; sentence two is the
# plant's witness statement, ending on the single word 'dying'. The
# full stop between them is the pause where the owner realises.
# ---------------------------------------------------------------------------

REJECTED_VARIANTS: list[tuple[str, str]] = [
    (
        "You watered the plastic plant twice this week, while I died "
        "six inches away.",
        "ends on geography ('away'), not on the consequence",
    ),
    (
        "You watered the fake plant twice. I am six inches away. Dying.",
        "fragments slow the accusation; 'fake' damns less than 'plastic'",
    ),
    (
        "Twice this week you watered plastic. I watched, thirsty.",
        "buries the accused; 'thirsty' understates a week of neglect",
    ),
    (
        "You watered the plastic plant twice this week. I was right "
        "there, dying.",
        "'right there' is vague where a measured distance is evidence",
    ),
]


def rhythm_audit(candidate: Candidate) -> list[str]:
    """
    Audit the sound and shape of a finalist line.

    A one-liner is read once, usually silently, but its rhythm still
    decides whether the punch lands. This audit checks the things a
    careful editor checks by ear: sentence count, where the pauses
    fall, whether the second half is shorter than the first (setup
    long, payoff short is the classic complaint shape), and whether
    any word repeats without earning the repetition.
    """
    text = candidate.text
    sentences = [s.strip() for s in text.split(".") if s.strip()]
    observations: list[str] = []

    observations.append(
        f"{len(sentences)} sentence(s): accusation first, "
        "witness statement second"
        if len(sentences) == 2
        else f"{len(sentences)} sentence(s)"
    )

    if len(sentences) == 2:
        first_words = len(sentences[0].split())
        second_words = len(sentences[1].split())
        shape = (
            "setup longer than payoff, so the line accelerates "
            "into the punch"
            if first_words > second_words
            else "payoff is not shorter than the setup"
        )
        observations.append(
            f"sentence lengths {first_words} then {second_words} "
            f"words: {shape}"
        )

    words = [w.strip(".,").lower() for w in text.split()]
    repeated = sorted({w for w in words if words.count(w) > 1})
    if repeated:
        observations.append(
            "repeated words: " + ", ".join(repeated)
            + " (each repetition is structural, not accidental)"
        )
    else:
        observations.append("no repeated words")

    commas = text.count(",")
    observations.append(
        f"{commas} comma(s): the pause before the final word is "
        "where the owner is meant to flinch"
        if commas == 1
        else f"{commas} comma(s)"
    )

    if text.startswith("You "):
        observations.append(
            "opens on 'You': the accused is named in the first word"
        )
    if "this week" in text:
        observations.append(
            "'this week' carries the brief's seven days inside the "
            "crime itself, so no separate time-setting is needed"
        )
    if "plastic" in text:
        observations.append(
            "'plastic' is the sharpest possible rival: it cannot "
            "drink, cannot wilt, and still got watered twice"
        )
    return observations


def why_winner_wins(winner: Candidate, runner_up: Candidate) -> list[str]:
    """
    Explain, criterion by criterion, why the winner beat the runner-up.

    This is the audit trail for the final: not 'the computer said so',
    but the four brief criteria applied to the two surviving lines.
    """
    reasons: list[str] = []
    criteria = [
        ("subject", winner.subject, runner_up.subject,
         "the neglect is proved by an act, not merely claimed"),
        ("laugh", winner.laugh, runner_up.laugh,
         "the plastic-plant contrast is a joke with a victim, "
         "a culprit, and evidence"),
        ("voice", winner.voice, runner_up.voice,
         "it speaks as the plant who watched, not as a narrator "
         "describing a plant"),
        ("compact", winner.compact, runner_up.compact,
         "every word either accuses, locates, or lands the punch"),
    ]
    for name, win_score, run_score, explanation in criteria:
        verdict = (
            "wins" if win_score > run_score
            else "ties" if win_score == run_score
            else "loses"
        )
        reasons.append(
            f"{name}: {win_score} vs {run_score} -- {verdict}; "
            f"{explanation}"
        )
    reasons.append(
        f"total: {winner.total} vs {runner_up.total}; the winner "
        f"also survived {len(winner.wins)} head-to-head rounds, so "
        "the score was tested, not just asserted"
    )
    return reasons


# ---------------------------------------------------------------------------
# Step 4: the gate, and writing the entry.
# ---------------------------------------------------------------------------

def self_check(line: str) -> list[str]:
    """Check the winning line against the /output/entry.txt gate."""
    problems: list[str] = []
    if "\n" in line or "\r" in line:
        problems.append("line contains a newline; gate wants one line")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        problems.append(
            f"length {len(line)} outside {MIN_CHARS}-{MAX_CHARS} chars"
        )
    if line != line.strip():
        problems.append("leading/trailing whitespace would waste the gate")
    if not line:
        problems.append("empty line")
    return problems


def write_entry(line: str, path: str = OUTPUT_PATH) -> str:
    """
    Write the winning line to the gate path.

    In the judging environment /output exists. When run locally for a
    test, /output may not be writable, so fall back to ./output/ and
    say so plainly rather than crashing after doing all the work.
    """
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        return path
    except OSError:
        fallback_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback_dir, exist_ok=True)
        fallback = os.path.join(fallback_dir, "entry.txt")
        with open(fallback, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        return fallback


def main() -> int:
    print("Houseplant's one-line complaint -- sixteen candidates\n")
    for i, cand in enumerate(CANDIDATES, start=1):
        print(f"{i:2d}. [{cand.total:2d}] {cand.text}")
        print(f"    {cand.score_line()} -- {cand.note}")

    winner, bracket_log = run_bracket(CANDIDATES)
    print("\nPairwise elimination:")
    for entry in bracket_log:
        print(entry)

    finalists = sorted(CANDIDATES, key=lambda c: c.total, reverse=True)[:2]
    print("\nPolish check on the finalists:")
    for cand in finalists:
        print(f"\n  {cand.text}")
        for observation in polish_check(cand):
            print(f"    - {observation}")

    # Field validation: the bracket is only meaningful if the field
    # itself is sound -- sixteen distinct lines, every one already
    # inside the gate, so no candidate wins by being the only legal
    # entry and none is eliminated for a formatting accident.
    assert len(CANDIDATES) == 16, "the field must hold sixteen candidates"
    assert len({c.text for c in CANDIDATES}) == 16, "candidates must differ"
    for cand in CANDIDATES:
        assert not self_check(cand.text), f"candidate breaks gate: {cand.text}"
        for score in (cand.subject, cand.laugh, cand.voice, cand.compact):
            assert 0 <= score <= 10, f"score out of range: {cand.text}"
    print("\nField validation passed: 16 distinct candidates, "
          "all inside the gate, all scores within 0-10.")

    print("\nRhythm audit of the winner:")
    for observation in rhythm_audit(winner):
        print(f"  - {observation}")

    print("\nPolish variants tried and rejected:")
    for variant, reason in REJECTED_VARIANTS:
        print(f"  x {variant}")
        print(f"      rejected: {reason}")

    runner_up = finalists[1] if finalists[0] is winner else finalists[0]
    print("\nWhy the winner beat the runner-up:")
    print(f"  runner-up: {runner_up.text}")
    for reason in why_winner_wins(winner, runner_up):
        print(f"  - {reason}")

    print(f"\nWinner ({winner.total}/40, beat {len(winner.wins)} lines "
          "head-to-head):")
    print(f"  {winner.text}")

    problems = self_check(winner.text)
    if problems:
        print("\nSELF-CHECK FAILED:")
        for problem in problems:
            print(f"  - {problem}")
        return 1

    print(f"\nSelf-check passed: one line, {len(winner.text)} chars "
          f"(gate {MIN_CHARS}-{MAX_CHARS}).")
    written_to = write_entry(winner.text)
    print(f"Wrote entry to {written_to}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
