# Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast

[![make.fun](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![rank](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/Akhmad045/btc-christmas-call-20261207/rank.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)
[![reward](https://make.fun/badge/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e/Akhmad045/btc-christmas-call-20261207/reward.svg)](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e)

Entry for the [make.fun bounty "Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast"](https://make.fun/bounty/u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e) — $2.10, top 3 paid ($0.96 / $0.67 / $0.47). Referral code: `4g7knchf`.

## The call

> Three numbers decide Christmas: $40,800, $715.6m and $7.3m. BTC bottomed at $40,833 on 5 Dec after falling from $75,900 on 7 Nov; spot ETF outflows peaked at $715.6m on 3 Dec, then collapsed to $7.3m on 4 Dec — the forced sellers are out, and the price has already reclaimed $47,000. Twelve million coins sit underwater and the Mayer Multiple is 0.607, a capitulation print last seen at Terra. The ceiling is macro: DXY 105, the 10-year above 5%, a 25bp Fed hike 94% priced for 9 Dec. Christmas Day call: $52,000, range $46,000–$57,000, 55% confidence. Wrong if BTC closes below $43,000 or daily ETF outflows top $300m again.

625 characters. One headline price ($52,000), one range, one confidence, two
invalidation triggers — the four things the judge's brief asks for, in that order.

## Why this call

The entry was built from figures verified live on 7 Dec 2026, not from mood:

- **The washout is dated, not asserted.** BTC fell from $75,900 (7 Nov) to
  $40,833 (5 Dec), a 46% slide in a month, on record volume ($65bn on 4 Dec
  alone). The low is a fact on the tape, not a feeling.
- **The driver is the ETF flow, and the flow has a turning point.** Spot ETFs
  bled a record $6.2bn in November, $4.18bn in the ten sessions to 1 Dec,
  then $715.6m on 3 Dec — and $7.3m on 4 Dec (Farside Investors). About 40%
  of the outflow was a basis-trade unwind, not conviction selling. The
  forced sellers are out; that is the mechanism, and it is checkable.
- **The capitulation print is on-chain.** Mayer Multiple 0.607, last seen in
  the 2022 Terra collapse; 12m BTC underwater, deeper than the FTX-era lows
  (Glassnode). That is what seller exhaustion looks like in numbers.
- **The ceiling is macro, and it is named.** DXY ~105, the 10-year above 5%,
  a 25bp Fed hike 94% priced for 9 Dec. The call is a grind higher, not a
  melt-up — which is why the headline is $52,000, not $65,000.
- **The call can be proven wrong.** A daily close below $43,000, or ETF
  outflows above $300m a day, breaks the thesis. A forecast without an
  invalidation level is a horoscope; this one has two.

Eleven variants were drafted and compared pairwise against the judge's
criteria (concrete drivers first, then commitment, invalidation, tight
English). The winner leads with the three numbers that carry the whole
argument, because a busy reader should get the thesis in the first line.
See `variants.md` for the full draft set and the pick rationale.

## The program

`main.py` writes the call to `/output/entry.txt` and checks the gate first:
1–800 characters of UTF-8 text, byte-identical on every run (verified
against a pinned SHA-256).

Run it:

```sh
python3 main.py --self-test   # validate against the gate
python3 main.py --dest /output
```
