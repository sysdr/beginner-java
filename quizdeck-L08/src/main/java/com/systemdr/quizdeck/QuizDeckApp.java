package com.systemdr.quizdeck;

import java.util.Scanner;

public final class QuizDeckApp {
    public static void main(String[] args) {
        System.out.println("=== QuizDeck L08 · Exceptions ===");
        DeckService deck = new DeckService();
        deck.add(new TrueFalseCard("Exceptions can be caught", true));
        try (Scanner scanner = new Scanner(System.in)) {
            boolean running = true;
            while (running) {
                System.out.println("1) Drill  2) Clear deck (demo)  3) Exit");
                System.out.print("> ");
                try {
                    int choice = DeckService.parseMenuChoice(scanner.nextLine());
                    switch (choice) {
                        case 1 -> runDrill(deck, scanner);
                        case 2 -> {
                            // intentional break-it demo path for trainers
                            DeckService empty = new DeckService();
                            empty.cards();
                        }
                        case 3 -> running = false;
                        default -> { }
                    }
                } catch (QuizDeckException ex) {
                    System.out.println("Recovered: " + ex.getMessage());
                }
            }
        }
        System.out.println("Exited cleanly.");
    }

    private static void runDrill(DeckService deck, Scanner scanner) {
        for (Askable card : deck.cards()) {
            System.out.print(card.prompt());
            boolean ok = card.check(scanner.nextLine());
            System.out.println(ok ? "Correct" : "Incorrect");
        }
    }
}
