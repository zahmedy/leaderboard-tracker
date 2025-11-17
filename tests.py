import unittest
from leaderboard import Leaderboard, MultiGameLeaderboard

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


class TestMultiGameLeaderboard(unittest.TestCase):
    def setUp(self):
        self.mlb = MultiGameLeaderboard()

    def test_add_score_separate_games(self):
        self.mlb.add_score("chess", "Alice", 50)
        self.mlb.add_score("poker", "Alice", 100)

        chess_top = self.mlb.top("chess", 1)
        poker_top = self.mlb.top("poker", 1)

        self.assertEqual(chess_top[0], ("Alice", 50))
        self.assertEqual(poker_top[0], ("Alice", 100))

    def test_same_player_different_games(self):
        self.mlb.add_score("chess", "Alice", 50)
        self.mlb.add_score("chess", "Bob", 40)
        self.mlb.add_score("poker", "Alice", 10)

        chess_top = self.mlb.top("chess", 2)
        poker_top = self.mlb.top("poker", 1)

        self.assertEqual(chess_top[0], ("Alice", 50))
        self.assertEqual(poker_top[0], ("Alice", 10))

    def test_reset_only_affects_one_game(self):
        self.mlb.add_score("chess", "Alice", 50)
        self.mlb.add_score("poker", "Alice", 80)

        self.mlb.reset("chess", "Alice")

        chess_top = self.mlb.top("chess", 1)
        poker_top = self.mlb.top("poker", 1)

        # chess: Alice removed → leaderboard may be empty
        self.assertEqual(len(chess_top), 0)
        # poker: Alice still there
        self.assertEqual(poker_top[0], ("Alice", 80))

    def test_reset_game_clears_entire_game(self):
        self.mlb.add_score("chess", "Alice", 50)
        self.mlb.add_score("chess", "Bob", 40)

        self.mlb.reset_game("chess")

        chess_top = self.mlb.top("chess", 3)
        self.assertEqual(len(chess_top), 0)


if __name__ == "__main__":
    unittest.main()

