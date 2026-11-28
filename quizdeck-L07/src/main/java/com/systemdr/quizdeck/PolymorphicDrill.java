package com.systemdr.quizdeck;

import java.util.ArrayList;
import java.util.List;

public final class PolymorphicDrill {
    private final List<Askable> cards = new ArrayList<>();

    public void add(Askable card) {
        if (card == null) throw new IllegalArgumentException("card");
        cards.add(card);
    }

    public int size() { return cards.size(); }

    public List<Askable> cards() { return List.copyOf(cards); }

    public int grade(List<String> answers) {
        if (answers == null || answers.size() != cards.size()) {
            throw new IllegalArgumentException("answer count mismatch");
        }
        int correct = 0;
        for (int i = 0; i < cards.size(); i++) {
            if (cards.get(i).check(answers.get(i))) correct++;
        }
        return correct;
    }
}
