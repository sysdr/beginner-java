package com.systemdr.quizdeck;

import java.nio.file.Path;
import java.util.List;
import java.util.Scanner;

public final class QuizDeckApp {
    public static void main(String[] args) throws Exception {
        System.out.println("=== QuizDeck L10 · Capstone Release ===");
        System.out.println("Systemdr, Inc. · Hands-on Coding: Beginner Java");
        Path cardsPath = Path.of("data", "deck.csv");
        Path scoresPath = Path.of("data", "scores.csv");
        CardRepository repo = new CardRepository(cardsPath);
        ScoreHistory history = new ScoreHistory(scoresPath);
        List<Askable> cards = repo.loadOrSeed();
        try (Scanner scanner = new Scanner(System.in)) {
            boolean running = true;
            while (running) {
                System.out.println();
                System.out.println("1) Take quiz  2) Show score history  3) Exit");
                System.out.print("> ");
                String choice = scanner.nextLine().trim();
                switch (choice) {
                    case "1" -> takeQuiz(cards, history, scanner);
                    case "2" -> showHistory(history);
                    case "3" -> running = false;
                    default -> System.out.println("Choose 1-3");
                }
            }
        }
        System.out.println("Thanks for building QuizDeck with Systemdr.");
    }

    private static void takeQuiz(List<Askable> cards, ScoreHistory history, Scanner scanner) throws Exception {
        if (cards.isEmpty()) {
            System.out.println("No cards loaded.");
            return;
        }
        int correct = 0;
        for (Askable card : cards) {
            System.out.print(card.prompt());
            if (card.check(scanner.nextLine())) {
                correct++;
                System.out.println("Correct");
            } else {
                System.out.println("Incorrect");
            }
        }
        int pct = QuizService.percent(correct, cards.size());
        history.append(pct);
        System.out.println("Score " + correct + "/" + cards.size() + " (" + pct + "%)");
    }

    private static void showHistory(ScoreHistory history) throws Exception {
        List<Integer> scores = history.readPercents();
        if (scores.isEmpty()) {
            System.out.println("No scores yet.");
            return;
        }
        System.out.println("Runs: " + scores);
        System.out.printf("Average: %.1f%%%n", QuizService.average(scores));
    }
}
