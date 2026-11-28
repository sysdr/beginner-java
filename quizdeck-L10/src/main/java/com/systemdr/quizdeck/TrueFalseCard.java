package com.systemdr.quizdeck;

public final class TrueFalseCard implements Askable {
    private final String prompt;
    private final boolean correctIsTrue;

    public TrueFalseCard(String prompt, boolean correctIsTrue) {
        this.prompt = prompt.trim();
        this.correctIsTrue = correctIsTrue;
    }

    public String prompt() { return "[TF] " + prompt + " (T/F): "; }

    public boolean check(String answer) {
        if (answer == null) return false;
        String a = answer.trim().toLowerCase();
        boolean saidTrue = a.equals("t") || a.equals("true");
        boolean saidFalse = a.equals("f") || a.equals("false");
        if (!saidTrue && !saidFalse) return false;
        return saidTrue == correctIsTrue;
    }

    public String toCsvRow() { return "TF," + prompt.replace(",", ";") + "," + correctIsTrue; }

    public static TrueFalseCard fromCsv(String prompt, String flag) {
        return new TrueFalseCard(prompt, Boolean.parseBoolean(flag));
    }
}
