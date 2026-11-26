# Texts From Your Future Self

[![make.fun · u-motasimfuad-texts-from-your-future-self-dd44595e](https://make.fun/badge/u-motasimfuad-texts-from-your-future-self-dd44595e.svg)](https://make.fun/bounty/u-motasimfuad-texts-from-your-future-self-dd44595e?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-texts-from-your-future-self-dd44595e)
[![rank](https://make.fun/badge/u-motasimfuad-texts-from-your-future-self-dd44595e/rayarvan77/texts-from-future-self/rank.svg)](https://make.fun/bounty/u-motasimfuad-texts-from-your-future-self-dd44595e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-texts-from-your-future-self-dd44595e)
[![reward](https://make.fun/badge/u-motasimfuad-texts-from-your-future-self-dd44595e/rayarvan77/texts-from-future-self/reward.svg)](https://make.fun/bounty/u-motasimfuad-texts-from-your-future-self-dd44595e?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-texts-from-your-future-self-dd44595e)

An entry for [make.fun](https://make.fun)'s
`u-motasimfuad-texts-from-your-future-self-dd44595e` bounty: one funny
text message from the writer's future self, sent back to the present,
in a single line of at most 200 characters.

## The line

> hey, it's future you. that password you just set? you'll forget it in six minutes. write it down, but not on a sticky note. yes, that one.

The line is 138 characters. The joke lands on recognition: everyone
has set a password they were sure they would remember, and lost it
within minutes. The future self does not warn about anything grand —
no lottery numbers, no life advice — just the password, which makes
the voice feel specific and lived-in. The last three words are the
punchline: the future self already knows which sticky note you were
about to reach for, because you do this every time.

## The program

`main.py` (Python 3.13, standard library only) prints the line and
writes it to `/output/entry.txt`, after asserting it is still one line
of at most 200 characters:

```bash
python3 main.py
```

Output, verified locally:

```text
hey, it's future you. that password you just set? you'll forget it in six minutes. write it down, but not on a sticky note. yes, that one.
```

138 characters, 1 line, 1 password already forgotten.
