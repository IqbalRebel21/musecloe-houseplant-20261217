#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint.

Gate (from RULES.txt): /output/entry.txt must be UTF-8 text of
1 to 160 characters, not only white space.

Judge brief, criteria in order (most important first):
  1. On subject: a funny one-line text from a houseplant to the owner
     who forgot to water it for a week; off-subject loses outright.
  2. The bigger laugh: loudest genuine laugh, punchline landing
     through surprise rather than explanation.
  3. The plant's own voice: guilt, sarcasm, wounded dignity or
     quiet menace, as a houseplant might actually talk.
  4. The week of neglect is felt: the joke grows out of being
     forgotten and unwatered, not a generic insult or bare pun.
  5. Tight phrasing: no wasted words, readable in one breath,
     the way a real text message arrives.
Extra goodwill if it still lands on the second read aloud.

Method (makefun-learn/tulisan-lucu.md):
  - Kill the first three ideas: bare thirst complaints, "leaf me
    alone" / "rooting for you" puns, and cactus-envy one-liners are
    what thousands of entries will say, so none of them survived.
  - Generate many candidates with different techniques (specific
    betrayal, text-message behaviour, menace with a backstory,
    authority/stakes levers), then rank pairwise.
  - Stack two techniques: personification alone is not the joke;
    the plant must act or suffer a concrete consequence.
  - Specific, recognisable detail beats abstraction; the funniest
    word goes last; target one breath, well under the 160 cap.
  - Escalation ladder: setup -> betrayal -> consequence, each beat
    worse than the one before, cost borne by the speaker.
