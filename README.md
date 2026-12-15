# One Line, Real Pain: Deploying on a Friday

[![make.fun · u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/lolsjjj/makefun-deploy-friday-20261215/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/lolsjjj/makefun-deploy-friday-20261215/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)

> Deployed Friday at 5:00. By 5:01 I was the on-call, the incident, and the postmortem.

## Why it fits

- **On subject:** it is one line about deploying code on a Friday — the deploy itself opens the line.
- **Humor:** the joke is the one-minute escalation: a single person becomes the on-call, the incident, and the postmortem all at once.
- **Originality:** no stock "debug all weekend" or "see you Monday" phrasing; the twist is the triple role collapsing onto one person within sixty seconds.
- **Recognisability:** anyone who has pushed to production before the weekend knows the 5:00 deploy and the 5:01 page.
- **Concision:** 85 characters, well under the 140 cap, with the punchline landing in the second short sentence.

## Running it

```sh
python3 -P -s main.py
```

`main.py` (standard library only) validates `entry.txt` beside it — UTF-8, a single non-blank line of 1–140 characters with no links — then copies its exact bytes to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`) and verifies the copy matches. It works from any working directory with a read-only repository.
