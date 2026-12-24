"""Pure exploratory analysis adapted from the original cricket notebook.

All sample rows are deterministic, invented and unrelated to real historical results.
"""
from itertools import combinations

import pandas as pd

TEAMS = ("Demo Falcons", "Demo Tigers", "Demo Eagles", "Demo Lions")
GROUNDS = ("Demo Ground A", "Demo Ground B", "Demo Ground C")
SEASONS = (2091, 2092, 2093)


def sample_data():
    """Return fictional batting, match-result and delivery tables."""
    batting = []
    for index, team in enumerate(TEAMS):
        for player in range(1, 4):
            for innings in range(1, 4):
                runs = 12 + ((index * 23 + player * 11 + innings * 13) % 80)
                sixes = min(runs // 6, (index + player * 2 + innings) % 8)
                batting.append((f"{team} batter {player}", runs, sixes, team))
    matches = []
    deliveries = []
    for year_index, year in enumerate(SEASONS):
        for match_number, (left, right) in enumerate(combinations(TEAMS, 2), 1):
            winner = left if (match_number + year_index) % 2 else right
            ground = GROUNDS[(match_number + year_index) % len(GROUNDS)]
            date = pd.Timestamp(year=year, month=1, day=match_number)
            matches.append((left, right, winner, ground, date))
            # Twelve synthetic deliveries are only a small example, not a full match scorecard.
            for ball in range(12):
                runs = (0, 1, 1, 2, 4, 6)[(ball * (match_number + 1) + year_index) % 6]
                deliveries.append((year, match_number, runs))
    return (
        pd.DataFrame(batting, columns=["Player", "Runs", "6s", "Team"]),
        pd.DataFrame(matches, columns=["Team 1", "Team 2", "Winner", "Ground", "Match Date"]),
        pd.DataFrame(deliveries, columns=["psl_year", "match_number", "runs"]),
    )


def filter_matches(matches, grounds, teams):
    """Filter ground and team appearances, matching either side of the contest."""
    mask = matches["Ground"].isin(grounds) & (
        matches["Team 1"].isin(teams) | matches["Team 2"].isin(teams)
    )
    return matches.loc[mask].copy()


def match_summaries(matches):
    """Winner counts and both-side appearance totals from notebook cells 20–26."""
    victories = matches["Winner"].value_counts().sort_values(ascending=False)
    appearances = (
        matches["Team 1"].value_counts()
        .add(matches["Team 2"].value_counts(), fill_value=0)
        .astype(int)
        .sort_values(ascending=False)
    )
    winners = victories.rename_axis("Team").rename("Wins").to_frame()
    team_appearances = appearances.rename_axis("Team").rename("Appearances").to_frame()
    return winners, team_appearances


def batting_summaries(batting):
    """Original notebook group-by summaries for team runs and player sixes."""
    teams = batting.groupby("Team").agg(
        Records=("Player", "size"), Runs=("Runs", "sum"), Sixes=("6s", "sum")
    )
    players = batting.groupby("Player").agg(
        Records=("Team", "size"), Runs=("Runs", "sum"), Sixes=("6s", "sum")
    )
    return (
        teams.sort_values(["Runs", "Sixes"], ascending=False),
        players.sort_values(["Sixes", "Runs"], ascending=False),
    )


def run_pivot(deliveries):
    """Aggregate the synthetic deliveries by match number and season."""
    return deliveries.pivot_table(
        index="match_number", columns="psl_year", values="runs", aggfunc="sum"
    ).sort_index()
