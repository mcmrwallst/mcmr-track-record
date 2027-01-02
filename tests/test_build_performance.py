"""Tests for scripts/build_performance.py. Run from the repository root:

    py -m pytest tests

Synthetic data only, so the tests keep passing as the real record grows.
"""
import csv
import json
import os
import sys
from datetime import date

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import build_performance as bp  # noqa: E402


# ---- 32nds ------------------------------------------------------------------

@pytest.mark.parametrize("text, value", [
    ("110'06'0", 110 + 6 / 32),
    ("110'06", 110 + 6 / 32),
    ("108'15'5", 108 + 15.5 / 32),      # half tick, as TradingView shows ZN
    ("108'15'2", 108 + 15.25 / 32),     # quarter tick
    ("108'15'7", 108 + 15.75 / 32),
    ("107'07'0", 107.21875),
    ("7593.71", 7593.71),
])
def test_parse_price(text, value):
    assert bp.parse_price(text) == pytest.approx(value)


@pytest.mark.parametrize("bad", ["110'32'0", "110'06'4", "abc", "", "110'x'0"])
def test_parse_price_rejects(bad):
    with pytest.raises(ValueError):
        bp.parse_price(bad)


def test_price_round_trip():
    for text in ("110'06'0", "108'15'5", "109'00'0", "107'07'0"):
        assert bp.fmt_price(bp.parse_price(text), bond=True) == text


# ---- open R sign --------------------------------------------------------------

def make_trade(direction, entry, stop, risk=2.0, opened=date(2026, 7, 22), **kw):
    return bp.Trade("T9", "TH9", "X", "X", direction, entry, stop, risk, None, opened,
                    {"event_id": "E9"}, False, **kw)


def test_open_r_short_and_long():
    short = make_trade(-1, 100.0, 102.0)
    assert short.open_r(98.0) == pytest.approx(1.0)        # price fell: short gains
    assert short.open_r(102.0) == pytest.approx(-1.0)      # stopped: -1R
    long_ = make_trade(1, 100.0, 98.0)
    assert long_.open_r(104.0) == pytest.approx(2.0)
    assert long_.open_pct(98.0) == pytest.approx(-2.0)     # -1R x 2% risk


def test_real_trade_arithmetic():
    zb = make_trade(-1, bp.parse_price("110'06'0"), bp.parse_price("110'26'0"), risk=2.02)
    assert zb.open_r(bp.parse_price("107'07'0")) == pytest.approx(4.75)
    assert zb.open_pct(bp.parse_price("107'07'0")) == pytest.approx(9.595)


# ---- months, compounding, quarter splits -------------------------------------

def two_month_trade():
    """Short opened 22 Jul at 100, stop 101 (1R = 2%), marked 99 at July-end, closed 98 in Aug."""
    t = make_trade(-1, 100.0, 101.0, risk=2.0, opened=date(2026, 7, 22))
    t.exit_date, t.exit_price, t.result_r, t.result_pct = date(2026, 8, 10), 98.0, 2.0, 4.0
    t.exit_row = {"event_id": "E10", "ts_utc": "2026-08-10"}
    return t


def test_month_split_sums_to_full_result():
    t = two_month_trade()
    marks = {(date(2026, 7, 31), "T9"): 99.0}
    months = bp.compute_months({"T9": t}, marks, {}, date(2026, 8, 31))
    jul, aug = months
    assert jul.ret == pytest.approx(2.0)          # +1R open at July-end
    assert aug.ret == pytest.approx(2.0)          # remaining +1R realised in August
    assert jul.ret + aug.ret == pytest.approx(t.result_pct)
    assert aug.index == pytest.approx(104.0)              # added, not compounded (methodology §7)


def test_daily_matches_month_end():
    t = two_month_trade()
    marks = {(date(2026, 7, 31), "T9"): 99.0}
    prices = {"X": {date(2026, 7, 22): (100, 100.5, 99.8, 100.0), date(2026, 7, 31): (99, 99, 99, 99.0),
                    date(2026, 8, 5): (100.5, 100.8, 100.2, 100.5), date(2026, 8, 10): (98, 98, 98, 98.0)}}
    months = bp.compute_months({"T9": t}, marks, prices, date(2026, 8, 31))
    daily = dict(bp.compute_daily({"T9": t}, months, marks, prices, date(2026, 8, 31)))
    assert daily[date(2026, 7, 31)] == pytest.approx(months[0].index)
    assert daily[date(2026, 8, 31)] == pytest.approx(months[1].index)
    assert daily[date(2026, 8, 5)] < daily[date(2026, 7, 31)]   # intra-month give-back is visible


