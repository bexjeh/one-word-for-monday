# One Word for Monday

[![make.fun](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d.svg)](https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d/bexjeh/one-word-for-monday/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d/bexjeh/one-word-for-monday/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d)

One word to replace Monday — entered in the [make.fun bounty "One Word for Monday"](https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d).

## Entry

> Morrow

(6 characters. The word stands alone: no setup, no follow-up.)

## Why this word

Eighteen candidate words were written, then ranked with gate-then-rank: a
binary-rubric gate on the judge's five criteria (one word, reads as a name,
easy to say and remember, brisk not gloomy, slides into Monday sentences),
then swapped pairwise comparisons on the six survivors. The field was checked
first — 93 entries at build time — and the crowded lanes were avoided:
Startday (8+), Firstday, Primeday, Daybreak, Dawnday, Kickoff and the moon
words (Moonday, Munday, Lunaday, Luna). "Morrow" won the round-robin 5–0:
it is the old word for tomorrow and the morning, and also a real surname, so
it reads as a name on a calendar — "Happy Morrow!", "See you on Morrow",
"Morrow morning" — where the *-day compounds all sound alike.

## How it works

`main.py` writes the word to `/output/entry.txt` and nothing else. It is
deterministic — the same bytes on every run — and asserts the gate itself
(1–20 UTF-8 characters, a single word with no spaces, not only whitespace)
before writing.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
