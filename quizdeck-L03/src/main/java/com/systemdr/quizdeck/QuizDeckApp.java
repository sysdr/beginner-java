package com.systemdr.quizdeck;

import java.util.Scanner;

public final class QuizDeckApp {
    public static void main(String[] args) {
        System.out.println("=== QuizDeck L03 · Menu & Loops ===");
        String learner = "Learner";
        int goalMinutes = 20;
        try (Scanner scanner = new Scanner(System.in)) {
            boolean running = true;
            while (running) {
                printMenu(learner, goalMinutes);
                MenuAction action = MenuAction.fromInput(scanner.nextLine());
                switch (action) {
                    case START_DRILL -> runDrill(scanner);
                    case SHOW_GOAL -> System.out.println("Daily goal: " + goalMinutes + " minutes");
                    case EXIT -> {
                        System.out.println("Goodbye from QuizDeck.");
                        running = false;
                    }
                    case INVALID -> System.out.println("Please choose 1, 2, or 3.");
                }
            }
        }
    }

    private static void printMenu(String learner, int goalMinutes) {
        System.out.println();
        System.out.println("Hi " + learner + " | goal " + goalMinutes + "m");
        System.out.println("1) Start drill");
        System.out.println("2) Show goal");
        System.out.println("3) Exit");
        System.out.print("> ");
    }

    private static void runDrill(Scanner scanner) {
        System.out.print("What language are we learning? ");
        String answer = scanner.nextLine();
        if (SimpleDrill.isCorrect(answer)) {
            System.out.println("Correct!");
        } else {
            System.out.println("Not quite — try 'Java'.");
        }
    }
}
