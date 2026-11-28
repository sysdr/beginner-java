package com.systemdr.quizdeck;

import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;

public final class QuizDeckApp {
    public static void main(String[] args) {
        System.out.println("=== QuizDeck L04 · Methods ===");
        List<DrillEngine.Question> bank = List.of(
                new DrillEngine.Question("File extension for Java source?", "java"),
                new DrillEngine.Question("Command to print Java version?", "java -version"),
                new DrillEngine.Question("Build tool in this course?", "maven")
        );
        try (Scanner scanner = new Scanner(System.in)) {
            List<String> answers = new ArrayList<>();
            for (DrillEngine.Question q : bank) {
                System.out.print(q.prompt() + " ");
                answers.add(scanner.nextLine());
            }
            int correct = DrillEngine.countCorrect(bank, answers);
            int pct = ScoreCalculator.percent(correct, bank.size());
            System.out.println("Score: " + correct + "/" + bank.size() + " (" + pct + "%) — " + ScoreCalculator.label(pct));
        }
    }
}
