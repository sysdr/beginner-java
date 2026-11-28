package com.systemdr.quizdeck;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public final class QuestionBank {
    public record Item(String prompt, String answer) {}

    private final List<Item> items = new ArrayList<>();

    public void add(String prompt, String answer) {
        if (prompt == null || prompt.isBlank() || answer == null || answer.isBlank()) {
            throw new IllegalArgumentException("prompt/answer required");
        }
        items.add(new Item(prompt.trim(), answer.trim()));
    }

    public int size() { return items.size(); }

    public List<Item> snapshot() {
        return Collections.unmodifiableList(new ArrayList<>(items));
    }

    public static double averageScore(List<Integer> percents) {
        if (percents == null || percents.isEmpty()) {
            return 0.0;
        }
        int sum = 0;
        for (int p : percents) sum += p;
        return sum / (double) percents.size();
    }

    public static int highest(List<Integer> percents) {
        if (percents == null || percents.isEmpty()) {
            throw new IllegalArgumentException("empty scores");
        }
        int max = percents.get(0);
        for (int p : percents) if (p > max) max = p;
        return max;
    }
}
