package com.systemdr.quizdeck;

public final class Attempt {
    private final Card card;
    private final String given;
    private final boolean correct;

    public Attempt(Card card, String given) {
        if (card == null) throw new IllegalArgumentException("card required");
        this.card = card;
        this.given = given == null ? "" : given;
        this.correct = card.matches(this.given);
    }

    public Card card() { return card; }
    public String given() { return given; }
    public boolean correct() { return correct; }
}