# ---- drawdown -----------------------------------------------------------------

def test_drawdown_peak_and_trough():
    pts = [("a", 100), ("b", 110), ("c", 99), ("d", 105), ("e", 120)]
    _, (mdd, peak, trough) = bp.drawdown_series(pts)
    assert mdd == pytest.approx(-11.0)        # points of starting equity, not a ratio
    assert (peak, trough) == ("b", "c")


# ---- drawdown from closed equity ---------------------------------------------------

def test_closed_equity_ignores_open_profit_given_back():
    """+10% open, given back to +2% and closed there: daily MDD -8, closed-equity MDD 0."""
    t = make_trade(-1, 100.0, 101.0, risk=2.0, opened=date(2026, 8, 1))
    t.exit_date, t.result_pct = date(2026, 8, 20), 2.0
    daily = [(date(2026, 8, 1), 100.0), (date(2026, 8, 10), 110.0), (date(2026, 8, 20), 102.0)]
    _, (d_mdd, _, _) = bp.drawdown_series(daily)
    _, (c_mdd, peak, trough) = bp.closed_equity_drawdown(daily, {"T9": t})
    assert d_mdd == pytest.approx(-8.0)
    assert c_mdd == pytest.approx(0.0)
    assert (peak, trough) == (None, None)


def test_closed_equity_counts_open_loss_below_realised_high():
    """First trade banks +4%; second is marked 3% under water: -3 from the 104 realised high."""
    a = closed("T1", 2.0, risk=2.0, opened=date(2026, 8, 1), closed_on=date(2026, 8, 5))
    b = make_trade(-1, 100.0, 101.0, risk=2.0, opened=date(2026, 8, 6))
    b.trade_id = "T2"
    daily = [(date(2026, 8, 1), 100.0), (date(2026, 8, 5), 104.0),
             (date(2026, 8, 6), 104.0), (date(2026, 8, 7), 101.0), (date(2026, 8, 8), 106.0)]
    series, (mdd, peak, trough) = bp.closed_equity_drawdown(daily, {"T1": a, "T2": b})
    assert mdd == pytest.approx(-3.0)
    assert (peak, trough) == (date(2026, 8, 5), date(2026, 8, 7))
    assert dict(series)[date(2026, 8, 8)] == 0.0           # open profit above the high: no drawdown


def test_closed_equity_counts_realised_loss_and_never_exceeds_daily():
    a = closed("T1", -1.0, risk=4.0, opened=date(2026, 8, 1), closed_on=date(2026, 8, 5))
    daily = [(date(2026, 8, 1), 100.0), (date(2026, 8, 3), 98.0), (date(2026, 8, 5), 96.0)]
    _, (mdd, peak, trough) = bp.closed_equity_drawdown(daily, {"T1": a})
    assert mdd == pytest.approx(-4.0)
    assert (peak, trough) == (bp.INCEPTION, date(2026, 8, 5))
    _, (d_mdd, _, _) = bp.drawdown_series([(bp.INCEPTION, 100.0)] + daily)
    assert mdd >= d_mdd - 1e-9                              # realised high <= any running high


def test_under_water_recovered_and_ongoing():
    assert bp.longest_under_water([100, 110, 99, 105, 120]) == (2, False)
    assert bp.longest_under_water([100, 110, 99, 105, 108]) == (3, True)
    assert bp.longest_under_water([100, 101, 102]) == (0, False)


# ---- statistics ----------------------------------------------------------------

def closed(tid, r, risk=1.0, opened=date(2026, 8, 1), closed_on=date(2026, 8, 5)):
    t = make_trade(-1, 100.0, 101.0, risk=risk, opened=opened)
    t.trade_id = tid
    t.exit_date, t.result_r, t.result_pct = closed_on, r, r * risk
    t.exit_row = {"event_id": tid, "ts_utc": closed_on.isoformat()}
    return t


