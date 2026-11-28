package com.systemdr.quizdeck;

import org.junit.jupiter.api.Test;
import java.util.List;
import static org.junit.jupiter.api.Assertions.*;

class QuestionBankTest {
    @Test
    void add_and_size() {
        QuestionBank bank = new QuestionBank();
        bank.add("q", "a");
        assertEquals(1, bank.size());
    }

    @Test
    void average_empty_is_zero() {
        assertEquals(0.0, QuestionBank.averageScore(List.of()));
    }

    @Test
    void average_and_highest() {
        assertEquals(80.0, QuestionBank.averageScore(List.of(70, 90)));
        assertEquals(90, QuestionBank.highest(List.of(70, 90)));
    }

    @Test
    void highest_rejects_empty() {
        assertThrows(IllegalArgumentException.class, () -> QuestionBank.highest(List.of()));
    }
}
