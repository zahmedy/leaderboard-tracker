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

