#!/usr/bin/env python3
"""Generate QuizDeck L01-L10 source, tests, READMEs, DEMO, verify scripts."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PKG = "com/systemdr/quizdeck"


def w(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip() + "\n", encoding="utf-8")


def main_java(lesson: str) -> Path:
    return ROOT / f"quizdeck-L{lesson}" / "src" / "main" / "java" / PKG


def test_java(lesson: str) -> Path:
    return ROOT / f"quizdeck-L{lesson}" / "src" / "test" / "java" / PKG


# ---------- L01 ----------
w(
    main_java("01") / "HelloQuizDeck.java",
    """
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
""",
)

w(
    test_java("01") / "HelloQuizDeckTest.java",
    """
package com.systemdr.quizdeck;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class HelloQuizDeckTest {
    @Test
    void greeting_usesProvidedName() {
        assertEquals("Welcome to QuizDeck, Ada!", HelloQuizDeck.greeting("Ada"));
    }

    @Test
    void greeting_defaultsWhenBlank() {
        assertEquals("Welcome to QuizDeck, Learner!", HelloQuizDeck.greeting("  "));
    }

    @Test
    void javaVersionLine_mentionsJava() {
        assertTrue(HelloQuizDeck.javaVersionLine().startsWith("Java "));
    }
}
""",
)

# ---------- L02 ----------
w(
    main_java("02") / "InputParsers.java",
    """
package com.systemdr.quizdeck;

public final class InputParsers {
    private InputParsers() {}

    public static String requireName(String raw) {
        if (raw == null || raw.isBlank()) {
            throw new IllegalArgumentException("Name cannot be blank");
        }
        return raw.trim();
    }

    public static int requireGoalMinutes(String raw) {
        if (raw == null || raw.isBlank()) {
            throw new IllegalArgumentException("Goal minutes required");
        }
        int value;
        try {
            value = Integer.parseInt(raw.trim());
        } catch (NumberFormatException ex) {
            throw new IllegalArgumentException("Goal must be a whole number", ex);
        }
        if (value < 1 || value > 240) {
            throw new IllegalArgumentException("Goal must be between 1 and 240 minutes");
        }
        return value;
    }
}
""",
)

w(
    main_java("02") / "SessionConfig.java",
    """
package com.systemdr.quizdeck;

public final class SessionConfig {
    private final String learnerName;
    private final int dailyGoalMinutes;

    public SessionConfig(String learnerName, int dailyGoalMinutes) {
        this.learnerName = learnerName;
        this.dailyGoalMinutes = dailyGoalMinutes;
    }

    public String learnerName() { return learnerName; }
    public int dailyGoalMinutes() { return dailyGoalMinutes; }

    public String summary() {
        return learnerName + " · daily goal " + dailyGoalMinutes + " min";
    }
}
""",
)

w(
    main_java("02") / "QuizDeckApp.java",
    """
package com.systemdr.quizdeck;

import java.util.Scanner;

public final class QuizDeckApp {
    public static void main(String[] args) {
        System.out.println("=== QuizDeck L02 · Types & I/O ===");
        try (Scanner scanner = new Scanner(System.in)) {
            System.out.print("Your name: ");
            String name = InputParsers.requireName(scanner.nextLine());
            System.out.print("Daily study goal (minutes): ");
            int goal = InputParsers.requireGoalMinutes(scanner.nextLine());
            SessionConfig config = new SessionConfig(name, goal);
            System.out.println("Session ready: " + config.summary());
        } catch (IllegalArgumentException ex) {
            System.err.println("Input error: " + ex.getMessage());
            System.exit(1);
        }
    }
}
""",
)

w(
    test_java("02") / "InputParsersTest.java",
    """
package com.systemdr.quizdeck;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class InputParsersTest {
    @Test
    void requireName_trims() {
        assertEquals("Ada", InputParsers.requireName("  Ada  "));
    }

    @Test
    void requireName_rejectsBlank() {
        assertThrows(IllegalArgumentException.class, () -> InputParsers.requireName(" "));
    }

    @Test
    void requireGoalMinutes_parsesValid() {
        assertEquals(25, InputParsers.requireGoalMinutes("25"));
    }

    @Test
    void requireGoalMinutes_rejectsOutOfRange() {
        assertThrows(IllegalArgumentException.class, () -> InputParsers.requireGoalMinutes("0"));
        assertThrows(IllegalArgumentException.class, () -> InputParsers.requireGoalMinutes("999"));
    }

    @Test
    void requireGoalMinutes_rejectsNonNumber() {
        assertThrows(IllegalArgumentException.class, () -> InputParsers.requireGoalMinutes("abc"));
    }
}
""",
)

# ---------- L03 ----------
w(
    main_java("03") / "MenuAction.java",
    """
