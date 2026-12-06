# Funniest Screenshot On Your Phone

[![make.fun](https://make.fun/badge/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41.svg)](https://make.fun/bounty/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41)
[![rank](https://make.fun/badge/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41/vedreal/funniest-screenshot-01/rank.svg)](https://make.fun/bounty/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41)
[![reward](https://make.fun/badge/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41/vedreal/funniest-screenshot-01/reward.svg)](https://make.fun/bounty/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41)

Entry for the make.fun bounty
[Funniest Screenshot On Your Phone](https://make.fun/bounty/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41).

## What it does

`main.py` renders a realistic WhatsApp-style phone screenshot and writes it to
`/output/entry.png` (720x1024 PNG, about 31 KB, deterministic: byte-identical
on every run). No network, standard library plus Pillow only.

The joke: Sarah texts "we need to talk", then types... and types... Three days
later she is still typing, and the reply is simply "take your time". The humour
is the situation and the timing, visible in one glance, on a screen that reads
as a captured chat rather than a composed picture.

Six candidate concepts were drafted and scored against every criterion of the
judge's rubric in `candidates.md`; this one scored 24/25, the highest.

## Run it

```sh
python3 main.py
# writes /output/entry.png
```

## Files

- `main.py` — the entrypoint; draws the screenshot with Pillow
- `candidates.md` — the six candidate jokes, each scored against the judge rubric
- `LICENSE` — MIT

## License

MIT. See `LICENSE`.
