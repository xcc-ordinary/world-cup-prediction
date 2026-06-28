#!/usr/bin/env python3
"""
ELO-based win probability calculator for international football.

Usage:
    python elo_calculator.py <elo_a> <elo_b>           # Single match probability
    python elo_calculator.py <elo_a> <elo_b> --detail  # Full breakdown

Based on the standard ELO formula adapted for international football.
Default K-factor and home advantage calibrated for World Cup / neutral venue.
"""

import sys, json


def elo_win_probability(elo_a: float, elo_b: float, home_advantage: float = 0) -> float:
    """
    Calculate probability that team A beats team B in 90 minutes.

    Args:
        elo_a: ELO rating of team A
        elo_b: ELO rating of team B
        home_advantage: ELO points added to team A for home advantage (default 0 for neutral venue).
                        Typical values: +100 for strong home, +50 for slight home, 0 for neutral.

    Returns:
        Probability of team A winning (0.0 - 1.0)
    """
    adjusted_a = elo_a + home_advantage
    return 1.0 / (1.0 + 10.0 ** ((elo_b - adjusted_a) / 400.0))


def draw_probability(win_prob_a: float, win_prob_b: float) -> float:
    """Estimate draw probability from the two win probabilities."""
    # Draw is more likely when teams are evenly matched
    p_diff = abs(win_prob_a - win_prob_b)
    # Empirical: draw probability peaks at ~26% when teams are equal
    max_draw = 0.26
    min_draw = 0.08
    return max(min_draw, max_draw - p_diff * 0.4)


def fifa_to_elo(fifa_rank: int) -> float:
    """Approximate ELO rating from FIFA ranking (rough calibration)."""
    # Top team ~2150, rank 50 ~1700, rank 100 ~1400
    if fifa_rank <= 1:
        return 2150
    return max(800, 2150 - (fifa_rank - 1) * 9.5)


def ranking_to_win_prob(rank_a: int, rank_b: int) -> float:
    """Quick win probability from FIFA rankings alone."""
    elo_a = fifa_to_elo(rank_a)
    elo_b = fifa_to_elo(rank_b)
    return elo_win_probability(elo_a, elo_b)


def match_prediction(elo_a: float, elo_b: float, home_advantage: float = 0) -> dict:
    """Full match prediction with win/draw/loss probabilities."""
    p_win = elo_win_probability(elo_a, elo_b, home_advantage)
    p_loss = elo_win_probability(elo_b, elo_a, -home_advantage)
    p_draw = draw_probability(p_win, p_loss)

    # Normalize to ensure they sum to 1.0
    total = p_win + p_draw + p_loss
    p_win /= total
    p_draw /= total
    p_loss /= total

    return {
        "win": round(p_win, 4),
        "draw": round(p_draw, 4),
        "loss": round(p_loss, 4),
        "elo_diff": round(elo_a - elo_b, 1),
    }


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python elo_calculator.py <elo_a> <elo_b> [--detail]")
        print("   or: python elo_calculator.py --rank <rank_a> <rank_b>")
        sys.exit(1)

    if sys.argv[1] == "--rank":
        rank_a, rank_b = int(sys.argv[2]), int(sys.argv[3])
        elo_a, elo_b = fifa_to_elo(rank_a), fifa_to_elo(rank_b)
        print(f"FIFA Rank {rank_a} → ELO ~{elo_a:.0f}")
        print(f"FIFA Rank {rank_b} → ELO ~{elo_b:.0f}")
    else:
        elo_a, elo_b = float(sys.argv[1]), float(sys.argv[2])

    pred = match_prediction(elo_a, elo_b)

    if "--detail" in sys.argv:
        print(f"ELO Diff: {pred['elo_diff']:+.1f}")
        print(f"Win:  {pred['win']:.1%}")
        print(f"Draw: {pred['draw']:.1%}")
        print(f"Loss: {pred['loss']:.1%}")
        print(f"Favorite: {'Team A' if pred['elo_diff'] > 0 else 'Team B' if pred['elo_diff'] < 0 else 'Even'}")
    else:
        print(json.dumps(pred, indent=2))
