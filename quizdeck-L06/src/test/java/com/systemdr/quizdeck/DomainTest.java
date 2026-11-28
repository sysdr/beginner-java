package com.systemdr.quizdeck;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class DomainTest {
    @Test
    void card_matches_ignores_case() {
        Card card = new Card("Capital of Java island lore?", "Jakarta");
        assertTrue(card.matches(" jakarta "));
        assertFalse(card.matches("Bandung"));
    }

    @Test
    void deck_is_encapsulated() {
        Deck deck = new Deck("Demo");
        deck.add(new Card("q", "a"));
        assertEquals(1, deck.size());
        assertThrows(UnsupportedOperationException.class, () -> deck.cards().add(new Card("x", "y")));
    }

    @Test
    void attempt_records_result() {
        Attempt ok = new Attempt(new Card("q", "yes"), "YES");
        assertTrue(ok.correct());
    }
}
