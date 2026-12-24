"""Verify the public dashboard with fictional data and actual Streamlit execution."""
import unittest
from pathlib import Path

import pandas as pd
from streamlit.testing.v1 import AppTest

from public_demo.analysis import (
    GROUNDS,
    SEASONS,
    TEAMS,
    batting_summaries,
    filter_matches,
    match_summaries,
    run_pivot,
    sample_data,
)

ROOT = Path(__file__).resolve().parents[1]


class SampleDataTests(unittest.TestCase):
    def setUp(self):
        self.batting, self.matches, self.deliveries = sample_data()

    def test_fixtures_are_invented_and_deterministic(self):
        self.assertEqual(self.batting.shape, (36, 4))
        self.assertEqual(self.matches.shape, (18, 5))
        self.assertEqual(self.deliveries.shape, (216, 3))
        for first, second in zip(
            (self.batting, self.matches, self.deliveries), sample_data(), strict=True
        ):
            pd.testing.assert_frame_equal(first, second)
        self.assertTrue(self.batting["Player"].str.startswith("Demo ").all())
        self.assertTrue(self.matches["Ground"].str.startswith("Demo ").all())
        self.assertTrue(set(self.deliveries["psl_year"]) == set(SEASONS))
        self.assertTrue(((self.matches["Winner"] == self.matches["Team 1"]) |
                         (self.matches["Winner"] == self.matches["Team 2"])).all())

    def test_match_counts_match_original_notebook_operations(self):
        victories, appearances = match_summaries(self.matches)
        self.assertEqual(victories["Wins"].sum(), len(self.matches))
        self.assertEqual(appearances["Appearances"].sum(), 2 * len(self.matches))
        team = TEAMS[0]
        sample = self.matches[
            (self.matches["Team 1"] == team) | (self.matches["Team 2"] == team)
        ]
        self.assertEqual(appearances.loc[team, "Appearances"], len(sample))
        self.assertEqual(victories.loc[team, "Wins"], len(sample[sample["Winner"] == team]))

    def test_filter_includes_both_teams(self):
        filtered = filter_matches(self.matches, GROUNDS, [TEAMS[0]])
        self.assertEqual(len(filtered), 9)
        self.assertTrue(((filtered["Team 1"] == TEAMS[0]) |
                         (filtered["Team 2"] == TEAMS[0])).all())
        filtered = filter_matches(self.matches, [GROUNDS[0]], [TEAMS[-1]])
        self.assertTrue((filtered["Ground"] == GROUNDS[0]).all())
        self.assertTrue(((filtered["Team 1"] == TEAMS[-1]) |
                         (filtered["Team 2"] == TEAMS[-1])).all())
        self.assertTrue(filter_matches(self.matches, [], TEAMS).empty)

    def test_batting_grouped_totals(self):
        teams, players = batting_summaries(self.batting)
        self.assertEqual(teams["Records"].sum(), len(self.batting))
        self.assertEqual(teams["Runs"].sum(), self.batting["Runs"].sum())
        self.assertEqual(players["Sixes"].sum(), self.batting["6s"].sum())
        self.assertTrue(players["Sixes"].is_monotonic_decreasing)
        player = self.batting.iloc[0]["Player"]
        self.assertEqual(
            players.loc[player, "Sixes"],
            self.batting.loc[self.batting["Player"] == player, "6s"].sum(),
        )

    def test_pivot_sums_selected_deliveries(self):
        pivot = run_pivot(self.deliveries)
        self.assertEqual(pivot.shape, (6, 3))
        self.assertEqual(pivot.sum().sum(), self.deliveries["runs"].sum())
        selected = self.deliveries[
            (self.deliveries["psl_year"] == SEASONS[0]) &
            (self.deliveries["match_number"] == 1)
        ]
        self.assertEqual(pivot.loc[1, SEASONS[0]], selected["runs"].sum())


class DashboardTests(unittest.TestCase):
    def app(self):
        app = AppTest.from_file(str(ROOT / "public_demo" / "app.py")).run()
        self.assertFalse(app.exception)
        self.assertIn("Fictional sample data only", app.warning[0].value)
        self.assertEqual(len(app.get("file_uploader")), 0)
        return app

    def test_match_results_filter_changes_actual_rows(self):
        app = self.app()
        app.multiselect[1].set_value([TEAMS[0]]).run()
        self.assertFalse(app.exception)
        self.assertEqual(app.metric[-1].value, "9")
        self.assertEqual(len(app.dataframe[-1].value), 9)
        app.multiselect[0].set_value([]).run()
        self.assertFalse(app.exception)
        self.assertEqual(app.metric[-1].value, "0")
        self.assertIn("No matching fictional matches", app.info[0].value)

    def test_batting_filters(self):
        app = self.app()
        app.radio[0].set_value("Batting records").run()
        self.assertFalse(app.exception)
        app.multiselect[0].set_value([TEAMS[1]]).run()
        self.assertFalse(app.exception)
        self.assertEqual(app.metric[-1].value, "9")
        self.assertEqual(len(app.dataframe[1].value), 3)
        app.multiselect[0].set_value([]).run()
        self.assertFalse(app.exception)
        self.assertEqual(app.metric[-1].value, "0")

    def test_season_and_match_pivot_filters(self):
        app = self.app()
        app.radio[0].set_value("Season / match pivot").run()
        self.assertFalse(app.exception)
        app.multiselect[0].set_value([SEASONS[1]]).run()
        app.multiselect[1].set_value([2, 3]).run()
        self.assertFalse(app.exception)
        self.assertEqual(app.metric[-1].value, "24")
        self.assertEqual(app.dataframe[0].value.shape, (2, 1))
        self.assertEqual(list(app.dataframe[0].value.columns), [str(SEASONS[1])])
        app.multiselect[1].set_value([]).run()
        self.assertFalse(app.exception)
        self.assertEqual(app.metric[-1].value, "0")

    def test_inspection_can_switch_dataset(self):
        app = self.app()
        app.radio[0].set_value("Data inspection").run()
        self.assertFalse(app.exception)
        app.selectbox[0].set_value("Delivery samples").run()
        self.assertFalse(app.exception)
        self.assertIn("216 rows", " ".join(x.value for x in app.markdown))
        self.assertEqual(len(app.dataframe[1].value), 7)
        self.assertEqual(len(app.dataframe[2].value), 7)


if __name__ == "__main__":
    unittest.main()