package com.systemdr.quizdeck;

public enum MenuAction {
    START_DRILL,
    SHOW_GOAL,
    EXIT,
    INVALID;

    public static MenuAction fromInput(String raw) {
        if (raw == null) return INVALID;
        return switch (raw.trim()) {
            case "1" -> START_DRILL;
            case "2" -> SHOW_GOAL;
            case "3" -> EXIT;
            default -> INVALID;
        };
    }
}
""",
)

w(
    main_java("03") / "SimpleDrill.java",
    """
package com.systemdr.quizdeck;

public final class SimpleDrill {
    private SimpleDrill() {}

    public static boolean isCorrect(String answer) {
        if (answer == null) return false;
        String normalized = answer.trim().toLowerCase();
        return normalized.equals("java") || normalized.equals("jdk");
    }
}
""",
)

w(
    main_java("03") / "QuizDeckApp.java",
    """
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
""",
)

w(
    test_java("03") / "MenuAndDrillTest.java",
    """
package com.systemdr.quizdeck;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class MenuAndDrillTest {
    @Test
    void menu_mapsKnownChoices() {
        assertEquals(MenuAction.START_DRILL, MenuAction.fromInput("1"));
        assertEquals(MenuAction.SHOW_GOAL, MenuAction.fromInput("2"));
        assertEquals(MenuAction.EXIT, MenuAction.fromInput("3"));
        assertEquals(MenuAction.INVALID, MenuAction.fromInput("9"));
    }

    @Test
    void drill_acceptsJavaOrJdk() {
        assertTrue(SimpleDrill.isCorrect("Java"));
        assertTrue(SimpleDrill.isCorrect(" jdk "));
        assertFalse(SimpleDrill.isCorrect("python"));
    }
}
""",
)

# ---------- L04 ----------
w(
    main_java("04") / "ScoreCalculator.java",
    """
package com.systemdr.quizdeck;

public final class ScoreCalculator {
    private ScoreCalculator() {}

    public static int percent(int correct, int total) {
        if (total <= 0) {
            throw new IllegalArgumentException("total must be > 0");
        }
        if (correct < 0 || correct > total) {
            throw new IllegalArgumentException("correct out of range");
        }
        return (int) Math.round((correct * 100.0) / total);
    }

    public static String label(int percent) {
        if (percent >= 90) return "Excellent";
        if (percent >= 70) return "Solid";
        if (percent >= 50) return "Keep practicing";
        return "Review fundamentals";
    }
}
""",
)

w(
    main_java("04") / "DrillEngine.java",
    """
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
""",
)

w(
    main_java("04") / "QuizDeckApp.java",
    """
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
""",
)

w(
    test_java("04") / "ScoreAndDrillTest.java",
    """
package com.systemdr.quizdeck;

import org.junit.jupiter.api.Test;
import java.util.List;
import static org.junit.jupiter.api.Assertions.*;

class ScoreAndDrillTest {
    @Test
    void percent_roundsNearest() {
        assertEquals(67, ScoreCalculator.percent(2, 3));
        assertEquals(100, ScoreCalculator.percent(3, 3));
    }

    @Test
    void percent_rejectsBadTotal() {
        assertThrows(IllegalArgumentException.class, () -> ScoreCalculator.percent(0, 0));
    }

    @Test
    void label_thresholds() {
        assertEquals("Excellent", ScoreCalculator.label(95));
        assertEquals("Solid", ScoreCalculator.label(70));
        assertEquals("Keep practicing", ScoreCalculator.label(50));
        assertEquals("Review fundamentals", ScoreCalculator.label(10));
    }

    @Test
    void countCorrect_ignoresCaseAndSpaces() {
        var qs = List.of(new DrillEngine.Question("q", "Java"));
        assertEquals(1, DrillEngine.countCorrect(qs, List.of(" java ")));
    }
}
""",
)

print("L01-L04 written")
ROOT.joinpath(".generated-l01-l04").write_text("ok\\n", encoding="utf-8")
