package com.systemdr.quizdeck;

import java.util.List;

public final class McqCard implements Askable {
    private final String prompt;
    private final List<String> options;
    private final int correctIndex; // 1-based for learners

    public McqCard(String prompt, List<String> options, int correctIndex) {
        if (prompt == null || prompt.isBlank()) throw new IllegalArgumentException("prompt");
        if (options == null || options.size() < 2) throw new IllegalArgumentException("need >=2 options");
        if (correctIndex < 1 || correctIndex > options.size()) throw new IllegalArgumentException("index");
        this.prompt = prompt.trim();
        this.options = List.copyOf(options);
        this.correctIndex = correctIndex;
    }

    @Override
    public String prompt() {
        StringBuilder sb = new StringBuilder(prompt).append('\n');
        for (int i = 0; i < options.size(); i++) {
            sb.append("  ").append(i + 1).append(") ").append(options.get(i)).append('\n');
        }
        sb.append("Choose 1-").append(options.size()).append(": ");
        return sb.toString();
    }

    @Override
    public boolean check(String answer) {
        try {
            return Integer.parseInt(answer.trim()) == correctIndex;
        } catch (Exception ex) {
            return false;
        }
    }

    @Override
    public String kind() { return "MCQ"; }
}
