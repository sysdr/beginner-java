package com.systemdr.quizdeck;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;
import java.nio.file.Path;
import java.util.List;
import static org.junit.jupiter.api.Assertions.*;

class CapstoneTest {
    @TempDir Path temp;

    @Test
    void repository_round_trip() throws Exception {
        CardRepository repo = new CardRepository(temp.resolve("deck.csv"));
        List<Askable> seed = repo.loadOrSeed();
        assertFalse(seed.isEmpty());
        List<Askable> again = new CardRepository(temp.resolve("deck.csv")).load();
        assertEquals(seed.size(), again.size());
    }

    @Test
    void score_history_appends() throws Exception {
        ScoreHistory history = new ScoreHistory(temp.resolve("scores.csv"));
        history.append(80);
        history.append(90);
        assertEquals(List.of(80, 90), history.readPercents());
        assertEquals(85.0, QuizService.average(history.readPercents()));
    }

    @Test
    void short_answer_check() {
        assertTrue(new ShortAnswerCard("q", "extends").check(" Extends "));
    }
}
