package com.systemdr.quizdeck;

import java.util.List;

public final class DrillEngine {
    public record Question(String prompt, String expected) {}

    private DrillEngine() {}

    public static int countCorrect(List<Question> questions, List<String> answers) {
        if (questions == null || answers == null || questions.size() != answers.size()) {
            throw new IllegalArgumentException("questions/answers size mismatch");
        }
        int correct = 0;
        for (int i = 0; i < questions.size(); i++) {
            if (normalize(answers.get(i)).equals(normalize(questions.get(i).expected()))) {
                correct++;
            }
        }
        return correct;
    }

    private static String normalize(String value) {
        return value == null ? "" : value.trim().toLowerCase();
    }
}
