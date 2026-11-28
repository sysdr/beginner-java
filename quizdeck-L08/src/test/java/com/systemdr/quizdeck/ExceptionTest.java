package com.systemdr.quizdeck;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class ExceptionTest {
    @Test
    void empty_deck_throws() {
        DeckService deck = new DeckService();
        assertThrows(EmptyDeckException.class, deck::cards);
    }

    @Test
    void menu_validation() {
        assertEquals(2, DeckService.parseMenuChoice("2"));
        assertThrows(QuizDeckException.class, () -> DeckService.parseMenuChoice("x"));
        assertThrows(QuizDeckException.class, () -> DeckService.parseMenuChoice("9"));
    }
}