def test_profit_factor_with_no_losses():
    s = bp.trade_stats({"A": closed("A", 2.0), "B": closed("B", 0.05)})
    assert s["profit_factor"] is None
    assert s["profit_factor_text"] == "n/a (no losses)"
    assert s["n_scratch"] == 1


def test_stats_on_record_shape():
    ts = {"T1": closed("T1", -1.0, closed_on=date(2026, 8, 5)),
          "T3": closed("T3", -1.0, closed_on=date(2026, 9, 3)),
          "T2": closed("T2", 4.75, closed_on=date(2026, 9, 10)),
          "T4": closed("T4", 3.74, closed_on=date(2026, 9, 11))}
    s = bp.trade_stats(ts)
    assert s["win_rate"] == pytest.approx(50)
    assert s["profit_factor"] == pytest.approx(8.49 / 2)
    assert s["expectancy"] == pytest.approx(6.49 / 4)
    assert s["loss_streak"] == 2
    assert s["best_trade"] == "T2"


def test_annualised_gate():
    assert bp.annualised_stats([1.0] * (bp.MIN_MONTHS_FOR_ANNUALISED - 1)) is None
    out = bp.annualised_stats([1.0] * bp.MIN_MONTHS_FOR_ANNUALISED)
    assert out["annualised_return"] == pytest.approx(12.0)   # simple: mean x 12


# ---- validation ----------------------------------------------------------------

def test_validation_catches_stop_before_exit_and_bad_fill(tmp_path):
    t = make_trade(-1, 100.0, 101.0, opened=date(2026, 8, 3),
                   exit_date=date(2026, 8, 6), exit_price=98.0, result_r=2.0, result_pct=4.0)
    t.open_row = {"event_id": "E1", "ts_utc": "2026-08-03"}
    t.exit_row = {"event_id": "E2", "ts_utc": "2026-08-06"}
    prices = {"X": {date(2026, 8, 3): (100, 100.2, 99.5, 100),
                    date(2026, 8, 4): (100, 101.5, 99.9, 100.2),   # stop traded
                    date(2026, 8, 6): (99, 99.5, 98.5, 99)}}       # 98.0 not in range
    errors, _ = bp.validate([], {"T9": t}, {}, prices, [])
    assert any("stop" in e and "2026-08-04" in e for e in errors)
    assert any("E2" in e and "outside" in e for e in errors)


# ---- frozen files ----------------------------------------------------------------

def test_frozen_files_are_not_regenerated(tmp_path, monkeypatch):
    root = tmp_path
    (root / "trades").mkdir()
    (root / "trades" / "t.md").write_text("line1\nline2\nline3\n", encoding="utf-8")
    (root / "methodology").mkdir()
    (root / "methodology" / "v1.md").write_text("**Version:** 1.1 ·\n", encoding="utf-8")
    perf = root / "performance"
    (perf / "prices").mkdir(parents=True)
    rows = [
        ["event_id", "ts_utc", "ts_source", "trade_id", "thesis_id", "event", "instrument", "contract",
         "direction", "price", "stop", "risk_pct", "notional_pct", "result_r", "result_pct",
         "pct_source", "verdict", "file", "line", "note"],
        ["E1", "2026-07-22", "date", "T1", "TH1", "open", "X", "", "short", "100", "101", "2.00",
         "200", "", "", "", "", "trades/t.md", "1", ""],
        ["E2", "2026-08-10", "date", "T1", "TH1", "exit", "X", "", "short", "98", "101", "2.00",
         "", "2.00", "4.00", "stated", "Confirmed", "trades/t.md", "2", ""],
    ]
    with open(perf / "registry.csv", "w", newline="", encoding="utf-8") as fh:
        csv.writer(fh).writerows(rows)
    (perf / "marks.csv").write_text("month_end,trade_id,instrument,mark,price_source,source_url\n"
                                    "2026-07-31,T1,X,99,test,test\n", encoding="utf-8")
    (perf / "prices" / "X.csv").write_text(
        "date,open,high,low,close,source\n2026-07-22,100,100.5,99.8,100,t\n"
        "2026-07-31,99,99.2,98.9,99,t\n2026-08-10,98.5,98.6,97.9,98,t\n", encoding="utf-8")
    monkeypatch.chdir(root)
    monkeypatch.setitem(bp.COST_BPS_PER_SIDE, "X", 0.5)
    assert bp.main(["--today", "2026-09-15"]) == 0
    frozen = perf / "months" / "2026-07.json"
    assert json.loads(frozen.read_text(encoding="utf-8"))["label"] == "Backfilled on 2026-09-15"
    frozen.write_text('{"label": "Frozen on 2026-08-01", "sentinel": true}', encoding="utf-8")
    assert bp.main(["--today", "2026-09-16"]) == 0
    assert json.loads(frozen.read_text(encoding="utf-8"))["sentinel"] is True          # untouched
    before = (root / "PERFORMANCE.md").read_text(encoding="utf-8")
    assert bp.main(["--today", "2026-09-16"]) == 0
    assert (root / "PERFORMANCE.md").read_text(encoding="utf-8") == before            # idempotent


