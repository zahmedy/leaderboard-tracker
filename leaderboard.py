import heapq

class Leaderboard:
    def __init__(self) -> None:
        # Dictionary: player -> score
        self.scores = {}

    def add_score(self, player: str, score: int):
        """Add score to a player (new or existing)"""
        if player in self.scores:
            self.scores[player] += score
        else:
            self.scores[player] = score

    
    def top(self, k: int):
        """Return the top k players as a list of (player, score) tuples"""
        # # Convert dict to list of (player, score)
        # items = list(self.scores.items())
        # # Sort by score descending
        # items.sort(key=lambda x: x[1], reverse=True)
        
        # faster top k 
        return heapq.nlargest(k, self.scores.items(), key=lambda x: x[1])

    def reset(self, player: str) -> None:
        """Remove player from leaderboard (or reset score)"""
        if player in self.scores:
            del self.scores[player]

class MultiGameLeaderboard:
    def __init__(self) -> None:
        # game_id -> leaderboard instance
        self.games = {}

    def _get_game_board(self, game_id):
        """Return the Leaderboard for a game, creating it if needed"""
        if game_id not in self.games:
            self.games[game_id] = Leaderboard()
        return self.games[game_id]
    
    def add_score(self, game_id: str, player: str, score: int):
        board = self.games[game_id]
        board.add_score(player, score)

    def top(self, game_id: str, k: int):
        board = self._get_game_board(game_id)
        return board.top(k)
    
    def reset(self, game_id: str, player: str):
        board = self._get_game_board(game_id)
        board.reset(player)

    def reset_game(self, game_id: str):
        if game_id in self.games:
            del self.games[game_id]

    