package com.systemdr.quizdeck;

import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;

public final class QuizDeckApp {
    public static void main(String[] args) {
        System.out.println("=== QuizDeck L06 · Objects ===");
        Deck deck = new Deck("Java Basics");
        deck.add(new Card("JVM stands for?", "Java Virtual Machine"));
        deck.add(new Card("Primary entry method?", "main"));
        try (Scanner scanner = new Scanner(System.in)) {
            List<Attempt> attempts = new ArrayList<>();
            for (Card card : deck.cards()) {
                System.out.print(card.prompt() + " ");
                attempts.add(new Attempt(card, scanner.nextLine()));
            }
            long correct = attempts.stream().filter(Attempt::correct).count();
            System.out.println(deck.name() + ": " + correct + "/" + deck.size() + " correct");
        }
    }
}