def test_compounded_side_figure():
    assert bp.compounded_equivalent([10.0, -10.0]) == pytest.approx(-1.0)   # 1.1 x 0.9 - 1
    assert bp.compounded_equivalent([]) == pytest.approx(0.0)


def test_readme_block_only_touches_markers(tmp_path):
    readme = tmp_path / "README.md"
    readme.write_text(f"# Title\n\nintro\n\n{bp.README_START}\nold\n{bp.README_END}\n\n## Rest\nkept\n", encoding="utf-8")
    ctx = {"metrics": {"since_inception": 10.0, "compounded": 10.5, "mdd_m": -2.0, "mdd_d": -3.0, "mdd_c": -1.0,
                       "n_open": 0},
           "stats": {"win_rate": 50.0, "payoff": None, "n_win": 1, "n_closed": 2},
           "months": [bp.Month(2026, 8, date(2026, 7, 31), date(2026, 8, 31), True, False, ret=4.0)],
           "as_of": date(2026, 8, 31)}
    assert bp.update_readme(ctx, str(readme))
    text = readme.read_text(encoding="utf-8")
    assert "old" not in text and "intro" in text and "kept" in text
    assert "**+10.00%**" in text and "**\u22122.00%**" in text
    assert not bp.update_readme(ctx, str(readme))           # second run: no change


def test_readme_without_markers_is_untouched(tmp_path):
    readme = tmp_path / "README.md"
    readme.write_text("# Title\nno markers\n", encoding="utf-8")
    assert not bp.update_readme({}, str(readme))
    assert readme.read_text(encoding="utf-8") == "# Title\nno markers\n"


# ---- proof of timing table --------------------------------------------------------

def test_proof_table_rows():
    sha = "a" * 40
    proofs = {"trades/x.md": {"commit": sha, "by": ("2026-09-15T18:56:40Z", sha + ".json", "receipt")},
              "trades/y.md": {"commit": sha, "by": ("2026-08-24T22:03:38Z", None, "GH Archive")},
              "trades/z.md": {"commit": sha, "by": None}}
    L = bp.proof_table(["trades/x.md", "trades/y.md", "trades/z.md"], proofs)
    assert any("15 Sep 2026 18:56" in l and "Bitcoin proof" in l for l in L)
    assert any("24 Aug 2026 22:03" in l and "[GH Archive]" in l for l in L)
    assert any("not covered" in l for l in L)


def test_proof_table_push_log_links_activity_page():
    sha = "b" * 40
    proofs = {"trades/p.md": {"commit": sha,
                              "by": ("2026-08-05T10:09:18Z", None, "GitHub push log")}}
    L = bp.proof_table(["trades/p.md"], proofs)
    row = [l for l in L if "p.md" in l][0]
    assert "5 Aug 2026 10:09" in row
    assert "/activity?ref=main&sort=asc" in row and "Bitcoin proof" not in row


# ---- v1.4: costs, stop moves, risk to stops ---------------------------------------

def test_costs_charged_both_sides_plus_carry():
    """350% notional at 0.5bp a side = 0.0175% a side; +4.00% gross becomes +3.915% net."""
    t = make_trade(-1, 100.0, 101.0, risk=2.0, opened=date(2026, 8, 1))
    t.instrument, t.notional_pct = "SPX", 350.0
    t.exit_date, t.result_r, t.result_pct = date(2026, 8, 20), 2.0, 4.0
    t.exit_row = {"event_id": "E2", "carry_pct": "0.05"}
    assert bp.apply_costs({"T9": t}, []) == []
    assert t.side_cost_pct == pytest.approx(0.0175)
    assert t.result_pct == pytest.approx(4.0 - 0.035 - 0.05)
    assert t.result_r == pytest.approx(t.result_pct / 2.0)
    assert (t.result_r_gross, t.result_pct_gross) == (2.0, 4.0)


