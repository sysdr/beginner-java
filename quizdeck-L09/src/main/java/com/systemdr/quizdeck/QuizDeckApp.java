package com.systemdr.quizdeck;

import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;

public final class QuizDeckApp {
    public static void main(String[] args) throws Exception {
        System.out.println("=== QuizDeck L09 · CSV Persistence ===");
        Path store = Path.of("data", "cards.csv");
        List<Card> cards = new ArrayList<>(CsvCardStore.load(store));
        if (cards.isEmpty()) {
            cards.add(new Card("Package keyword?", "package"));
            cards.add(new Card("Interface keyword?", "interface"));
            CsvCardStore.save(store, cards);
            System.out.println("Seeded " + store.toAbsolutePath());
        } else {
            System.out.println("Loaded " + cards.size() + " cards from " + store);
        }
        try (Scanner scanner = new Scanner(System.in)) {
            int correct = 0;
            for (Card card : cards) {
                System.out.print(card.prompt() + " ");
                if (card.matches(scanner.nextLine())) correct++;
            }
            System.out.println("Score " + correct + "/" + cards.size());
            System.out.println("CSV still at " + store.toAbsolutePath());
        }
    }
}
