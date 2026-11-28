package com.systemdr.quizdeck;

public final class SimpleDrill {
    private SimpleDrill() {}

    public static boolean isCorrect(String answer) {
        if (answer == null) return false;
        String normalized = answer.trim().toLowerCase();
        return normalized.equals("java") || normalized.equals("jdk");
    }
}