"""

import os

# ------------------------------------------------------------------
# 16 candidates, each scored 0-5 on the judge criteria IN ORDER:
#   (subject, laugh, voice, neglect, tight)
# Criterion 1 is a gate in practice: every candidate below is a
# houseplant texting after a week unwatered, so all score 5 there
# and the contest is decided by criterion 2 onward, exactly as the
# brief instructs ("find the first one where they differ").
# ------------------------------------------------------------------
CANDIDATES = [
    # (line, subject, laugh, voice, neglect, tight, technique)
    ("Day 7: I've started drinking my own condensation. "
     "We need to talk about boundaries.",
     5, 3, 4, 5, 3, "personification + therapy-speak; second beat explains"),
    ("You watered the plastic plant twice this week. "
     "I watched from six inches away, dying.",
     5, 5, 5, 5, 5, "specific betrayal + visual distance + dying last"),
    ("I told the succulent you were dead. "
     "It was easier than explaining day six.",
     5, 4, 5, 5, 4, "quiet menace + backstory; succulent survives anything"),
    ("Good news: I survived the week. Bad news: the spider in my "
     "pot pays rent now. You don't.",
     5, 4, 4, 4, 3, "reversal + money lever; three beats, slightly long"),
    ("After seven days, I've updated my emergency contact to the rain.",
     5, 4, 4, 5, 5, "text/phone behaviour + anti-climax; very tight"),
    ("Day 7 without water: I've begun photosynthesizing out of spite.",
     5, 3, 4, 5, 5, "spite voice; photosynthesis is a familiar plant joke"),
    ("Your other plants held a vigil. The cactus brought snacks "
     "and didn't share.",
     5, 4, 3, 4, 4, "rule-of-three-ish ensemble; speaker's cost is indirect"),
    ("I left a note in my will: the good sunlight goes to anyone but you.",
     5, 3, 5, 4, 4, "wounded dignity + stakes; week only implied"),
    ("Seven days dry and I've started rooting for the house to flood.",
     5, 3, 4, 5, 5, "pun + escalation; 'rooting' pun is a first-idea trope"),
    ("You charged your phone 14 times this week. I'm at 2%.",
     5, 4, 4, 5, 5, "specific count + battery metaphor; meta text-message joke"),
    ("Day seven: the cactus sent condolences. The cactus.",
     5, 4, 4, 5, 5, "callback tag; cactus needs no water, so this is dire"),
    ("I've been practicing my last words: 'He seemed so attentive "
     "at the garden center.'",
     5, 4, 5, 4, 3, "backstory + wince; setup is long, week implied"),
    ("Day 7. Water me, or I tell the new fern what happened to the basil.",
     5, 4, 5, 4, 5, "quiet menace + prior death; neglect is dated, not felt"),
    ("Day 7: you've walked past me 40 times holding coffee.",
     5, 4, 4, 5, 5, "specific betrayal; liquid in hand, punch word last"),
    ("I survived on window condensation and spite, "
     "and I'm running low on both.",
     5, 3, 4, 5, 4, "parallel structure; familiar 'spite' fuel joke"),
    ("You gave the Roomba a schedule, a name, and weekends off. "
     "I got sunlight and optimism.",
     5, 4, 4, 3, 3, "rule of three + specific detail; week barely present"),
]

# ------------------------------------------------------------------
# Pairwise elimination (judge compares two at a time, criteria in
# order; a later criterion only overrides if it differs by much more)
# ------------------------------------------------------------------
# Round of 16 -> 8:
#   condensation vs plastic plant : plastic wins on laugh (2) -
#     watering a fake plant while the real one dies is a bigger,
#     more visual surprise than therapy-speak.
#   succulent vs spider rent      : succulent wins on voice (3)
#     and tightness (5); spider needs three beats to land.
#   emergency contact vs spite    : emergency contact wins on
#     laugh (2); spite/photosynthesis is the familiar version.
#   vigil vs will                 : vigil wins on laugh (2),
#     the cactus not sharing is a concrete second beat.
#   rooting/flood vs phone 2%     : phone wins on laugh (2) and
#     recognition; the rooting pun is a first-idea trope.
#   cactus condolences vs last words: condolences wins on tight (5)
#     after laugh ties; last words spends its setup too slowly.
#   fern/basil vs coffee          : fern wins on voice (3) after
#     laugh ties - menace with a body count beats sarcasm alone,
#     though coffee feels the neglect (4) more.
#   condensation/spite vs Roomba  : Roomba wins on laugh (2) and
#     specificity despite weaker neglect (4).
# Quarter-finals -> 4:
#   plastic plant vs succulent    : plastic wins on laugh (2);
#     both have voice and neglect, but the six-inches visual is
#     the one a stranger pictures and laughs at aloud.
#   emergency contact vs vigil    : emergency contact wins on
#     tight (5) and neglect (4) after laugh ties.
#   phone 2% vs cactus condolences: phone wins on laugh (2) -
#     the 14-vs-2% count is instantly recognisable.
#   fern/basil vs Roomba          : fern wins on subject-adjacent
#     neglect (4) and voice (3); Roomba drifts toward appliance
#     comedy and the unwatered week fades.
# Semi-finals -> 2:
#   plastic plant vs emergency contact: plastic wins on laugh (2)
#     and voice (3); emergency contact is elegant but polite -
#     a smile, not the loudest laugh.
#   phone 2% vs fern/basil        : phone wins on neglect (4) and
#     laugh (2); the basil threat is funny but the week itself is
#     only a date stamp, while 14 charges vs 2% IS the week.
# Final:
#   plastic plant vs phone 2%     : phone is tighter and more
#     recognisable, but criterion 2 outranks criterion 5. The
#     plastic-plant line stacks specific betrayal + visual
#     distance + a dying speaker, escalates beat by beat
#     (watered the fake -> twice -> I watched -> six inches ->
#     dying), and still lands on the second read, when "six
#     inches" gets funnier. Plastic plant wins.

# ------------------------------------------------------------------
# Polish pass on the 4 semi-finalists (one edit each, per the
# learning notes: add a stakes lever or a second technique in the
# last five words, never rewrite the whole line):
#   1. plastic: "...from the windowsill, thirsty" -> "from six
#      inches away, dying" - concrete distance + funniest word last.
#   2. phone:   "fourteen times" -> "14 times", "two percent" ->
#      "2%" - text-message register, tighter, count contrast pops.
#   3. fern:    dropped "please" and "everything" - a threat that
#      begs is not menace; basil stays as the unexplained corpse.
#   4. emergency contact: "my emergency contact is now the rain"
#      -> "I've updated my emergency contact to the rain" - the
#      plant acted, so the cost and the agency are the speaker's.
# After polishing, the final was re-run pairwise and the plastic
# plant line still won on criterion 2 (bigger laugh).
# ------------------------------------------------------------------

FINAL_LINE = (
    "You watered the plastic plant twice this week. "
    "I watched from six inches away, dying."
)


def main() -> None:
    # Self-check against the gate before writing anything.
    assert 1 <= len(FINAL_LINE) <= 160, len(FINAL_LINE)
    assert FINAL_LINE.strip(), "entry must not be only white space"
    FINAL_LINE.encode("utf-8")  # must be valid UTF-8 text
    assert "\n" not in FINAL_LINE, "one line only"

    # Sanity: the winner really is the top-scored candidate when
    # criteria are weighed in the judge's order.
    ranked = sorted(
        CANDIDATES,
        key=lambda c: (c[1], c[2], c[3], c[4], c[5]),
        reverse=True,
    )
    assert ranked[0][0] == FINAL_LINE, ranked[0][0]

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(FINAL_LINE)


if __name__ == "__main__":
    main()
