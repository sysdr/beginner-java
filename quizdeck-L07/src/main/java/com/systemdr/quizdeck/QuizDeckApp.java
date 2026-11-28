package com.systemdr.quizdeck;

import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;

public final class QuizDeckApp {
    public static void main(String[] args) {
        System.out.println("=== QuizDeck L07 · Polymorphism ===");
        PolymorphicDrill drill = new PolymorphicDrill();
        drill.add(new TrueFalseCard("Java is compiled to bytecode", true));
        drill.add(new McqCard("Which is a JDK tool?", List.of("javac", "npm", "pip"), 1));
        try (Scanner scanner = new Scanner(System.in)) {
            List<String> answers = new ArrayList<>();
            for (Askable card : drill.cards()) {
                System.out.print("[" + card.kind() + "] " + card.prompt());
                answers.add(scanner.nextLine());
            }
            int correct = drill.grade(answers);
            System.out.println("Score: " + correct + "/" + drill.size());
        }
    }
}
