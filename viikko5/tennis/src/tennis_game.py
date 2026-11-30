SCORE_NAMES = ("Love", "Fifteen", "Thirty", "Forty")


class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def won_point(self, player_name):
        if player_name == "player1":
            self.player1_score += 1
        else:
            self.player2_score += 1

    def get_score(self):
        if self.player1_score == self.player2_score:
            return self._score_tied()

        if self.player1_score >= 4 or self.player2_score >= 4:
            return self._end_score()

        return self._get_score()

    def _score_tied(self):
        if self.player1_score >= 3:
            return "Deuce"

        return f"{SCORE_NAMES[self.player1_score]}-All"

    def _end_score(self):
        score_difference = self.player1_score - self.player2_score

        if score_difference == 1:
            return "Advantage player1"

        if score_difference == -1:
            return "Advantage player2"

        if score_difference >= 2:
            return "Win for player1"

        return "Win for player2"

    def _get_score(self):
        first_score = SCORE_NAMES[self.player1_score]
        second_score = SCORE_NAMES[self.player2_score]

        return f"{first_score}-{second_score}"