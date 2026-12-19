# The Funniest Excuse for Missing a Meeting

[![make.fun](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/indra260/meeting-excuse-1218/rank.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/indra260/meeting-excuse-1218/reward.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)

Entry for the make.fun bounty **The Funniest Excuse for Missing a
Meeting**: one English sentence of at most 20 words that an employee
could actually say to their boss after forgetting an important
meeting, judged blind in pairwise rounds on humor, originality and
natural delivery.

## What it does

`main.py` writes one line to `/output/entry.txt`:

> My phone reminded me at 9:57 and 9:59, so naturally I assumed one
> of us was going.

The excuse treats the phone's two reminders as a delegation: a phone
that cared enough to remind me at 9:57 and again, more insistently,
at 9:59 was surely attending on my behalf. The deadpan "naturally"
is the pivot and the twist lands in the final clause. No traffic,
no dog, no alarm that failed to ring — the reminder worked
perfectly, which is exactly the problem.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: every run writes the identical 82-character,
17-word line. The program self-checks the gate (1–150 characters,
at most 20 words, single sentence) before writing and fails loudly
instead of shipping an invalid entry.

## License

MIT — see `LICENSE`.
