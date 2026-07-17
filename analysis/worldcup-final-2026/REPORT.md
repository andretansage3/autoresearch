# Spain vs Argentina — 2026 World Cup Final: Statistical Match Analysis

**Match:** 2026 FIFA World Cup Final · July 19, 2026 · MetLife Stadium, East Rutherford NJ
**Referee:** Slavko Vinčić (SVN) — FIFA-confirmed · **VAR:** Bastian Dankert (GER) — confirmed
**Analysis date:** July 17, 2026 (two days before kickoff; lineups are predicted, not confirmed)

---

## The five answers

| # | Question | Answer | Model probability (confidence) |
|---|----------|--------|-------------------------------|
| 1 | Winner (90 minutes) | **Spain** | **36.5%** (vs Draw 29.6%, Argentina 33.9%) — outright incl. ET/pens: Spain 50.7% |
| 2 | Correct score (full game, incl. ET) | **1-0 Spain** | **15.0%** (next: 0-1 Argentina 14.3%, 2-1 Spain 10.0%) |
| 3 | First goalscorer | **Lionel Messi** | **14.6%** (next: Oyarzabal 11.8%, Yamal 9.0%) |
| 4 | Total yellow cards | **2** | **26.1%** (distribution mode; λ = 2.40) |
| 5 | Penalty in game (incl. ET) | **No** | **70.9%** (P(≥1 penalty) = 29.1%) |

**Score basis:** answer 2 is the score of the *entire game* — 90 minutes plus extra time whenever the 90 end level (a shootout decides the trophy but not the scoreline). At 90 minutes alone the modal scoreline is 1-1 (13.5%), but a drawn scoreline only *stands* if the sides also stay level through 30 more minutes; folding extra time in, the draw mass collapses (1-1 drops to 7.1%) while win scorelines absorb the broken-draw paths, and 1-0 Spain emerges as the modal full-game score (15.0%). Full-game top scores: 1-0 (15.0%), 0-1 (14.3%), 2-1 (10.0%), 1-2 (9.5%), 2-0 (7.5%), 1-1 (7.1%), 0-0 (5.5%).

These are probabilistic estimates from public data as of July 17, not guarantees, and not betting advice. The single most striking output: **Spain 50.7% vs Argentina 49.3% outright is the closest to a statistical coin flip a model can produce** — the answers above are modal picks from genuinely tight distributions.

---

## Phase 1 — Data gathering (three parallel research agents)

All figures were collected from live web sources on July 17, 2026 (Opta/ESPN/FIFA per-match xG family; full source URLs in `data.json`). Key cross-checked findings:

### Team form (last 9 matches each, chronological)

**Spain — W6 D1 L0 at the World Cup, 13 GF / 1 GA**

| Date | Opponent | Round | Score | xG | xGA | Poss% |
|------|----------|-------|-------|-----|-----|-------|
| Jun 4 | Iraq | Friendly | 1-1 | 1.42 | 0.21 | 66 |
| Jun 8 | Peru | Friendly | 3-1 | — | — | 62 |
| Jun 15 | Cape Verde | Group H | 0-0 | 2.29 | 0.30 | 74 |
| Jun 21 | Saudi Arabia | Group H | 4-0 | 2.30 | 0.14 | 63 |
| Jun 26 | Uruguay | Group H | 1-0 | 0.86 | 0.20 | 67 |
| Jul 2 | Austria | R32 | 3-0 | 2.84 | 0.32 | 59 |
| Jul 6 | Portugal | R16 | 1-0 | 1.77 | 0.60 | 57 |
| Jul 10 | Belgium | QF | 2-1 | 2.08 | 0.38 | 61 |
| Jul 14 | France | SF | 2-0 | 1.63 | 0.30 | 45 |

- **6 clean sheets in 7 — the first team ever to do it at a single World Cup.** Tournament xGA 0.31/game (joint-lowest at a WC since 1966). Held France to 0.3 xG in the semifinal.
- 37-match unbeaten run; 8 consecutive major-tournament knockout wins. Never trailed at any point this tournament.
- Opta possession average 66.0% — highest of any team at WC 2026.

**Argentina — W7 D0 L0 (2 via extra time), 19 GF / 7 GA**

