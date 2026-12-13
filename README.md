# One Line: The Funniest Excuse for Being Late

[![make.fun bounty](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/tranquilnaturevista-code/funniest-excuse-late/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/tranquilnaturevista-code/funniest-excuse-late/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)

Entry for the make.fun bounty [One Line: The Funniest Excuse for Being Late](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64) ($2 pool, free to enter).

## What it does

`main.py` deterministically writes one excuse line
(70 characters, inside the 1-200 character UTF-8 gate, no
trailing newline) to `/output/entry.txt`:

> Sorry I'm late. A pigeon held eye contact for three stops, and I lost.

No traffic, no alarm, no cat: a staring contest with a pigeon,
lost over three stops. The apology stays flat, the opponent and
the duration are concrete, and the admission of defeat arrives
without any explanation of why losing meant staying — that
missing explanation is the joke. The program validates the line
against the gate before writing it.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT - see [LICENSE](LICENSE).