def test_costs_stop_the_build_for_unknown_instrument():
    t = make_trade(-1, 100.0, 101.0)
    t.notional_pct = 100.0
    errors = bp.apply_costs({"T9": t}, [])
    assert errors and "no cost rate" in errors[0]


def test_open_value_carries_entry_cost():
    t = make_trade(-1, 100.0, 101.0, risk=2.0)
    t.side_cost_pct = 0.05
    assert t.open_value(99.0) == pytest.approx(2.0 - 0.05)


def test_stop_move_to_entry_removes_risk_not_r():
    t = make_trade(-1, 100.0, 102.0, risk=4.0, opened=date(2026, 9, 21))
    t.stop_moves.append((date(2026, 12, 4), 100.0))
    assert t.risk_at(date(2026, 12, 3)) == pytest.approx(4.0)
    assert t.risk_at(date(2026, 12, 4)) == pytest.approx(0.0)       # from that close
    assert t.stop_during(date(2026, 12, 4)) == 102.0                # working stop that day
    assert t.stop_during(date(2026, 12, 5)) == 100.0
    assert t.open_r(98.0) == pytest.approx(1.0)                     # R still vs entry stop


def test_validation_uses_moved_stop_from_next_session():
    t = make_trade(-1, 100.0, 102.0, opened=date(2026, 8, 3))
    t.open_row = {"event_id": "E1", "ts_utc": "2026-08-03"}
    t.stop_moves.append((date(2026, 8, 4), 100.0))
    prices = {"X": {date(2026, 8, 3): (100, 100.2, 99.5, 100),
                    date(2026, 8, 4): (99, 100.5, 98.0, 98.5),    # above 100: old stop still working
                    date(2026, 8, 5): (98, 100.1, 97.5, 98.0)}}   # moved stop traded
    errors, _ = bp.validate([], {"T9": t}, {}, prices, [])
    assert not any("2026-08-04" in e for e in errors)
    assert any("stop 100.0 traded on 2026-08-05" in e for e in errors)


def test_floor_is_closed_drawdown_minus_risk_to_stops():
    """Bank -4%, then a 2%-risk trade is open: floor = -4 - 2 = -6; drawdown sits above it."""
    a = closed("T1", -1.0, risk=4.0, opened=date(2026, 7, 22), closed_on=date(2026, 8, 4))
    b = make_trade(-1, 100.0, 101.0, risk=2.0, opened=date(2026, 8, 5))
    b.trade_id = "T2"
    daily = [(date(2026, 7, 22), 100.0), (date(2026, 8, 4), 96.0), (date(2026, 8, 6), 95.0)]
    floor = dict(bp.closed_equity_floor(daily, {"T1": a, "T2": b}))
    cdd = dict(bp.closed_equity_drawdown(daily, {"T1": a, "T2": b})[0])
    assert floor[date(2026, 7, 22)] == pytest.approx(-4.0)          # T1 open, 4% at risk
    assert floor[date(2026, 8, 6)] == pytest.approx(-6.0)
    assert all(cdd[d] >= floor[d] - 1e-9 for d in floor)


def test_open_table_shows_stop_in_force():
    t = make_trade(-1, 100.0, 102.0, risk=4.0, opened=date(2026, 9, 21))
    assert "102" in bp._stop_cell(t, date(2026, 12, 3)) and "entry stop" not in bp._stop_cell(t, date(2026, 12, 3))
    t.stop_moves.append((date(2026, 12, 4), 100.0))
    cell = bp._stop_cell(t, date(2026, 12, 11))
    assert cell.startswith("100") and "entry stop 102" in cell