| Date | Opponent | Round | Score | xG* | xGA* | Poss% |
|------|----------|-------|-------|-----|-----|-------|
| Jun 6 | Honduras | Friendly | 2-0 | 2.52 | 0.24 | 72 |
| Jun 9 | Iceland | Friendly | 3-0 | — | — | 63 |
| Jun 16 | Algeria | Group J | 3-0 | 1.26 | 0.32 | 48 |
| Jun 22 | Austria | Group J | 2-0 | 2.65 | 0.50 | 48 |
| Jun 27 | Jordan | Group J | 3-1 | 2.14 | 0.74 | 67 |
| Jul 3 | Cape Verde | R32 (AET) | 3-2 | 1.62 | 0.34 | 59 |
| Jul 7 | Egypt | R16 | 3-2 | 2.80 | 0.98 | 64 |
| Jul 11 | Switzerland | QF (AET) | 3-1 | 1.50 | 0.40 | 54 |
| Jul 15 | England | SF | 2-1 | 1.84 | 0.53 | 64 |

*AET matches normalized to per-90 (raw 120-min values ×0.75; raws in `data.json`).*

- Tournament-high attacking output (19 goals; xG sum 14.85 vs Spain's 13.77) but **conceded in 5 straight matches** (xGA trending up: 0.98 vs Egypt).
- **Extreme late-game profile: 12 of 19 goals after the 75th minute.** Came from behind to win twice (0-2 down vs Egypt; 0-1 at 85' vs England).
- Fatigue asymmetry: Argentina played 240 minutes of extra time across two knockout rounds; Spain played none, and had one extra rest day less — net fatigue burden still favors Spain.

### Referee — Slavko Vinčić

| Metric | Value | Basis |
|--------|-------|-------|
| Yellows/game, WC 2026 | 2.33 | 7Y (+1 VAR-review red) in 3 matches: BRA-MAR, JOR-ALG, MEX-ECU |
| Yellows/game, UCL 2025/26 | ~2.43 | card-shy in UEFA/FIFA competition |
| Yellows/game, career | 4.13 | inflated by card-heavy Slovenian domestic league — not used |
| Penalties/match, career | 0.27 | 88 pens in ~330 matches; **0 pens in his 3 WC 2026 matches** |

Big-match CV: 2024 UCL final, 2022 UEL final, Euro 2024 (including two Spain wins), and Argentina's 1-2 loss to Saudi Arabia at WC 2022 (he awarded Argentina an early penalty). Style: lets play flow, firm only when necessary.

### Discipline & availability

- Spain: 0.86 yellows/game, 0 reds, 11.3 fouls/game, 2 pens won / 0 conceded.
- Argentina: ~0.75 yellows/game, 0 reds, 11.6 fouls/game, **3 pens won (tournament high — but Messi missed 2 of them)** / 0 conceded.
- **No suspensions for either side** (yellows wiped after QF; no semifinal reds). Yamal (thigh, precautionary) and Porro trained individually Jul 16; both expected to start. Argentina fully fit; Paredes is the consensus card risk.

---

## Phase 2 — Statistical model (`model.py`, deterministic)

**Goal rates.** Each side's expected goals λ = ½ × (own recency-weighted xG per 90 + opponent's recency-weighted xGA per 90) × 0.90 final-damping (finals run cagier than tournament average). Recency half-life = 4 matches.

```
Spain attack 1.90 | Spain defense 0.33 | Argentina attack 1.99 | Argentina defense 0.54
→ λ_Spain = 1.099   λ_Argentina = 1.047
```

Argentina's slightly better attack is more than offset by Spain's historically elite defense — the 0.21 gap in defensive xGA is the decisive asymmetry in this fixture.

**Score matrix.** Independent Poisson over 0–8 goals each. Extra time modeled at ⅓ intensity ×1.05; shootout set at 45% Spain (Argentina won their last 3 major shootouts behind E. Martínez; sensitivity ±0.05 moves the outright number <1pp).

| Outcome | 90 minutes | Outright (ET + pens) |
|---------|-----------|----------------------|
| Spain | 36.5% | **50.7%** |
| Draw | 29.6% | — (shootout occurs 16.0%) |
| Argentina | 33.9% | 49.3% |

Top scorelines at 90': 1-1 (13.5%), 1-0 (12.9%), 0-1 (12.2%), 0-0 (11.7%), 2-1 (7.4%), 2-0 (7.1%). Full-game (adding ET goals whenever the 90 end level): 1-0 (15.0%), 0-1 (14.3%), 2-1 (10.0%), 1-2 (9.5%), 2-0 (7.5%), 1-1 (7.1%).

**Yellow cards.** λ_cards = (0.6 × referee prior 2.4 + 0.4 × combined team rate 1.61) × 1.15 final multiplier = **2.40** → Poisson mode **2** (26.1%); P(≤2) = 57%, P(3+) = 43%.

**Penalty.** λ_pen/90 = ½ × referee career rate (0.27) + ½ × observed rate in finalists' matches (0.357) = 0.31; scaled to the expected 98.9 minutes (P(ET) weighting) → λ = 0.344, **P(≥1 pen) = 29.1%**. Vinčić has awarded zero penalties this tournament, and neither finalist has conceded one.

**Sensitivity (robustness).** Across half-life 2–6 and damping 0.8–1.0: Spain stays the modal 90' winner in every scenario (35.4–37.5%); the modal score stays 1-1 except under heavy damping (0-0). Conclusions are not knife-edge artifacts of parameter choice.

---

## Phase 3 — Player analytics (first goalscorer)

P(player scores first) = P(their team scores first) × player's share of team goals. Team-first-goal split from competing Poisson processes: Spain first 45.2%, Argentina first 43.1%, no goal 11.7%.

Player shares blend tournament goal share, shot volume/xG, set-piece duties, and expected minutes (full derivation in `data.json`):

| Player | Team | P(first goal) | Basis |
|--------|------|---------------|-------|
| **Lionel Messi** | ARG | **14.6%** | 8 goals (Golden Boot leader), xG 5.26, 33 shots, 24 chances created (tournament high), takes FKs; scored first in 3 of Argentina's 7 matches |
| Mikel Oyarzabal | ESP | 11.8% | 5 goals (equals Spain single-WC record), penalty taker, 1.9 SoT/90 |
| Lamine Yamal | ESP | 9.0% | 1 goal but 23 shots (3rd-most) + 22 chances created — heavy xG underperformance implies upside |
| Julián Álvarez | ARG | 6.0% | Expected starting 9 |
| Dani Olmo | ESP | 4.5% | Starting 10, goalless so far |
| Lautaro Martínez | ARG | 4.3% | 3 goals but super-sub minutes |

Messi tops the table despite Argentina being slight first-goal underdogs because his 34% share of Argentina's goals is the largest single concentration of scoring probability on the pitch (Oyarzabal's is 26%). Caveat: Argentina's late-goal profile (12 of 19 after 75') slightly favors *any-time* over *first* scoring for their players; Spain scored first in all 6 matches in which they scored.

