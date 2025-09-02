import unittest
import sys
import os

# Add the parent directory to the path so we can import the app
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.scraper import get_predictions

class TestScraper(unittest.TestCase):

    def test_get_predictions_classic(self):
        """
        Test that get_predictions returns the correct data for classic bet type.
        """
        predictions = get_predictions('Ligue 1', bet_type='classic')
        self.assertIsInstance(predictions, list)
        self.assertGreater(len(predictions), 0)
        for p in predictions:
            self.assertIn('team1', p)
            self.assertIn('team2', p)
            self.assertIn('odd1', p)
            self.assertIn('oddN', p)
            self.assertIn('odd2', p)

    def test_get_predictions_goal_nogoal(self):
        """
        Test that get_predictions returns the correct data for goal/no goal bet type.
        """
        predictions = get_predictions('Premier League', bet_type='goal_nogoal')
        self.assertIsInstance(predictions, list)
        self.assertGreater(len(predictions), 0)
        for p in predictions:
            self.assertIn('team1', p)
            self.assertIn('team2', p)
            self.assertIn('odd1', p)
            self.assertIn('odd2', p)
            self.assertNotIn('oddN', p)
            self.assertIn('odd1_label', p)
            self.assertIn('odd2_label', p)

    def test_get_predictions_over_under(self):
        """
        Test that get_predictions returns the correct data for over/under bet type.
        """
        predictions = get_predictions('Serie A', bet_type='over_under')
        self.assertIsInstance(predictions, list)
        self.assertGreater(len(predictions), 0)
        for p in predictions:
            self.assertIn('team1', p)
            self.assertIn('team2', p)
            self.assertIn('odd1', p)
            self.assertIn('odd2', p)
            self.assertNotIn('oddN', p)
            self.assertIn('odd1_label', p)
            self.assertIn('odd2_label', p)

    def test_get_predictions_invalid_league(self):
        """
        Test that get_predictions returns an empty list for an invalid league.
        """
        predictions = get_predictions('Invalid League')
        self.assertIsInstance(predictions, list)
        self.assertEqual(len(predictions), 0)

if __name__ == '__main__':
    unittest.main()
