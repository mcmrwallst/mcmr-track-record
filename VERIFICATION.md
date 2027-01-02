# Verification

This document states exactly what this repository proves, what it does not
prove, and how to check both without taking my word for anything. It is
generated from the receipt files in `/receipts`, not written by hand, so it
cannot drift out of line with the evidence.

*Generated 2027-01-02 02:30 UTC — 68 of 68 commits attested.*

---

## Check a trade in 2 minutes

No installs, no downloads and no account needed.

**Quickest check — GitHub's push log.** Open the repository's
[Activity page](https://github.com/mcmrwallst/mcmr-track-record/activity?ref=main&sort=asc) (oldest first). Every push is listed with
the time GitHub's servers received it — hover a date for the exact time. I
cannot set, edit or delete those entries, and rewriting history would show
up as a *force push*. There are none. Find the commit from a trade's
**Proof of timing** table and read off when GitHub had it.

**Backup check — Bitcoin.** Independent of GitHub, for pushes from
11 September 2026 onward:

1. Open a thesis page from [Performance](PERFORMANCE.md) (Trades and theses).
   The **Proof of timing** table at the bottom lists each file's first commit.
2. **Click the commit.** GitHub shows the file exactly as first published. Check
   the price, stop and wording against the page.
3. **Click receipt.** `received_by_github_utc` is the time GitHub's own servers
   received the push. I cannot set that clock.
4. **Click Bitcoin**, then *Download raw file*. Download the receipt the same way.
5. Go to [opentimestamps.org](https://opentimestamps.org), drop in the `.ots`
   file, then the receipt when it asks for the original. It shows the Bitcoin
   block that fixes the receipt's date. Change one character of the receipt and
   the check fails.

Why this covers the trade itself: the receipt contains the commit hash, and a
commit hash is a fingerprint of every file and every earlier commit. Altering a
trade file afterwards would change the hash and break the chain to the proof.
A proof from the last day or so may still show *pending*; proofs are upgraded
to a Bitcoin block daily. Files pushed before 11 September 2026 predate the
Bitcoin receipts; their push times come from GitHub's push log above.

## The two timestamps

A git commit carries two different dates, and they are not equally trustworthy.

**1. The commit date** — written inside the commit object by the machine that
created it, from that machine's clock. It can be set to any value:

```
GIT_AUTHOR_DATE="2019-03-04T09:12:00" GIT_COMMITTER_DATE="2019-03-04T09:12:00" \
  git commit -m "..."
```

This is the date github.com displays in the file listing. **It is not evidence.**
Any repository owner can set it freely, and people routinely do.

**2. The push receipt** — recorded by GitHub's servers when a commit arrives at
github.com. The person pushing cannot set it. **This is evidence.** Those
receipts are not stored in a git repository by default; the files in
[`/receipts`](receipts/) are this ledger's captured copies of them.

## Why one receipt covers many commits

A commit hash is computed over its contents *and its parent's hash*, which is
computed over *its* parent, and so on. So proving a single commit existed at
time *T* proves every ancestor of it existed by *T* as well — an ancestor
cannot be altered or inserted after the fact without changing every hash that
follows it. The table below therefore gives each commit the earliest receipt
that covers it, whether that receipt names the commit directly or reaches it
through the chain.

This also means tightness varies. A commit pushed seconds after it was written
has a bound measured in seconds. A commit that sat unpushed, or whose own push
event has since been discarded by GitHub, is bounded by the next receipt after
it — which may be days or weeks later. Both are real attestation; they are not
equally strong, and the table does not pretend otherwise.

## Coverage

| Commit | Claimed (UTC) | Proven to exist by | Gap | Source |
|---|---|---|---|---|
| `cde71dbc` `Initialize track record ledger: templates, ...` | 2026-07-22 08:16:23Z | 2026-07-22 09:31:15Z | 74m | GitHub push log |
| `7abda40a` `Update 2026-07-22_ES_UPDATE_EXAMPLE.md` | 2026-07-22 09:44:42Z | 2026-07-22 09:44:47Z | 5s | GitHub push log |
| `2e408074` `Create 2026-07-22_ZN_short_ceiling_test.md` | 2026-07-22 19:33:45Z | 2026-07-22 19:33:48Z | 3s | GitHub push log |
| `3db5d21d` `Update 2026-07-22_ZN_short_ceiling_test.md` | 2026-07-23 06:06:31Z | 2026-07-23 06:06:46Z | 15s | GitHub push log |
| `cbf4ebc2` `Updates and Correction` | 2026-07-27 19:30:08Z | 2026-07-27 19:30:42Z | 34s | GitHub push log |
| `5f6ca920` `Create 2026-07-22_ZN_short _ceiling_test_ex...` | 2026-08-05 09:18:03Z | 2026-08-05 09:18:06Z | 3s | GitHub push log |
| `31bfe91f` `ZB short, ceiling test continues` | 2026-08-05 10:09:14Z | 2026-08-05 10:09:18Z | 4s | GitHub push log |
| `ab8d507f` `This is a Update on ZB position` | 2026-08-24 22:03:33Z | 2026-08-24 22:03:38Z | 5s | GitHub push log |
| `d1e2a1b0` `Update 2026-08-24_ZB_short_ceiling_test_upd...` | 2026-08-24 23:03:15Z | 2026-08-24 23:03:20Z | 5s | GitHub push log |
| `a4050cf4` `Create 2026-09-02_SPX_short_vol_asymmetry_o...` | 2026-09-02 21:44:01Z | 2026-09-02 21:44:05Z | 4s | GitHub push log |
| `5413626b` `Update 2026-09-02_SPX_short_vol_asymmetry_o...` | 2026-09-02 21:49:19Z | 2026-09-02 21:49:22Z | 3s | GitHub push log |
| `6d5b964d` `Create 2026-09-03_SPX_short_vol_asymmetry_e...` | 2026-09-03 20:14:09Z | 2026-09-03 20:14:13Z | 4s | GitHub push log |
| `ce3ebf35` `Create 2026-09-03_SPX_short_vol_asymmetry_r...` | 2026-09-03 20:40:55Z | 2026-09-03 20:41:00Z | 5s | GitHub push log |
| `5ea054eb` `Create 2026-09-10-ZB-short-exit.md` | 2026-09-10 16:37:20Z | 2026-09-10 16:37:25Z | 5s | GitHub push log |
| `3d725155` `Create 2026-09-10_SPX_short_vol_asymmetry_e...` | 2026-09-10 20:12:19Z | 2026-09-10 20:12:22Z | 3s | GitHub push log |
| `a389355e` `Update 2026-09-10-ZB-short-exit.md` | 2026-09-10 21:09:50Z | 2026-09-10 21:09:53Z | 3s | GitHub push log |
| `c045a204` `System updates` | 2026-09-11 18:22:53Z | 2026-09-11 18:23:08Z | 15s | GitHub push log + Bitcoin |
| `f0fc7bf0` `Update VERIFICATION.md` | 2026-09-11 18:35:48Z | 2026-09-11 18:35:56Z | 8s | GitHub push log + Bitcoin |
| `8bbc49bc` `This is the updates for the verification of...` | 2026-09-11 22:13:49Z | 2026-09-11 22:13:59Z | 10s | GitHub push log + Bitcoin |
| `521f298e` `Update VERIFICATION.md` | 2026-09-11 22:31:59Z | 2026-09-11 22:31:59Z | 0s | GitHub push log + Bitcoin |
| `c185912b` `update` | 2026-09-11 23:21:02Z | 2026-09-11 23:21:47Z | 45s | GitHub push log + Bitcoin |
| `42ae2802` `updates` | 2026-09-11 23:49:52Z | 2026-09-11 23:54:53Z | 5m | GitHub push log + Bitcoin |
| `e2db1aef` `Merge branch 'main' of github.com/mcmrwalls...` | 2026-09-11 23:52:21Z | 2026-09-11 23:54:53Z | 2m | GitHub push log + Bitcoin |
| `24e165b6` `Mark unresolvable X anchor` | 2026-09-11 23:53:01Z | 2026-09-11 23:54:53Z | 112s | GitHub push log + Bitcoin |
| `568cd322` `Create 2026-09-15_ZB_CONCLUSION.md` | 2026-09-15 18:56:00Z | 2026-09-15 18:56:29Z | 29s | GitHub push log + Bitcoin |
| `afd9c386` `Merge branch 'main' of github.com/mcmrwalls...` | 2026-09-15 18:56:06Z | 2026-09-15 18:56:29Z | 23s | GitHub push log + Bitcoin |
| `23a8ea63` `Update build_verification.py` | 2026-09-15 19:08:18Z | 2026-09-15 19:08:23Z | 5s | GitHub push log + Bitcoin |
| `604f54f7` `Create 2026-09-21_SPX_THESIS.md` | 2026-09-21 19:56:51Z | 2026-09-21 19:56:57Z | 6s | GitHub push log + Bitcoin |
| `755448aa` `Add notional exposure to position table` | 2026-09-21 23:38:55Z | 2026-09-21 23:39:00Z | 5s | GitHub push log + Bitcoin |
| `3d03ea28` `First signed commit` | 2026-10-02 16:05:27Z | 2026-10-02 16:09:37Z | 4m | GitHub push log + Bitcoin |
| `ee969d2a` `Create 2026-11-02_SPX500_UPDATE.md` | 2026-11-02 22:00:19Z | 2026-11-02 22:00:23Z | 4s | GitHub push log + Bitcoin |
| `3f9f253d` `Create 2026-11-03_SPX500_CORRECTION.md` | 2026-11-03 22:38:35Z | 2026-11-03 22:38:39Z | 4s | GitHub push log + Bitcoin |
| `28a20167` `Create 2026-11-05_SPX500_UPDATE.md` | 2026-11-05 22:18:14Z | 2026-11-05 22:18:19Z | 5s | GitHub push log + Bitcoin |
| `8a661f1a` `Clarify model portfolio; withdraw broker-ve...` | 2026-11-18 11:05:32Z | 2026-11-18 11:05:39Z | 7s | GitHub push log + Bitcoin |
| `3936c7f8` `Add reporting methodology v1` | 2026-11-18 11:16:48Z | 2026-11-18 11:16:52Z | 4s | GitHub push log + Bitcoin |
| `1e93fb37` `Create 2026-11-20_SPX500_UPDATE.md` | 2026-11-20 20:54:25Z | 2026-11-20 20:54:29Z | 4s | GitHub push log + Bitcoin |
| `d975d50f` `Add performance registry, marks and price data` | 2026-11-20 23:00:42Z | 2026-11-20 23:46:27Z | 45m | GitHub push log + Bitcoin |
| `94c8493d` `Methodology 1.1: date-only fills, single-co...` | 2026-11-20 23:05:26Z | 2026-11-20 23:05:29Z | 3s | GitHub push log + Bitcoin |
| `6fdb1722` `Merge branch 'main' into performance-build` | 2026-11-20 23:11:07Z | 2026-11-20 23:46:27Z | 35m | GitHub push log + Bitcoin |
| `1473b0b1` `Methodology 1.2: simple, non-compounded ret...` | 2026-11-20 23:33:45Z | 2026-11-20 23:33:53Z | 8s | GitHub push log + Bitcoin |
| `f30e51a2` `Merge branch 'main' into performance-build` | 2026-11-20 23:34:56Z | 2026-11-20 23:46:27Z | 11m | GitHub push log + Bitcoin |
| `231c4fad` `Add performance build script, tests and wor...` | 2026-11-20 23:42:31Z | 2026-11-20 23:46:27Z | 3m | GitHub push log + Bitcoin |
| `bee72880` `Simpler README and front page; reproducible...` | 2026-11-21 00:14:57Z | 2026-11-21 00:15:02Z | 5s | GitHub push log + Bitcoin |
| `9af9249c` `Proof table, 2-minute check, daily proof up...` | 2026-11-21 00:44:20Z | 2026-11-21 00:44:24Z | 4s | GitHub push log + Bitcoin |
| `e57f26db` `Readme edited and X account added` | 2026-11-21 00:56:18Z | 2026-11-21 00:56:22Z | 4s | GitHub push log + Bitcoin |
| `9717d70e` `Add GitHub push log as timing source` | 2026-11-24 09:27:24Z | 2026-11-24 09:27:42Z | 18s | GitHub receipt + Bitcoin |
| `3ab255eb` `Add Internet Archive copy of push log` | 2026-11-24 12:39:43Z | 2026-11-24 12:40:05Z | 22s | GitHub receipt + Bitcoin |
| `e378ee03` `Show Bitcoin stamps in coverage table` | 2026-11-24 12:46:11Z | 2026-11-24 12:46:34Z | 23s | GitHub receipt + Bitcoin |
| `876a6531` `ix Bitcoin label for multi-commit pushes` | 2026-11-24 13:46:45Z | 2026-11-24 13:46:59Z | 14s | GitHub receipt + Bitcoin |
| `05b76b2e` `Create 2026-12-04_USDJPY-SHORT_THESIS.md` | 2026-12-04 21:58:00Z | 2026-12-04 21:58:23Z | 23s | GitHub receipt + Bitcoin |
| `0706324d` `SPX500 short — update 5: stop moved to entry` | 2026-12-04 22:54:38Z | 2026-12-04 22:54:50Z | 12s | GitHub receipt + Bitcoin |
| `322104b5` `November month-end: SPX closes 23–30 Nov an...` | 2026-12-05 17:22:14Z | 2026-12-05 17:22:25Z | 11s | GitHub receipt + Bitcoin |
| `5fdf69ea` `USD/JPY short exit, thesis withdrawn (+0.24...` | 2026-12-07 20:27:02Z | 2026-12-07 20:27:26Z | 24s | GitHub receipt + Bitcoin |
| `5d3a4e79` `ZN long thesis, expression 2 of Q4-2018 ana...` | 2026-12-08 10:48:29Z | 2026-12-08 10:48:44Z | 15s | GitHub receipt + Bitcoin |
| `5f9084b4` `SPX500 short — update 6: 2018 analog now co...` | 2026-12-09 20:18:19Z | 2026-12-09 20:18:44Z | 25s | GitHub receipt + Bitcoin |
| `20bd3253` `Methodology 1.3: add max drawdown from clos...` | 2026-12-09 20:51:16Z | 2026-12-09 20:51:29Z | 13s | GitHub receipt + Bitcoin |
| `8fcbb273` `Methodology v1.4: net of trading costs, sto...` | 2026-12-11 23:58:54Z | 2026-12-11 23:59:06Z | 12s | GitHub receipt + Bitcoin |
| `b9dff822` `Chart colours readable in dark mode` | 2026-12-12 00:08:19Z | 2026-12-12 00:08:30Z | 11s | GitHub receipt + Bitcoin |
| `291d50cf` `Clearer thesis charts: labelled exits and t...` | 2026-12-12 00:15:13Z | 2026-12-12 00:15:24Z | 11s | GitHub receipt + Bitcoin |
| `cd7a99ca` `Equity chart: one row per thesis instead of...` | 2026-12-12 00:19:57Z | 2026-12-12 00:20:18Z | 21s | GitHub receipt + Bitcoin |
| `9abdc740` `quity chart: flat when no position, clearer...` | 2026-12-12 00:42:51Z | 2026-12-12 00:43:02Z | 11s | GitHub receipt + Bitcoin |
| `f7370dcf` `December: SPX stop to entry, USD/JPY short ...` | 2026-12-12 01:04:18Z | 2026-12-12 01:04:41Z | 23s | GitHub receipt + Bitcoin |
| `a77650ef` `Freeze safety: no month freezes with an unr...` | 2026-12-12 01:12:18Z | 2026-12-12 01:12:40Z | 22s | GitHub receipt + Bitcoin |
| `56cce548` `Methodology v1.5: fix period-return headlin...` | 2026-12-12 01:20:40Z | 2026-12-12 01:21:01Z | 21s | GitHub receipt + Bitcoin |
| `9496af2a` `Open ZB long, Q4-2018 analog expression 2` | 2026-12-22 20:28:25Z | 2026-12-22 20:28:43Z | 18s | GitHub receipt + Bitcoin |
| `b57e2538` `Close ZB long, stopped out -1R (Q4-2018 ana...` | 2027-01-01 13:30:37Z | 2027-01-01 13:30:54Z | 17s | GitHub receipt + Bitcoin |
| `eeb7436a` `Year-end 2026 data: ZB long (T007), prices ...` | 2027-01-02 02:10:42Z | 2027-01-02 02:10:55Z | 13s | GitHub receipt + Bitcoin |
| `78a42a9b` `Methodology v1.6: thesis profit rate replac...` | 2027-01-02 02:29:52Z | 2027-01-02 02:30:03Z | 11s | GitHub receipt + Bitcoin |

## External anchors (X)

X post IDs encode their own creation time, assigned by X's servers and
not settable by the account holder. A commit that cites a post cannot
have existed before that post did — so these fix hard **lower** bounds,
from a source with no connection to GitHub or to this repository.

| Post | Published (UTC) | Cited by | Commit claims | Offset |
|---|---|---|---|---|
| `2080008904050876658` *(dead link)* | 2026-07-22T19:15:42Z | `2e408074` | 2026-07-22T19:33:45Z | **no weight** |
| [`2080171221656691106`](https://x.com/mcmrwallst/status/2080171221656691106) | 2026-07-23T06:00:41Z | `3db5d21d` | 2026-07-23T06:06:31Z | 5m |

**Verify these yourself without an X account:** take the post id and
compute `(id >> 22) + 1288834974657`. The result is milliseconds since
the Unix epoch. It works even if the post or the account is gone,
because the time is inside the identifier rather than on the page.

These bound a commit from below, not above. They establish that an entry
could not have been written earlier than stated; the push receipts above
are what bound it from the other side.

A row marked *(dead link)* carries **no evidential weight**. The post
no longer resolves on X, so nobody can confirm the identifier ever
belonged to a real post — and any number decodes to some date. It is
listed because it appears in this repository's history and removing it
would be concealment, not because it proves anything.

## What this repository proves

**Sequence and content, cryptographically.** Every commit hash covers its
parent, so the chain fixes the order of entries and the exact content at each
step. Nothing published here can be altered without changing every subsequent
hash.

**That the history has not been rewritten.** Rewriting requires a force-push,
which changes every downstream hash. The receipts record what the chain looked
like at specific past moments, which makes that check possible after the fact
rather than only in the moment.

**That commits reached GitHub no later than the times in the table above.**
Rows sourced from the GitHub push log are GitHub's own record of each push,
readable by anyone on the repository's [Activity page](https://github.com/mcmrwallst/mcmr-track-record/activity?ref=main&sort=asc); the
file in `/receipts` is only a copy of it. Receipts sourced from the GitHub events API are GitHub's own server-side
records. Receipts sourced from GH Archive come from a permanent third-party
mirror of GitHub's public event stream, operated by nobody connected to this
account — each names the exact archive file it came from, so it can be
re-derived independently.

## What this repository does NOT prove

**That trades were placed, at the prices stated, in the size stated.** This is
a model portfolio: the reference book for my trading. Every decision is
published and timestamped in real time, before the outcome is known. Live
execution follows the same theses, though sizing and timing can differ, so
results here are the reference book's rather than an account statement. See
[methodology/v1.md](methodology/v1.md).

**That an entry pre-dates the trade it describes, beyond what the table shows.**
Where the gap column reads in days, the commit is bounded only loosely. Those
entries are consistent with the record and I believe them accurate, but they
are not tightly provable and are not presented as if they were.

**That any entry represents skill rather than variance.** The sample is far too
small for that question to be answerable. The reasoning is what is on offer,
not the win rate.

## Known departures from the ledger rules

Listed here rather than left for a reader to discover, because a reader who
finds them unaided will reasonably assume they were meant to stay hidden.

- **Trade files have been edited after first publication.** All such edits are
  visible via `git log -p -- trades/`. One, commit `3db5d21d`, was made roughly
  ten hours after publication and **added an invalidation condition to a section
  headed "posted now so I can't move goalposts later."** That contradicts the
  section's purpose. It was not concealed and is not defended; it is why the
  ledger rule has since changed to forbid editing a published file at all.

- **The ZB exit file was edited the evening it was published.** Commit
  `a389355e`, about 4h30m after `2026-09-10-ZB-short-exit.md` was first pushed
  and before the no-edit rule, filled template placeholders with the exit price
  the file already stated (107'07'0), changed Brent from "approaching $100" to
  "at $105", and removed a paragraph. That paragraph attributed the final
  session to August PPI, which it called rate-path rather than term premium. It
  bears on how fully the result confirms the term-premium thesis (TH01), so it is
  listed here; the original text is in the commit history.

- **A published file was edited after that rule was adopted.** Commit
  `755448aa`, about 3h40m after `2026-09-21_SPX_THESIS.md` was published, added a
  notional-exposure row and reworded its footer. No price, stop, risk figure or
  kill condition changed. It breaks the rule adopted on 2026-09-11 all the same,
  and is listed here for that reason.

- **An execution-verification claim was published and later withdrawn.** Earlier
  versions of this document and the README, and `2026-09-15_ZB_CONCLUSION.md`,
  said execution and P&L were verified separately through a broker-linked third
  party. That is superseded: results here are reference-book results, and
  execution records are not published. The conclusion file is left unedited
  under Rule 2; this entry is the correction.

- **Entry timestamps have lagged commit times.** The SPX entry of 2026-09-02 is
  stamped 19:58:07 UTC in the file and was committed at 21:44:01 UTC — a lag of
  1h46m. Any entry whose commit post-dates its stated fill documents a decision;
  it does not prove the decision pre-dated the fill.

- **Author identity is inconsistent across early commits,** which carry differing
  author names and one placeholder email address. Commits are signed from the
  setup date onward; earlier ones are not, and their authorship is not
  cryptographically established.

- **Early push events were nearly lost, then found.** GitHub's events API
  discards history far sooner than its documented 90 days, and GH Archive
  missed four pushes between 23 July and 5 August 2026. Until 23 November 2026
  this table bounded those four commits only by a push on 24 August (gaps of
  19–32 days). GitHub's push log, which keeps every push, shows each was in
  fact pushed within a minute of being committed. The log was always public;
  it had simply not been used as a source.

- **The push log depends on GitHub.** It is GitHub's record, not a third
  party's. It would not survive deletion of the repository, which is why
  the Internet Archive holds a copy (see below). Where a commit
  also has a GH Archive or Bitcoin-stamped receipt, that is the stronger proof
  even if its time is later.

- **A rendered link in this document pointed at an unrelated account.** The
  coverage table truncates long commit subjects. Merge commits carry the clone
  URL in their subject, and truncating commit `e2db1aef` left the bare prefix
  `https://github.com/m`, which GitHub autolinked to a stranger's profile.
  Present from the 2026-09-11 build until 2026-09-15. It affected the rendered
  link only — no SHA, claimed time, proven time, gap or source in the table was
  wrong, and no receipt was involved. Fixed in `scripts/build_verification.py`
  by stripping URL schemes before truncation. This document is generated, so the
  correction is a rebuild rather than an edit to a published file.

## How to verify, independently

**Check the history has not been rewritten:**

```bash
git clone https://github.com/mcmrwallst/mcmr-track-record
cd mcmr-track-record
git log --oneline --graph
git fsck --full
```

**Read every edit ever made to a trade file:**

```bash
git log -p --follow -- trades/
```

**Check the outside copy.** The Internet Archive saved the push log on
24 November 2026 ([snapshot](https://web.archive.org/web/20261124093542/https://github.com/mcmrwallst/mcmr-track-record/activity?ref=main&sort=asc)), covering pushes from 22 July
to 15 September 2026. The page looks blank there. To read it, open
`view-source:https://web.archive.org/web/20261124093542id_/https://github.com/mcmrwallst/mcmr-track-record/activity?ref=main&sort=asc`
and search (Ctrl+F) for a commit, e.g. `31bfe91`.

**Check GitHub's push log.** Open the
[Activity page](https://github.com/mcmrwallst/mcmr-track-record/activity?ref=main&sort=asc) and compare it with
`receipts/push_log_github_activity.json`. Each entry names the range pushed
(`before`…`head`) and GitHub's time. A *force push* entry would mean history
was rewritten.

**Check a receipt against the third-party mirror.** Open the relevant file in
`/receipts`, take the `received_by_github_utc` and `event_id`, then fetch the
GH Archive hour named in `source_file` and search it for that event id. That
route depends on neither this repository nor this account existing.

**Check a blockchain proof**, for commits stamped by the timestamping workflow:

```bash
pip install opentimestamps-client
ots verify receipts/<commit-sha>.json.ots
```

Nothing has been removed from this history. If a trade went badly, it is still
in here.
