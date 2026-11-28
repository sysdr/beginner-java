package com.systemdr.quizdeck;

import org.junit.jupiter.api.Test;
import java.util.List;
import static org.junit.jupiter.api.Assertions.*;

class ScoreAndDrillTest {
    @Test
    void percent_roundsNearest() {
        assertEquals(67, ScoreCalculator.percent(2, 3));
        assertEquals(100, ScoreCalculator.percent(3, 3));
    }

    @Test
    void percent_rejectsBadTotal() {
        assertThrows(IllegalArgumentException.class, () -> ScoreCalculator.percent(0, 0));
    }

    @Test
    void label_thresholds() {
        assertEquals("Excellent", ScoreCalculator.label(95));
        assertEquals("Solid", ScoreCalculator.label(70));
        assertEquals("Keep practicing", ScoreCalculator.label(50));
        assertEquals("Review fundamentals", ScoreCalculator.label(10));
    }

    @Test
    void countCorrect_ignoresCaseAndSpaces() {
        var qs = List.of(new DrillEngine.Question("q", "Java"));
        assertEquals(1, DrillEngine.countCorrect(qs, List.of(" java ")));
    }
}
