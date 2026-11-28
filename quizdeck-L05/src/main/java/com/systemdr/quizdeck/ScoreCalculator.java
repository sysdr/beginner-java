package com.systemdr.quizdeck;

public final class ScoreCalculator {
    private ScoreCalculator() {}

    public static int percent(int correct, int total) {
        if (total <= 0) throw new IllegalArgumentException("total must be > 0");
        return (int) Math.round((correct * 100.0) / total);
    }
}
