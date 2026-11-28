package com.systemdr.quizdeck;

import java.util.ArrayList;
import java.util.List;

public final class DeckService {
    private final List<Askable> cards = new ArrayList<>();

    public void add(Askable card) {
        if (card == null) throw new QuizDeckException("card required");
        cards.add(card);
    }

    public void requireNotEmpty() {
        if (cards.isEmpty()) throw new EmptyDeckException();
    }

    public List<Askable> cards() {
        requireNotEmpty();
        return List.copyOf(cards);
    }

    public static int parseMenuChoice(String raw) {
        if (raw == null || raw.isBlank()) throw new QuizDeckException("Choose a menu option");
        try {
            int value = Integer.parseInt(raw.trim());
            if (value < 1 || value > 3) throw new QuizDeckException("Menu options are 1-3");
            return value;
        } catch (NumberFormatException ex) {
            throw new QuizDeckException("Menu choice must be a number");
        }
    }
}
