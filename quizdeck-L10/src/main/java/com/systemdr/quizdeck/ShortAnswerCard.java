package com.systemdr.quizdeck;

public final class ShortAnswerCard implements Askable {
    private final String prompt;
    private final String answer;

    public ShortAnswerCard(String prompt, String answer) {
        this.prompt = prompt.trim();
        this.answer = answer.trim();
    }

    public String prompt() { return "[SA] " + prompt + " "; }

    public boolean check(String attempt) {
        return answer.equalsIgnoreCase(attempt == null ? "" : attempt.trim());
    }

    public String toCsvRow() { return "SA," + prompt.replace(",", ";") + "," + answer.replace(",", ";"); }

    public static ShortAnswerCard fromCsv(String prompt, String answer) {
        return new ShortAnswerCard(prompt, answer);
    }
}
