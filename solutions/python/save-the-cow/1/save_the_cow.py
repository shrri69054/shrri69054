from enum import Enum


class GameStatus(Enum):
    ONGOING = "ongoing"
    WIN = "win"
    LOSE = "lose"


class GameOverError(ValueError):
    """Raised when a player guesses after the game has ended."""


class SaveTheCow:
    def __init__(self, word):
        self.word = word
        self.guessed = set()
        self.remaining_guesses = 9
        self.status = GameStatus.ONGOING

    def guess(self, char):
        if self.status != GameStatus.ONGOING:
            raise GameOverError("The game has already ended.")

        # repeating a letter counts as a wrong guess
        wrong = char in self.guessed or char not in self.word
        self.guessed.add(char)

        if set(self.word) <= self.guessed:
            self.status = GameStatus.WIN
        elif wrong:
            if self.remaining_guesses == 0:
                self.status = GameStatus.LOSE
            else:
                self.remaining_guesses -= 1

    def get_masked_word(self):
        return "".join(c if c in self.guessed else "_" for c in self.word)

    def get_status(self):
        return self.status