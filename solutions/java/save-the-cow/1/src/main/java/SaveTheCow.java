import io.reactivex.rxjava3.core.Observable;

import java.util.HashSet;
import java.util.Set;

public class SaveTheCow {

    Observable<State> play(String word, Observable<Character> guesses) {
        return Observable.defer(() -> {
            Set<Character> guessed = new HashSet<>();
            State initial = new State(mask(word, guessed), Outcome.ONGOING, 9);

            return guesses.scan(initial, (state, letter) -> next(word, guessed, state, letter));
        });
    }

    private State next(String word, Set<Character> guessed, State state, char letter) {
        if (state.outcome() != Outcome.ONGOING) {
            String result = state.outcome() == Outcome.WIN ? "won" : "lost";
            throw new GameAlreadyFinishedException("cannot guess after the game is " + result);
        }

        boolean isNew = guessed.add(letter);
        boolean wrong = !isNew || word.indexOf(letter) < 0;

        String masked = mask(word, guessed);
        int remaining = state.wrongGuessesRemaining();

        if (masked.equals(word)) {
            return new State(masked, Outcome.WIN, remaining);
        }
        if (!wrong) {
            return new State(masked, Outcome.ONGOING, remaining);
        }
        if (remaining == 0) {
            return new State(masked, Outcome.LOSS, 0);
        }
        return new State(masked, Outcome.ONGOING, remaining - 1);
    }

    private String mask(String word, Set<Character> guessed) {
        StringBuilder masked = new StringBuilder();

        for (char c : word.toCharArray()) {
            masked.append(guessed.contains(c) ? c : '_');
        }
        return masked.toString();
    }
}