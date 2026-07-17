#!/usr/bin/env python3
"""Poisson-based match model for the 2026 World Cup Final: Spain vs Argentina.

Reads gathered research data from data.json (same directory) and prints a
results JSON with probabilities for: match outcome (90' and outright),
exact-score matrix, first goalscorer, total yellow cards, and penalty
incidence. Deterministic — no sampling, pure closed-form Poisson math.

Usage: python3 model.py [--pretty]
"""

import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).parent
MAX_GOALS = 8  # truncation for the score matrix; P(>8 goals per side) ~ 0

# --- model constants (documented assumptions, not fitted) -------------------
RECENCY_HALF_LIFE = 4.0    # matches; weight = 0.5 ** (age / half_life)
FINAL_DAMPING = 0.90       # finals are cagier than average: ~10% fewer goals
                           # (WC knockout finals historically under-shoot xG)
ET_RATE_FACTOR = 1.05      # per-minute scoring intensity in ET (tired legs but
                           # openness / must-win pressure roughly cancel out)
CARDS_REF_WEIGHT = 0.6     # blend: referee tendency vs teams' card rates
CARDS_FINAL_MULT = 1.15    # high-stakes multiplier on total cards
PEN_MINUTES_90 = 90.0
PEN_MINUTES_ET = 30.0


def poisson_pmf(lam: float, k: int) -> float:
    return math.exp(-lam) * lam ** k / math.factorial(k)


def recency_weighted(values, half_life=RECENCY_HALF_LIFE):
    """values: list ordered oldest -> newest; None entries are skipped."""
    num = den = 0.0
    n = len(values)
    for i, v in enumerate(values):
        if v is None:
            continue
        age = n - 1 - i  # newest match has age 0
        w = 0.5 ** (age / half_life)
        num += w * v
        den += w
    if den == 0:
        raise ValueError("no usable values")
    return num / den


def team_lambdas(data):
    """Expected goals for each side: blend of own attack (xG created) and
    opponent defense (xGA conceded), recency-weighted, damped for a final."""
    sp = data["spain"]["matches"]
    ar = data["argentina"]["matches"]
    sp_att = recency_weighted([m.get("xg") for m in sp])
    sp_def = recency_weighted([m.get("xga") for m in sp])
    ar_att = recency_weighted([m.get("xg") for m in ar])
    ar_def = recency_weighted([m.get("xga") for m in ar])
    lam_sp = 0.5 * (sp_att + ar_def) * FINAL_DAMPING
    lam_ar = 0.5 * (ar_att + sp_def) * FINAL_DAMPING
    return lam_sp, lam_ar, dict(spain_attack=sp_att, spain_defense=sp_def,
                                argentina_attack=ar_att, argentina_defense=ar_def)


def score_matrix(lam_a: float, lam_b: float):
    return [[poisson_pmf(lam_a, i) * poisson_pmf(lam_b, j)
             for j in range(MAX_GOALS + 1)] for i in range(MAX_GOALS + 1)]


def outcome_probs(matrix):
    win = sum(matrix[i][j] for i in range(MAX_GOALS + 1)
              for j in range(MAX_GOALS + 1) if i > j)
    draw = sum(matrix[i][i] for i in range(MAX_GOALS + 1))
    loss = sum(matrix[i][j] for i in range(MAX_GOALS + 1)
               for j in range(MAX_GOALS + 1) if i < j)
    return win, draw, loss


def outright_probs(lam_sp, lam_ar, pen_shootout_sp):
    """Winner including extra time and penalty shootout."""
    m90 = score_matrix(lam_sp, lam_ar)
    w90, d90, l90 = outcome_probs(m90)
    # extra time: 30 minutes at scaled intensity
    et_sp = lam_sp * (PEN_MINUTES_ET / PEN_MINUTES_90) * ET_RATE_FACTOR
    et_ar = lam_ar * (PEN_MINUTES_ET / PEN_MINUTES_90) * ET_RATE_FACTOR
    met = score_matrix(et_sp, et_ar)
    wet, det, let = outcome_probs(met)
    p_sp = w90 + d90 * (wet + det * pen_shootout_sp)
    p_ar = l90 + d90 * (let + det * (1 - pen_shootout_sp))
    return dict(
        spain_90=w90, draw_90=d90, argentina_90=l90,
        spain_et=wet, draw_et=det, argentina_et=let,
        spain_outright=p_sp, argentina_outright=p_ar,
        p_shootout=d90 * det,
        lambdas_et=(et_sp, et_ar),
    )


