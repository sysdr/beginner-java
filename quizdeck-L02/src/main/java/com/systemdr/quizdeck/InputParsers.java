package com.systemdr.quizdeck;

public final class InputParsers {
    private InputParsers() {}

    public static String requireName(String raw) {
        if (raw == null || raw.isBlank()) {
            throw new IllegalArgumentException("Name cannot be blank");
        }
        return raw.trim();
    }

    public static int requireGoalMinutes(String raw) {
        if (raw == null || raw.isBlank()) {
            throw new IllegalArgumentException("Goal minutes required");
        }
        int value;
        try {
            value = Integer.parseInt(raw.trim());
        } catch (NumberFormatException ex) {
            throw new IllegalArgumentException("Goal must be a whole number", ex);
        }
        if (value < 1 || value > 240) {
            throw new IllegalArgumentException("Goal must be between 1 and 240 minutes");
        }
        return value;
    }
}
