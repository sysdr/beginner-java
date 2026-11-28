package com.systemdr.quizdeck;

import java.util.List;

public final class QuizService {
    private QuizService() {}

    public static int percent(int correct, int total) {
        if (total <= 0) throw new IllegalArgumentException("total");
        return (int) Math.round((correct * 100.0) / total);
    }

    public static double average(List<Integer> scores) {
        if (scores == null || scores.isEmpty()) return 0;
        return scores.stream().mapToInt(i -> i).average().orElse(0);
    }
}