def final_score_dist(lam_sp, lam_ar):
    """Distribution of the FULL-GAME score (90' + extra time when level).
    A non-draw 90' score stands; a 90' draw (k,k) plays 30 more minutes and
    the ET goals are added. A game still level after 120' keeps that score
    (the shootout decides the trophy but not the scoreline)."""
    m90 = score_matrix(lam_sp, lam_ar)
    et_sp = lam_sp * (PEN_MINUTES_ET / PEN_MINUTES_90) * ET_RATE_FACTOR
    et_ar = lam_ar * (PEN_MINUTES_ET / PEN_MINUTES_90) * ET_RATE_FACTOR
    met = score_matrix(et_sp, et_ar)
    final = [[0.0] * (MAX_GOALS + 1) for _ in range(MAX_GOALS + 1)]
    for i in range(MAX_GOALS + 1):
        for j in range(MAX_GOALS + 1):
            if i != j:
                final[i][j] += m90[i][j]
    for k in range(MAX_GOALS + 1):
        for di in range(MAX_GOALS + 1 - k):
            for dj in range(MAX_GOALS + 1 - k):
                final[k + di][k + dj] += m90[k][k] * met[di][dj]
    return final


def most_likely_score(matrix):
    best, bi, bj = -1.0, 0, 0
    for i in range(MAX_GOALS + 1):
        for j in range(MAX_GOALS + 1):
            if matrix[i][j] > best:
                best, bi, bj = matrix[i][j], i, j
    return bi, bj, best


def top_scores(matrix, n=8):
    cells = [(matrix[i][j], i, j) for i in range(MAX_GOALS + 1)
             for j in range(MAX_GOALS + 1)]
    cells.sort(reverse=True)
    return [dict(score=f"{i}-{j}", p=p) for p, i, j in cells[:n]]


def first_scorer_probs(data, lam_sp, lam_ar):
    """P(player scores first) = P(their team scores first) x player share of
    team goals. Team-first-goal split in competing Poisson processes is
    lam_team / lam_total, conditioned on at least one goal in the match
    (90' basis; ET only redistributes mass slightly and identically)."""
    lam_total = lam_sp + lam_ar
    p_any_goal = 1 - math.exp(-lam_total)
    p_sp_first = (lam_sp / lam_total) * p_any_goal
    p_ar_first = (lam_ar / lam_total) * p_any_goal

    out = []
    for team, p_team_first in (("spain", p_sp_first), ("argentina", p_ar_first)):
        players = data[team]["scorer_shares"]  # {name: share of team goals}
        total_share = sum(players.values())
        for name, share in players.items():
            out.append(dict(player=name, team=team,
                            p_first=p_team_first * share / total_share))
    out.sort(key=lambda r: -r["p_first"])
    return out, dict(no_goal=1 - p_any_goal, spain_first=p_sp_first,
                     argentina_first=p_ar_first)


def cards_model(data):
    ref = data["referee"]
    disc = data["discipline"]
    team_rate = disc["spain"]["yellows_per_game"] + disc["argentina"]["yellows_per_game"]
    lam = (CARDS_REF_WEIGHT * ref["avg_yellows_per_match"]
           + (1 - CARDS_REF_WEIGHT) * team_rate) * CARDS_FINAL_MULT
    dist = [poisson_pmf(lam, k) for k in range(13)]
    mode = max(range(13), key=lambda k: dist[k])
    return dict(lam=lam, mode=mode, dist=dist,
                p_over_underlying=1 - sum(dist[:mode]))


def penalty_model(data, p_et):
    ref_rate = data["referee"]["penalties_per_match"]      # pens/90 by referee
    team_rate = data["discipline"]["pen_events_per_match"]  # combined pens won per match, both finalists
    lam90 = 0.5 * ref_rate + 0.5 * team_rate
    exp_minutes = PEN_MINUTES_90 + p_et * PEN_MINUTES_ET
    lam = lam90 * exp_minutes / PEN_MINUTES_90
    return dict(lam=lam, p_penalty=1 - math.exp(-lam), expected_minutes=exp_minutes)


def main():
    data = json.loads((HERE / "data.json").read_text())

    lam_sp, lam_ar, strengths = team_lambdas(data)
    m90 = score_matrix(lam_sp, lam_ar)
    outright = outright_probs(lam_sp, lam_ar,
                              data.get("pen_shootout_spain_winrate", 0.5))
    si, sj, sp_ = most_likely_score(m90)
    mfull = final_score_dist(lam_sp, lam_ar)
    fi, fj, fp = most_likely_score(mfull)
    scorers, first_meta = first_scorer_probs(data, lam_sp, lam_ar)
    cards = cards_model(data)
    p_et = outright["draw_90"]
    pens = penalty_model(data, p_et)

    results = dict(
        lambdas=dict(spain=lam_sp, argentina=lam_ar, **strengths),
        outcome=outright,
        most_likely_score_90=dict(score=f"{si}-{sj}", p=sp_),
        most_likely_score_full_game=dict(score=f"{fi}-{fj}", p=fp),
        top_scores_90=top_scores(m90),
        top_scores_full_game=top_scores(mfull),
        score_matrix=[row[:7] for row in m90[:7]],
        first_scorer=dict(table=scorers[:14], **first_meta),
        yellow_cards=cards,
        penalty=pens,
    )
    indent = 2 if "--pretty" in sys.argv else None
    print(json.dumps(results, indent=indent))


if __name__ == "__main__":
    main()
