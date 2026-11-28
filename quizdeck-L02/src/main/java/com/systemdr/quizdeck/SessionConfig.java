package com.systemdr.quizdeck;

public final class SessionConfig {
    private final String learnerName;
    private final int dailyGoalMinutes;

    public SessionConfig(String learnerName, int dailyGoalMinutes) {
        this.learnerName = learnerName;
        this.dailyGoalMinutes = dailyGoalMinutes;
    }

    public String learnerName() { return learnerName; }
    public int dailyGoalMinutes() { return dailyGoalMinutes; }

    public String summary() {
        return learnerName + " · daily goal " + dailyGoalMinutes + " min";
    }
}
