# The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock

[![make.fun](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/IqbalRebel21/musecloe-washing-20261223/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/IqbalRebel21/musecloe-washing-20261223/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)

A single line of English, 160 characters or fewer, in the washing machine's
own first-person voice: its excuse for eating one sock. Petty, specific
grudges beat generic lost-sock jokes.

## How it works

`main.py` holds a pool of candidate excuses, one per comic engine (late-fee
reversal, evidence disposal, silenced witness, overload survival, back pay,
filter revenge, and the stock first ideas kept in so they can lose). Each
candidate is scored against the judge's published criteria, in the judge's
order: on subject, concrete detail first, a convincing washing-machine voice
with a specific grudge, a punchline in the back half with the funniest word
last, and no stock filler. The pool is then ranked pairwise, mirroring the
judge, and the winner is validated against the gate (UTF-8, 1–160 characters,
one line, no wrapping quotation marks) before being written out.

## Run

```sh
python3 main.py          # writes the winning line
python3 main.py --rank   # also prints the full pairwise ranking
```

The line is written to `$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to
`/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
