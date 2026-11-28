package com.systemdr.quizdeck;

public final class ScoreCalculator {
    private ScoreCalculator() {}

    public static int percent(int correct, int total) {
        if (total <= 0) {
            throw new IllegalArgumentException("total must be > 0");
        }
        if (correct < 0 || correct > total) {
            throw new IllegalArgumentException("correct out of range");
        }
        return (int) Math.round((correct * 100.0) / total);
    }

    public static String label(int percent) {
        if (percent >= 90) return "Excellent";
        if (percent >= 70) return "Solid";
        if (percent >= 50) return "Keep practicing";
        return "Review fundamentals";
    }
}
