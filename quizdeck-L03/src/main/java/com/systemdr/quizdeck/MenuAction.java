package com.systemdr.quizdeck;

public enum MenuAction {
    START_DRILL,
    SHOW_GOAL,
    EXIT,
    INVALID;

    public static MenuAction fromInput(String raw) {
        if (raw == null) return INVALID;
        return switch (raw.trim()) {
            case "1" -> START_DRILL;
            case "2" -> SHOW_GOAL;
            case "3" -> EXIT;
            default -> INVALID;
        };
    }
}
