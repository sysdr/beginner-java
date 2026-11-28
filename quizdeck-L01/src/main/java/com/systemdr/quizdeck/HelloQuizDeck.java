package com.systemdr.quizdeck;

/**
 * Lesson 01 — Toolchain proof: compile, run, and print environment facts.
 * Systemdr, Inc. · Hands-on Coding: Beginner Java
 */
public final class HelloQuizDeck {
    private HelloQuizDeck() {}

    public static String greeting(String learnerName) {
        String name = (learnerName == null || learnerName.isBlank()) ? "Learner" : learnerName.trim();
        return "Welcome to QuizDeck, " + name + "!";
    }

    public static String javaVersionLine() {
        return "Java " + System.getProperty("java.version");
    }

    public static void main(String[] args) {
        String name = args.length > 0 ? args[0] : "Learner";
        System.out.println("=== QuizDeck L01 · Systemdr ===");
        System.out.println(greeting(name));
        System.out.println(javaVersionLine());
        System.out.println("Toolchain OK. Next: types & input (L02).");
    }
}