def test_month_does_not_freeze_with_unregistered_trade_file(tmp_path, monkeypatch):
    """A trade file dated in a month about to freeze, missing from the registry, stops the build."""
    root = tmp_path
    (root / "trades").mkdir()
    (root / "trades" / "t.md").write_text("line1\nline2\nline3\n", encoding="utf-8")
    (root / "trades" / "2026-07-25_FORGOTTEN.md").write_text("x\n", encoding="utf-8")
    (root / "methodology").mkdir()
    (root / "methodology" / "v1.md").write_text("**Version:** 1.4 ·\n", encoding="utf-8")
    perf = root / "performance"
    (perf / "prices").mkdir(parents=True)
    rows = [
        ["event_id", "ts_utc", "ts_source", "trade_id", "thesis_id", "event", "instrument", "contract",
         "direction", "price", "stop", "risk_pct", "notional_pct", "result_r", "result_pct",
         "pct_source", "verdict", "file", "line", "note"],
        ["E1", "2026-07-22", "date", "T1", "TH1", "open", "X", "", "short", "100", "101", "2.00",
         "200", "", "", "", "", "trades/t.md", "1", ""],
        ["E2", "2026-08-10", "date", "T1", "TH1", "exit", "X", "", "short", "98", "101", "2.00",
         "", "2.00", "4.00", "stated", "Confirmed", "trades/t.md", "2", ""],
    ]
    with open(perf / "registry.csv", "w", newline="", encoding="utf-8") as fh:
        csv.writer(fh).writerows(rows)
    (perf / "marks.csv").write_text("month_end,trade_id,instrument,mark,price_source,source_url\n"
                                    "2026-07-31,T1,X,99,test,test\n", encoding="utf-8")
    (perf / "prices" / "X.csv").write_text(
        "date,open,high,low,close,source\n2026-07-22,100,100.5,99.8,100,t\n"
        "2026-07-31,99,99.2,98.9,99,t\n2026-08-10,98.5,98.6,97.9,98,t\n", encoding="utf-8")
    monkeypatch.chdir(root)
    monkeypatch.setitem(bp.COST_BPS_PER_SIDE, "X", 0.5)
    assert bp.main(["--today", "2026-09-15"]) == 1                # July would freeze: refused
    assert not (perf / "months" / "2026-07.json").exists()
    with open(perf / "registry.csv", "a", newline="", encoding="utf-8") as fh:
        csv.writer(fh).writerow(["E3", "2026-07-25", "date", "", "", "non-trade", "", "", "", "", "",
                                 "", "", "", "", "", "", "trades/2026-07-25_FORGOTTEN.md", "1", ""])
    assert bp.main(["--today", "2026-09-15"]) == 0                # registered: freezes
    assert (perf / "months" / "2026-07.json").exists()


def test_period_return_is_the_sum_of_its_months():
    """Simple returns add: a quarter of +3.11, -3.68, +13.82 is +13.25, not +14.25."""
    ms = [bp.Month(2026, m, date(2026, m, 1), date(2026, m, 28), True, False, ret=r)
          for m, r in ((7, 3.11), (8, -3.68), (9, 13.82))]
    idx = 100.0
    for mo in ms:
        idx += mo.ret
        mo.index = idx
    md = bp.build_period_md("2026-Q3", ms, ms, {}, "1.5", "abc1234", "Frozen on 2026-10-01", "x")
    assert "**Period return:** +13.25%" in md


def test_thesis_profit_rate_counts_withdrawn_losses_and_leaves_out_open():
    """Methodology §9: every finished thesis counts by net result; open ones never do."""
    def t(tid, th, pct):
        x = closed(tid, pct if pct is not None else 0.0)
        x.thesis_id, x.result_pct = th, pct
        if pct is None:
            x.exit_date = x.exit_row = None
        return x
    trades = {"T1": t("T1", "A", -4.0), "T2": t("T2", "A", 9.0),      # finished, net profit
              "T3": t("T3", "B", -1.5),                               # withdrawn at a loss
              "T4": t("T4", "C", -4.0), "T5": t("T5", "C", None)}     # one closed, one still open
    assert not trades["T5"].closed
    verdicts = {"A": ("Confirmed", None), "B": ("Withdrawn", None), "C": ("Open", None)}
    assert bp.thesis_profit_text(trades, verdicts) == \
        "50% (1 of 2 finished, including 1 withdrawn) · 1 open, not included"
    only_open = {k: v for k, v in trades.items() if k in ("T4", "T5")}
    assert bp.thesis_profit_text(only_open, verdicts) == "— (none finished) · 1 open, not included"
