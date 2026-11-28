package com.systemdr.quizdeck;

public final class TrueFalseCard implements Askable {
    private final String prompt;
    private final boolean correctIsTrue;

    public TrueFalseCard(String prompt, boolean correctIsTrue) {
        if (prompt == null || prompt.isBlank()) throw new IllegalArgumentException("prompt");
        this.prompt = prompt.trim();
        this.correctIsTrue = correctIsTrue;
    }

    @Override
    public String prompt() {
        return prompt + " (T/F): ";
    }

    @Override
    public boolean check(String answer) {
        if (answer == null) return false;
        String a = answer.trim().toLowerCase();
        boolean saidTrue = a.equals("t") || a.equals("true");
        boolean saidFalse = a.equals("f") || a.equals("false");
        if (!saidTrue && !saidFalse) return false;
        return saidTrue == correctIsTrue;
    }

    @Override
    public String kind() { return "TF"; }
}