---

## Head-to-head context (low statistical weight)

14 prior meetings: 6-6-2. Only prior competitive meeting: 1966 World Cup group stage — this is their first competitive match in 60 years and first-ever World Cup knockout meeting, so H2H carries almost no predictive signal. (2018 friendly: Spain 6-1, Messi absent; 2026 Finalissima was cancelled.)

---

## Caveats & limitations

1. **Data channel:** the research environment's proxy blocked direct page fetches; all figures came via search-result extracts of the cited sources, cross-checked across outlets where possible. xG model families disagree by up to ~0.5/match on some games (documented in `data.json`); the Opta/ESPN family was used consistently.
2. **No opponent-quality adjustment:** xG/xGA are unadjusted for schedule strength; both sides played comparable knockout paths, limiting the bias.
3. **Independence assumption:** the Poisson model treats the two teams' goal counts as independent; a bivariate/Dixon-Coles correction would move low-score probabilities by ~1pp.
4. **Lineups are predictions** (Jul 15–17 reporting); confirmed team sheets land ~1 hour before kickoff. Yamal's thigh knock is rated precautionary but is real tail risk to Spain's attacking numbers.
5. Scorer shares are analyst-constructed from partial per-player data (per-player xG unavailable for most secondary scorers).

## Files

- `model.py` — deterministic Poisson engine (run: `python3 model.py --pretty`)
- `data.json` — every input figure with derivation notes and source URLs
- `dashboard.html` — interactive visualization of all model outputs
