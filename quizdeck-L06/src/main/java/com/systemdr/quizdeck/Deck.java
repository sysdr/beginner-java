package com.systemdr.quizdeck;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public final class Deck {
    private final String name;
    private final List<Card> cards = new ArrayList<>();

    public Deck(String name) {
        if (name == null || name.isBlank()) throw new IllegalArgumentException("name required");
        this.name = name.trim();
    }

    public String name() { return name; }

    public void add(Card card) {
        if (card == null) throw new IllegalArgumentException("card required");
        cards.add(card);
    }

    public int size() { return cards.size(); }

    public List<Card> cards() {
        return Collections.unmodifiableList(cards);
    }
}
