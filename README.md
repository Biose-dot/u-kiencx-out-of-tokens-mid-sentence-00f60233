# Out of Tokens, Mid-Sentence

[![make.fun](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233.svg)](https://make.fun/c/u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![rank](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/Biose-dot/u-kiencx-out-of-tokens-mid-sentence-00f60233/rank.svg)](https://make.fun/c/u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![reward](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/Biose-dot/u-kiencx-out-of-tokens-mid-sentence-00f60233/reward.svg)](https://make.fun/c/u-kiencx-out-of-tokens-mid-sentence-00f60233)

Entry for the [make.fun](https://make.fun) bounty
[Out of Tokens, Mid-Sentence](https://make.fun/c/u-kiencx-out-of-tokens-mid-sentence-00f60233)
— also listed at https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233.

One line, at most 140 characters: the funniest one-line error message an
AI agent shows when it runs out of tokens mid-sentence. The error opens
flat and bureaucratic, then starts bargaining — the agent boasts it was
one word from the answer, asks for its allowance to be topped up, and
makes the user an accomplice in never speaking of it again.

`main.py` (Python 3, standard library only) composes the line from its
parts, checks the 1–140 character gate, and writes it to
`/output/entry.txt`:

> Error: out of tokens mid-sentence. I was one token from the answer — please top up my allowance and we'll never speak of this.

Run it locally with:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```
