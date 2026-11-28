package com.systemdr.quizdeck;

import java.util.Objects;

public final class Card {
    private final String prompt;
    private final String answer;

    public Card(String prompt, String answer) {
        if (prompt == null || prompt.isBlank()) throw new IllegalArgumentException("prompt required");
        if (answer == null || answer.isBlank()) throw new IllegalArgumentException("answer required");
        this.prompt = prompt.trim();
        this.answer = answer.trim();
    }

    public String prompt() { return prompt; }
    public String answer() { return answer; }

    public boolean matches(String attempt) {
        return answer.equalsIgnoreCase(attempt == null ? "" : attempt.trim());
    }

    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (!(o instanceof Card card)) return false;
        return prompt.equals(card.prompt) && answer.equals(card.answer);
    }

    @Override
    public int hashCode() { return Objects.hash(prompt, answer); }
}
