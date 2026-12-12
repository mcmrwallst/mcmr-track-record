# MCMR · Model Portfolio

**Discretionary macro, published before the outcome.** Data to 30 Nov 2026 close · inception 22 Jul 2026

<sub>Model portfolio: every decision is published and timestamped in real time; results are simple (not compounded), net of trading costs, and not an account statement.</sub>

| Since inception | This month | Max drawdown | Win rate | Open positions |
|:---:|:---:|:---:|:---:|:---:|
| **+26.82%** | **+10.65%** | **−3.81%** | **50%** | **1** |
| <sub>simple · compounded +28.73%</sub> | <sub>Nov 2026</sub> | <sub>month-end · from closed equity −4.4% · daily −19.6% incl. open profit given back</sub> | <sub>2 of 4 · wins avg 4.1× losses</sub> | <sub>listed below</sub> |

![Growth](performance/charts/index.svg)

![Daily equity by thesis](performance/charts/equity.svg)

<sub>Daily close. Each thesis has its own row, from first entry (▲) to last exit (▼), with its net result; the strip at the bottom is the equity that would be lost if every open stop were hit that day.</sub>

### Monthly returns (%)

| Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Year |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2026 |  |  |  |  |  |  | +3.03* | −3.81 | +13.71 | +3.23 | +10.65 |  | **+26.82** |

<sub>\* partial month</sub>

### Open position

| Trade | Thesis | Direction | Entry | Stop | Last close | Open result |
|---|---|---|---:|---:|---:|---:|
| [T005](performance/theses/TH03.md) | SPX Q4-2018 analog / AI capex | Short SPX | 7,773.07 | 7,861.50 | 7,344.73 | **+19.36%** (+4.84R) |

<sub>Unrealised. Included in this month's figure, never in trade statistics.</sub>

### Reports

| Period | Return | Worst month-end drawdown | Report |
|---|---:|---:|---|
| 2026-Q4 | +13.88% | 0.00% | In progress |
| [2026-Q3](performance/quarters/2026-Q3.md) | +12.94% | −3.81% | Frozen (backfilled) |
| 2026 | +26.82% | −3.81% | In progress |

---

<details>
<summary><b>Risk and statistics</b></summary>

![Drawdown](performance/charts/drawdown.svg)

![Drawdown from closed equity](performance/charts/closed_dd.svg)

<sub>Red: how far below the best banked equity the record would stand if everything open were closed at that day's close. Dashed: how far it could have fallen had every open stop been hit. Red on or above the dashed line means no position lost more than it was sized to lose.</sub>

| Returns | | Trades | |
|---|---:|---|---:|
| Completed months | 5 | Closed trades | 4 |
| Best / worst month | +13.71% / −3.81% | Win rate | 50% |
| Positive months | 4 of 5 | Avg win / avg loss | +4.21R / −1.02R |
| Max drawdown, month-end | −3.81% (Jul 2026 → Aug 2026) | Payoff ratio | 4.11 |
| Max drawdown, daily (incl. open profit given back) | −19.65% (20 Nov → 30 Nov) | Expectancy | +1.59R |
| Max drawdown from closed equity | −4.41% (22 Jul → 25 Aug) | | |
| Current drawdown | −19.65% | Profit factor | 4.11 |
| Longest under water | 1 month | Best-trade share of total R | 74% (T002) |
| Return ÷ max drawdown | 7.0 | Avg hold, winners / losers | 21.5 days / 7.5 days |
| Avg / max risk per trade | 2.62% / 4.00% | Longest losing streak | 2 |
| Max notional exposure | 771% of equity | Thesis hit rate | 100% (2 of 2 judged; 1 untested/open) |

<sub>Returns and drawdowns are % of starting equity (simple). Annualised return, volatility, Sharpe, Sortino and S&P 500 correlation appear once 24 monthly returns exist (5 so far).</sub>

</details>

<details>
<summary><b>Trades and theses</b></summary>

| Thesis | Trades | Closed R | Closed % | Verdict |
|---|---|---:|---:|---|
| [TH01 · Term-premium ceiling test](performance/theses/TH01.md) | 2 | +3.66R | +5.34% | Confirmed |
| [TH02 · SPX vol asymmetry](performance/theses/TH02.md) | 2 | +2.71R | +2.12% | Confirmed |
| [TH03 · SPX Q4-2018 analog / AI capex](performance/theses/TH03.md) | 0 + 1 open | — | — | Open |

**Was the idea right, and did the trade pay?**

|  | Trade won | Trade lost |
|---|---|---|
| Thesis confirmed | 2 (T002, T004) | 2 (T001, T003) |
| Thesis killed | 0 | 0 |
| Thesis withdrawn | 0 | 0 |
| Untested / open | 0 | 0 |

![Result per trade](performance/charts/trades_r.svg)

![Risk per trade](performance/charts/risk.svg)

![Monthly returns](performance/charts/monthly.svg)

</details>

<details>
<summary><b>Method and data</b></summary>

- **Model portfolio.** The reference book for my trading. Live execution follows the same theses, though sizing and timing can differ.
- **Simple returns.** % of starting equity, added across months. The compounded equivalent (+28.73%) is shown for comparison only.
- **Valuation.** Open positions at the official close: month-end marks for monthly figures, the latest daily close for this month.
- **Net of trading costs.** A fixed cost per side by instrument (methodology §12), charged on every entry and exit, plus FX carry. Months frozen before v1.4 keep their gross figures in `performance/months/`; this page shows every month net.
- **Backfilled months.** Jul 2026, Aug 2026, Sep 2026, Oct 2026 were calculated on 2026-11-20 from public closing prices, after the fact; later months freeze at month-end.
- **Rules:** [methodology v1.4](methodology/v1.md). **Data:** [registry](performance/registry.csv) · [marks](performance/marks.csv) · [daily prices](performance/prices/) · [validation report](performance/VALIDATION.md). Built from data commit `cd7a99c`.

</details>
