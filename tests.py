import unittest
from leaderboard import Leaderboard

class TestLeaderboard(unittest.TestCase):

    def setUp(self) -> None:
        self.lb = Leaderboard()

    def test_add_score_new_player(self):
        self.lb.add_score("Alice", 50)
        self.assertEqual(self.lb.scores["Alice"], 50)

    def test_add_score_existing_player_accumulates(self):
        self.lb.add_score("Alice", 50)
        self.lb.add_score("Alice", 50)
        self.assertEqual(self.lb.scores['Alice'], 100)

    def test_top_basic(self):
        self.lb.add_score("Alice", 50)
        self.lb.add_score("Bob", 30)
        self.lb.add_score("Charlie", 40)

        top2 = self.lb.top(2)
        # Expect sorted by score desc
        self.assertEqual(top2[0], ("Alice", 50))
        self.assertEqual(top2[1], ("Charlie", 40))
    
    def test_top_with_k_greater_than_players(self):
        self.lb.add_score("Alice", 50)
        self.lb.add_score("Bob", 30)

        top10 = self.lb.top(10)
        self.assertEqual(len(top10), 2) # no crash, just fewer results

    def test_reset_player(self):
        self.lb.add_score("Alice", 50)
        self.lb.add_score("Bob", 30)

        self.lb.reset("Alice")
        self.assertNotIn("Alice", self.lb.scores)
        self.assertIn("Bob", self.lb.scores)

    def test_reset_non_existing_player_does_not_crash(self):
        # should not raise
        self.lb.reset("Ghost")
        # Still empty
        self.assertEqual(len(self.lb.scores), 0)

if __name__ == "__main__":
    unittest.main()

