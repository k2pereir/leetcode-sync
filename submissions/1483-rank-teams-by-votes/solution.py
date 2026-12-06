class Solution:
    def rankTeams(self, votes: list[str]) -> str:
        scores = []
        n = len(votes[0])
        scores = {char: [0] * n for char in votes[0]}

        for vote in votes:
            for rank, char in enumerate(vote):
                scores[char][rank] += 1
        
        sorted_teams = sorted(votes[0], key=lambda char: ([-c for c in scores[char]], char))
        return "".join(sorted_teams)
