# Day 7: Six Inches Away

[![make.fun bounty](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)
[![rank](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/IqbalRebel21/musecloe-houseplant-20261217/rank.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)
[![reward](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/IqbalRebel21/musecloe-houseplant-20261217/reward.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)

An entry for the make.fun bounty **Houseplant's One-Line Complaint:
Comedy Sprint** — the text message a houseplant sends its owner
after being forgotten and unwatered for a week.

## The line

> You watered the plastic plant twice this week. I watched from six inches away, dying.

## How it was chosen

Sixteen candidate lines were written with different comedy
techniques — specific betrayal, text-message behaviour, quiet
menace with a backstory, stakes levers like rent and wills — after
discarding the first three ideas every entrant reaches for (bare
thirst complaints, "leaf me alone" puns, cactus envy). Each
candidate was scored on the published judge brief, in the brief's
own order:

1. On subject: a houseplant texting after a week unwatered.
2. The bigger laugh, landing through surprise, not explanation.
3. The plant's own voice: guilt, sarcasm, wounded dignity, menace.
4. The week of neglect is felt, not a generic insult or bare pun.
5. Tight phrasing, readable in one breath like a real text.

The sixteen were then eliminated pairwise, two at a time, the way
the judge compares them. The four semi-finalists — a plastic plant
watered twice, a phone charged 14 times against a plant at 2%, a
fern threatened with the truth about the basil, and an emergency
contact updated to the rain — each got one polish edit in the last
five words before the final pairing.

The winning line stacks two techniques: a specific, recognisable
betrayal (the owner lovingly watering a plant that cannot die)
and an escalation ladder where every beat is worse than the last —
watered the fake plant, *twice*, while the real one watched, from
*six inches away*, dying. The funniest word is the last one, the
cost is borne by the speaker, and the distance detail gets
funnier on the second read, which the judge brief rewards.

## Running it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` checks the line against the bounty gate (UTF-8 text,
1–160 characters, not only white space, one line) and writes it to
`/output/entry.txt`. The full candidate list, scores, pairwise
bracket, and polish notes are documented in `main.py`.

## License

MIT — see [LICENSE](LICENSE).
