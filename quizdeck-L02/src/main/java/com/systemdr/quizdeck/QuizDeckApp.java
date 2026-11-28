package com.systemdr.quizdeck;

import java.util.Scanner;

public final class QuizDeckApp {
    public static void main(String[] args) {
        System.out.println("=== QuizDeck L02 · Types & I/O ===");
        try (Scanner scanner = new Scanner(System.in)) {
            System.out.print("Your name: ");
            String name = InputParsers.requireName(scanner.nextLine());
            System.out.print("Daily study goal (minutes): ");
            int goal = InputParsers.requireGoalMinutes(scanner.nextLine());
            SessionConfig config = new SessionConfig(name, goal);
            System.out.println("Session ready: " + config.summary());
        } catch (IllegalArgumentException ex) {
            System.err.println("Input error: " + ex.getMessage());
            System.exit(1);
        }
    }
}
