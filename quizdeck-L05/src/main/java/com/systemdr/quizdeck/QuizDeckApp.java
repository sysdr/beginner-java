package com.systemdr.quizdeck;

import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;

public final class QuizDeckApp {
    public static void main(String[] args) {
        System.out.println("=== QuizDeck L05 · Collections ===");
        QuestionBank bank = seed();
        try (Scanner scanner = new Scanner(System.in)) {
            int correct = 0;
            for (QuestionBank.Item item : bank.snapshot()) {
                System.out.print(item.prompt() + " ");
                String ans = scanner.nextLine();
                if (ans != null && ans.trim().equalsIgnoreCase(item.answer())) {
                    correct++;
                    System.out.println("OK");
                } else {
                    System.out.println("Expected: " + item.answer());
                }
            }
            int pct = ScoreCalculator.percent(correct, bank.size());
            List<Integer> history = new ArrayList<>(List.of(pct));
            System.out.println("This run: " + pct + "% | avg=" + QuestionBank.averageScore(history)
                    + " | high=" + QuestionBank.highest(history));
        }
    }

    static QuestionBank seed() {
        QuestionBank bank = new QuestionBank();
        bank.add("Keyword to define a class?", "class");
        bank.add("Zero-based first index?", "0");
        bank.add("Growable list type?", "ArrayList");
        return bank;
    }
}
