# Long 30-Year Treasury — Exit (Stopped Out)

**Closed 2026-12-31 · ZB (March 2027, ZBH7) · Long · Expression 2 of the Q4-2018 analog · Status: Stopped out**

| | |
|---|---|
| Entry | 106'00 (2026-12-22) |
| Stop | 104'07 (never moved) |
| Exit | 104'07 (2026-12-31, hard stop) |
| Risk | 4.00% of equity · ~238% notional |
| Result (price) | −1.00R / −4.00% of equity |
| Trading costs | −0.02R / −0.07% of equity |
| **Result (net)** | **−1.02R / −4.07% of equity** |

Costs: 1.5bp of notional per side, entry and exit (methodology §12).

Entry file: [2026-12-22_ZB-LONG_OPEN.md](2026-12-22_ZB-LONG_OPEN.md)

---

## What happened

The position never closed above its entry price. ZB drifted from 106'00 to 105'09 by 30 December, then fell 1'22 to 103'19 on 31 December, through the stop.

Yields jumped across the whole curve that day, in thin year-end trading. A report that the US was weighing new strikes on Iran sent US crude up almost 6%. The 2-year and 10-year yields each rose about 15bp, and the 30-year rose 11bp to 5.58%.

Two details matter:

- **Real yields did most of the damage.** The 10-year breakeven rose only 4bp on the day, from 2.16% to 2.20%. The other ~11bp of the 10-year move was real yield.
- **It was not a long-end supply move.** The 2-year and 10-year rose more than the 30-year. Choosing ZB over ZN exposed me to fiscal supply, but that is not what stopped the trade.

---

## Conditions: entry vs. exit

| # | Condition | At entry | At exit |
|---|---|---|---|
| 1 | 10-year breakeven closes below 2.02% | Not met (2.15%) | **Not met, further away.** 2.20% |
| 2 | Growth data keeps softening | Met so far | **Mixed.** December Chicago PMI fell to 53.9 from 57.4, but jobless claims were only 188k and November real spending rose 0.3% |
| 3 | Bond–equity correlation stays negative | Holding | **Holding.** 20-day −0.32, 60-day −0.29: both still below zero (S&P 500 vs ZB daily closes) |
| 4 | Fed shifts from inflation risk to growth risk | Not met | **Not met.** The December minutes showed almost all officials expecting more hikes in 2027. Core PCE rose to 3.4% |

---

## Thesis vs. trade

**The trade was wrong.** I entered before the breakeven break and before the Fed turned, and said so at entry. Neither came. The cost of being early was 1R.

**The thesis is not confirmed, and it is weaker than at entry.** It needs weak growth to pull yields down. Instead, on 31 December an oil shock pushed yields up while stocks fell. The correlation regime has not flipped back, but higher oil gives the Fed less room to ease.

The Q4-2018 analog stays open through the SPX short (expression 1). Its stop is at entry, so the thesis now carries 0R of risk to starting capital. This loss counts against the thesis total.

---

## Lessons

1. **Oil was missing from my risk list.** The entry file named PCE, payrolls and the FOMC. It did not name an oil or Iran shock, which was central to my own short-bond thesis in the summer. Any future long-bond entry must state what happens to it if oil spikes.
2. **The two missing conditions were the ones that move yields.** Growth and correlation were in place at entry. Breakevens and the Fed were not. I chose to enter ahead of them, and that cost 1R.

---

## What carries forward

No re-entry is open. Any new long-bond position would be a new trade with its own file, and this −1R would not be netted out of it.

---

*Published under @mcmrwallst. Results are reported in R and as a percentage of total account equity. Notional exposure is stated as a percentage of equity. Contract counts and account values are not disclosed. **Drafted from the author's own notes and analysis; AI assistance used for wording, structure and verification of figures.***
