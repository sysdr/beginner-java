#!/usr/bin/env python3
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


# ---------- L05 ----------
w(
    main_java("05") / "QuestionBank.java",
    """
package com.systemdr.quizdeck;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public final class QuestionBank {
    public record Item(String prompt, String answer) {}

    private final List<Item> items = new ArrayList<>();

    public void add(String prompt, String answer) {
        if (prompt == null || prompt.isBlank() || answer == null || answer.isBlank()) {
            throw new IllegalArgumentException("prompt/answer required");
        }
        items.add(new Item(prompt.trim(), answer.trim()));
    }

    public int size() { return items.size(); }

    public List<Item> snapshot() {
        return Collections.unmodifiableList(new ArrayList<>(items));
    }

    public static double averageScore(List<Integer> percents) {
        if (percents == null || percents.isEmpty()) {
            return 0.0;
        }
        int sum = 0;
        for (int p : percents) sum += p;
        return sum / (double) percents.size();
    }

    public static int highest(List<Integer> percents) {
        if (percents == null || percents.isEmpty()) {
            throw new IllegalArgumentException("empty scores");
        }
        int max = percents.get(0);
        for (int p : percents) if (p > max) max = p;
        return max;
    }
}
""",
)

w(
    main_java("05") / "ScoreCalculator.java",
    """
package com.systemdr.quizdeck;

public final class ScoreCalculator {
    private ScoreCalculator() {}

    public static int percent(int correct, int total) {
        if (total <= 0) throw new IllegalArgumentException("total must be > 0");
        return (int) Math.round((correct * 100.0) / total);
    }
}
""",
)

w(
    main_java("05") / "QuizDeckApp.java",
    """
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
""",
)

w(
    test_java("05") / "QuestionBankTest.java",
    """
package com.systemdr.quizdeck;

import org.junit.jupiter.api.Test;
import java.util.List;
import static org.junit.jupiter.api.Assertions.*;

class QuestionBankTest {
    @Test
    void add_and_size() {
        QuestionBank bank = new QuestionBank();
        bank.add("q", "a");
        assertEquals(1, bank.size());
    }

    @Test
    void average_empty_is_zero() {
        assertEquals(0.0, QuestionBank.averageScore(List.of()));
    }

    @Test
    void average_and_highest() {
        assertEquals(80.0, QuestionBank.averageScore(List.of(70, 90)));
        assertEquals(90, QuestionBank.highest(List.of(70, 90)));
    }

    @Test
    void highest_rejects_empty() {
        assertThrows(IllegalArgumentException.class, () -> QuestionBank.highest(List.of()));
    }
}
""",
)

# ---------- L06 ----------
w(
    main_java("06") / "Card.java",
    """
package com.systemdr.quizdeck;

import java.util.Objects;

public final class Card {
    private final String prompt;
    private final String answer;

    public Card(String prompt, String answer) {
        if (prompt == null || prompt.isBlank()) throw new IllegalArgumentException("prompt required");
        if (answer == null || answer.isBlank()) throw new IllegalArgumentException("answer required");
        this.prompt = prompt.trim();
        this.answer = answer.trim();
    }

    public String prompt() { return prompt; }
    public String answer() { return answer; }

    public boolean matches(String attempt) {
        return answer.equalsIgnoreCase(attempt == null ? "" : attempt.trim());
    }

    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (!(o instanceof Card card)) return false;
        return prompt.equals(card.prompt) && answer.equals(card.answer);
    }

    @Override
    public int hashCode() { return Objects.hash(prompt, answer); }
}
""",
)

w(
    main_java("06") / "Deck.java",
    """
package com.systemdr.quizdeck;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public final class Deck {
    private final String name;
    private final List<Card> cards = new ArrayList<>();

    public Deck(String name) {
        if (name == null || name.isBlank()) throw new IllegalArgumentException("name required");
        this.name = name.trim();
    }

    public String name() { return name; }

    public void add(Card card) {
        if (card == null) throw new IllegalArgumentException("card required");
        cards.add(card);
    }

    public int size() { return cards.size(); }

    public List<Card> cards() {
        return Collections.unmodifiableList(cards);
    }
}
""",
)

w(
    main_java("06") / "Attempt.java",
    """
package com.systemdr.quizdeck;

public final class Attempt {
    private final Card card;
    private final String given;
    private final boolean correct;

    public Attempt(Card card, String given) {
        if (card == null) throw new IllegalArgumentException("card required");
        this.card = card;
        this.given = given == null ? "" : given;
        this.correct = card.matches(this.given);
    }

    public Card card() { return card; }
    public String given() { return given; }
    public boolean correct() { return correct; }
}
""",
)

w(
    main_java("06") / "QuizDeckApp.java",
    """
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
""",
)

w(
    test_java("06") / "DomainTest.java",
    """
package com.systemdr.quizdeck;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class DomainTest {
    @Test
    void card_matches_ignores_case() {
        Card card = new Card("Capital of Java island lore?", "Jakarta");
        assertTrue(card.matches(" jakarta "));
        assertFalse(card.matches("Bandung"));
    }

    @Test
    void deck_is_encapsulated() {
        Deck deck = new Deck("Demo");
        deck.add(new Card("q", "a"));
        assertEquals(1, deck.size());
        assertThrows(UnsupportedOperationException.class, () -> deck.cards().add(new Card("x", "y")));
    }

    @Test
    void attempt_records_result() {
        Attempt ok = new Attempt(new Card("q", "yes"), "YES");
        assertTrue(ok.correct());
    }
}
""",
)

# ---------- L07 ----------
w(
    main_java("07") / "Askable.java",
    """
package com.systemdr.quizdeck;

public interface Askable {
    String prompt();
    boolean check(String answer);
    String kind();
}
""",
)

w(
    main_java("07") / "McqCard.java",
    """
package com.systemdr.quizdeck;

import java.util.List;

public final class McqCard implements Askable {
    private final String prompt;
    private final List<String> options;
    private final int correctIndex; // 1-based for learners

    public McqCard(String prompt, List<String> options, int correctIndex) {
        if (prompt == null || prompt.isBlank()) throw new IllegalArgumentException("prompt");
        if (options == null || options.size() < 2) throw new IllegalArgumentException("need >=2 options");
        if (correctIndex < 1 || correctIndex > options.size()) throw new IllegalArgumentException("index");
        this.prompt = prompt.trim();
        this.options = List.copyOf(options);
        this.correctIndex = correctIndex;
    }

    @Override
    public String prompt() {
        StringBuilder sb = new StringBuilder(prompt).append('\\n');
        for (int i = 0; i < options.size(); i++) {
            sb.append("  ").append(i + 1).append(") ").append(options.get(i)).append('\\n');
        }
        sb.append("Choose 1-").append(options.size()).append(": ");
        return sb.toString();
    }

    @Override
    public boolean check(String answer) {
        try {
            return Integer.parseInt(answer.trim()) == correctIndex;
        } catch (Exception ex) {
            return false;
        }
    }

    @Override
    public String kind() { return "MCQ"; }
}
""",
)

w(
    main_java("07") / "TrueFalseCard.java",
    """
package com.systemdr.quizdeck;

public final class TrueFalseCard implements Askable {
    private final String prompt;
    private final boolean correctIsTrue;

    public TrueFalseCard(String prompt, boolean correctIsTrue) {
        if (prompt == null || prompt.isBlank()) throw new IllegalArgumentException("prompt");
        this.prompt = prompt.trim();
        this.correctIsTrue = correctIsTrue;
    }

    @Override
    public String prompt() {
        return prompt + " (T/F): ";
    }

    @Override
    public boolean check(String answer) {
        if (answer == null) return false;
        String a = answer.trim().toLowerCase();
        boolean saidTrue = a.equals("t") || a.equals("true");
        boolean saidFalse = a.equals("f") || a.equals("false");
        if (!saidTrue && !saidFalse) return false;
        return saidTrue == correctIsTrue;
    }

    @Override
    public String kind() { return "TF"; }
}
""",
)

w(
    main_java("07") / "PolymorphicDrill.java",
    """
package com.systemdr.quizdeck;

import java.util.ArrayList;
import java.util.List;

public final class PolymorphicDrill {
    private final List<Askable> cards = new ArrayList<>();

    public void add(Askable card) {
        if (card == null) throw new IllegalArgumentException("card");
        cards.add(card);
    }

    public int size() { return cards.size(); }

    public List<Askable> cards() { return List.copyOf(cards); }

    public int grade(List<String> answers) {
        if (answers == null || answers.size() != cards.size()) {
            throw new IllegalArgumentException("answer count mismatch");
        }
        int correct = 0;
        for (int i = 0; i < cards.size(); i++) {
            if (cards.get(i).check(answers.get(i))) correct++;
        }
        return correct;
    }
}
""",
)

w(
    main_java("07") / "QuizDeckApp.java",
    """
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
""",
)

w(
    test_java("07") / "PolymorphismTest.java",
    """
package com.systemdr.quizdeck;

import org.junit.jupiter.api.Test;
import java.util.List;
import static org.junit.jupiter.api.Assertions.*;

class PolymorphismTest {
    @Test
    void mixed_types_grade_via_interface() {
        PolymorphicDrill drill = new PolymorphicDrill();
        drill.add(new TrueFalseCard("2+2=4", true));
        drill.add(new McqCard("Pick A", List.of("A", "B"), 1));
        assertEquals(2, drill.grade(List.of("T", "1")));
        assertEquals(0, drill.grade(List.of("F", "2")));
    }
}
""",
)

# ---------- L08 ----------
w(
    main_java("08") / "QuizDeckException.java",
    """
package com.systemdr.quizdeck;

public class QuizDeckException extends RuntimeException {
    public QuizDeckException(String message) { super(message); }
}
""",
)

w(
    main_java("08") / "EmptyDeckException.java",
    """
package com.systemdr.quizdeck;

public final class EmptyDeckException extends QuizDeckException {
    public EmptyDeckException() { super("Deck has no cards"); }
}
""",
)

w(
    main_java("08") / "Askable.java",
    """
package com.systemdr.quizdeck;

public interface Askable {
    String prompt();
    boolean check(String answer);
}
""",
)

w(
    main_java("08") / "TrueFalseCard.java",
    """
package com.systemdr.quizdeck;

public final class TrueFalseCard implements Askable {
    private final String prompt;
    private final boolean correctIsTrue;

    public TrueFalseCard(String prompt, boolean correctIsTrue) {
        if (prompt == null || prompt.isBlank()) throw new IllegalArgumentException("prompt");
        this.prompt = prompt.trim();
        this.correctIsTrue = correctIsTrue;
    }

    public String prompt() { return prompt + " (T/F): "; }

    public boolean check(String answer) {
        if (answer == null) return false;
        String a = answer.trim().toLowerCase();
        boolean saidTrue = a.equals("t") || a.equals("true");
        boolean saidFalse = a.equals("f") || a.equals("false");
        if (!saidTrue && !saidFalse) return false;
        return saidTrue == correctIsTrue;
    }
}
""",
)

w(
    main_java("08") / "DeckService.java",
    """
package com.systemdr.quizdeck;

import java.util.ArrayList;
import java.util.List;

public final class DeckService {
    private final List<Askable> cards = new ArrayList<>();

    public void add(Askable card) {
        if (card == null) throw new QuizDeckException("card required");
        cards.add(card);
    }

    public void requireNotEmpty() {
        if (cards.isEmpty()) throw new EmptyDeckException();
    }

    public List<Askable> cards() {
        requireNotEmpty();
        return List.copyOf(cards);
    }

    public static int parseMenuChoice(String raw) {
        if (raw == null || raw.isBlank()) throw new QuizDeckException("Choose a menu option");
        try {
            int value = Integer.parseInt(raw.trim());
            if (value < 1 || value > 3) throw new QuizDeckException("Menu options are 1-3");
            return value;
        } catch (NumberFormatException ex) {
            throw new QuizDeckException("Menu choice must be a number");
        }
    }
}
""",
)

w(
    main_java("08") / "QuizDeckApp.java",
    """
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
""",
)

w(
    test_java("08") / "ExceptionTest.java",
    """
package com.systemdr.quizdeck;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class ExceptionTest {
    @Test
    void empty_deck_throws() {
        DeckService deck = new DeckService();
        assertThrows(EmptyDeckException.class, deck::cards);
    }

    @Test
    void menu_validation() {
        assertEquals(2, DeckService.parseMenuChoice("2"));
        assertThrows(QuizDeckException.class, () -> DeckService.parseMenuChoice("x"));
        assertThrows(QuizDeckException.class, () -> DeckService.parseMenuChoice("9"));
    }
}
""",
)

# ---------- L09 ----------
w(
    main_java("09") / "Card.java",
    """
package com.systemdr.quizdeck;

public final class Card {
    private final String prompt;
    private final String answer;

    public Card(String prompt, String answer) {
        this.prompt = prompt.trim();
        this.answer = answer.trim();
    }

    public String prompt() { return prompt; }
    public String answer() { return answer; }

    public boolean matches(String attempt) {
        return answer.equalsIgnoreCase(attempt == null ? "" : attempt.trim());
    }

    public String toCsv() {
        return escape(prompt) + "," + escape(answer);
    }

    public static Card fromCsv(String line) {
        String[] parts = splitCsv(line);
        if (parts.length != 2) throw new IllegalArgumentException("bad csv: " + line);
        return new Card(unescape(parts[0]), unescape(parts[1]));
    }

    private static String escape(String value) {
        return value.replace("\\\\", "\\\\\\\\").replace(",", "\\\\,").replace("\\n", "\\\\n");
    }

    private static String unescape(String value) {
        return value.replace("\\\\n", "\\n").replace("\\\\,", ",").replace("\\\\\\\\", "\\\\");
    }

    private static String[] splitCsv(String line) {
        java.util.List<String> out = new java.util.ArrayList<>();
        StringBuilder cur = new StringBuilder();
        boolean esc = false;
        for (int i = 0; i < line.length(); i++) {
            char c = line.charAt(i);
            if (esc) { cur.append(c); esc = false; continue; }
            if (c == '\\\\') { esc = true; continue; }
            if (c == ',') { out.add(cur.toString()); cur.setLength(0); continue; }
            cur.append(c);
        }
        out.add(cur.toString());
        return out.toArray(String[]::new);
    }
}
""",
)

w(
    main_java("09") / "CsvCardStore.java",
    """
package com.systemdr.quizdeck;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;

public final class CsvCardStore {
    private CsvCardStore() {}

    public static void save(Path file, List<Card> cards) throws IOException {
        List<String> lines = new ArrayList<>();
        lines.add("prompt,answer");
        for (Card card : cards) lines.add(card.toCsv());
        if (file.getParent() != null) Files.createDirectories(file.getParent());
        Path tmp = file.resolveSibling(file.getFileName() + ".tmp");
        Files.write(tmp, lines, StandardCharsets.UTF_8);
        Files.move(tmp, file, java.nio.file.StandardCopyOption.REPLACE_EXISTING, java.nio.file.StandardCopyOption.ATOMIC_MOVE);
    }

    public static List<Card> load(Path file) throws IOException {
        if (!Files.exists(file)) return List.of();
        List<String> lines = Files.readAllLines(file, StandardCharsets.UTF_8);
        List<Card> cards = new ArrayList<>();
        for (int i = 0; i < lines.size(); i++) {
            String line = lines.get(i).trim();
            if (line.isEmpty() || (i == 0 && line.startsWith("prompt"))) continue;
            cards.add(Card.fromCsv(line));
        }
        return cards;
    }
}
""",
)

w(
    main_java("09") / "QuizDeckApp.java",
    """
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
""",
)

w(
    test_java("09") / "CsvCardStoreTest.java",
    """
package com.systemdr.quizdeck;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;
import java.nio.file.Path;
import java.util.List;
import static org.junit.jupiter.api.Assertions.*;

class CsvCardStoreTest {
    @TempDir Path temp;

    @Test
    void round_trip() throws Exception {
        Path file = temp.resolve("cards.csv");
        List<Card> original = List.of(new Card("q1", "a1"), new Card("hello, world", "ok"));
        CsvCardStore.save(file, original);
        List<Card> loaded = CsvCardStore.load(file);
        assertEquals(2, loaded.size());
        assertTrue(loaded.get(0).matches("a1"));
        assertEquals("hello, world", loaded.get(1).prompt());
    }
}
""",
)

# ---------- L10 capstone ----------
w(
    main_java("10") / "Askable.java",
    """
package com.systemdr.quizdeck;

public interface Askable {
    String prompt();
    boolean check(String answer);
    String toCsvRow();
}
""",
)

w(
    main_java("10") / "TrueFalseCard.java",
    """
package com.systemdr.quizdeck;

public final class TrueFalseCard implements Askable {
    private final String prompt;
    private final boolean correctIsTrue;

    public TrueFalseCard(String prompt, boolean correctIsTrue) {
        this.prompt = prompt.trim();
        this.correctIsTrue = correctIsTrue;
    }

    public String prompt() { return "[TF] " + prompt + " (T/F): "; }

    public boolean check(String answer) {
        if (answer == null) return false;
        String a = answer.trim().toLowerCase();
        boolean saidTrue = a.equals("t") || a.equals("true");
        boolean saidFalse = a.equals("f") || a.equals("false");
        if (!saidTrue && !saidFalse) return false;
        return saidTrue == correctIsTrue;
    }

    public String toCsvRow() { return "TF," + prompt.replace(",", ";") + "," + correctIsTrue; }

    public static TrueFalseCard fromCsv(String prompt, String flag) {
        return new TrueFalseCard(prompt, Boolean.parseBoolean(flag));
    }
}
""",
)

w(
    main_java("10") / "ShortAnswerCard.java",
    """
package com.systemdr.quizdeck;

public final class ShortAnswerCard implements Askable {
    private final String prompt;
    private final String answer;

    public ShortAnswerCard(String prompt, String answer) {
        this.prompt = prompt.trim();
        this.answer = answer.trim();
    }

    public String prompt() { return "[SA] " + prompt + " "; }

    public boolean check(String attempt) {
        return answer.equalsIgnoreCase(attempt == null ? "" : attempt.trim());
    }

    public String toCsvRow() { return "SA," + prompt.replace(",", ";") + "," + answer.replace(",", ";"); }

    public static ShortAnswerCard fromCsv(String prompt, String answer) {
        return new ShortAnswerCard(prompt, answer);
    }
}
""",
)

w(
    main_java("10") / "CardRepository.java",
    """
package com.systemdr.quizdeck;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;

public final class CardRepository {
    private final Path file;

    public CardRepository(Path file) { this.file = file; }

    public List<Askable> loadOrSeed() throws IOException {
        if (!Files.exists(file)) {
            List<Askable> seed = List.of(
                    new TrueFalseCard("Java strings are immutable", true),
                    new ShortAnswerCard("Keyword for inheritance?", "extends"),
                    new ShortAnswerCard("Interface method set is called?", "API")
            );
            save(seed);
            return seed;
        }
        return load();
    }

    public List<Askable> load() throws IOException {
        List<Askable> cards = new ArrayList<>();
        for (String line : Files.readAllLines(file, StandardCharsets.UTF_8)) {
            if (line.isBlank() || line.startsWith("type,")) continue;
            String[] p = line.split(",", 3);
            if (p.length < 3) continue;
            if ("TF".equals(p[0])) cards.add(TrueFalseCard.fromCsv(p[1], p[2]));
            else if ("SA".equals(p[0])) cards.add(ShortAnswerCard.fromCsv(p[1], p[2]));
        }
        return cards;
    }

    public void save(List<Askable> cards) throws IOException {
        if (file.getParent() != null) Files.createDirectories(file.getParent());
        List<String> lines = new ArrayList<>();
        lines.add("type,prompt,answer");
        for (Askable card : cards) lines.add(card.toCsvRow());
        Files.write(file, lines, StandardCharsets.UTF_8);
    }
}
""",
)

w(
    main_java("10") / "ScoreHistory.java",
    """
package com.systemdr.quizdeck;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardOpenOption;
import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.List;

public final class ScoreHistory {
    private final Path file;

    public ScoreHistory(Path file) { this.file = file; }

    public void append(int percent) throws IOException {
        if (file.getParent() != null) Files.createDirectories(file.getParent());
        String line = LocalDateTime.now() + "," + percent + System.lineSeparator();
        Files.writeString(file, line, StandardCharsets.UTF_8, StandardOpenOption.CREATE, StandardOpenOption.APPEND);
    }

    public List<Integer> readPercents() throws IOException {
        if (!Files.exists(file)) return List.of();
        List<Integer> out = new ArrayList<>();
        for (String line : Files.readAllLines(file, StandardCharsets.UTF_8)) {
            String[] p = line.split(",");
            if (p.length >= 2) out.add(Integer.parseInt(p[1].trim()));
        }
        return out;
    }
}
""",
)

w(
    main_java("10") / "QuizService.java",
    """
package com.systemdr.quizdeck;

import java.util.List;

public final class QuizService {
    private QuizService() {}

    public static int percent(int correct, int total) {
        if (total <= 0) throw new IllegalArgumentException("total");
        return (int) Math.round((correct * 100.0) / total);
    }

    public static double average(List<Integer> scores) {
        if (scores == null || scores.isEmpty()) return 0;
        return scores.stream().mapToInt(i -> i).average().orElse(0);
    }
}
""",
)

w(
    main_java("10") / "QuizDeckApp.java",
    """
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
""",
)

w(
    test_java("10") / "CapstoneTest.java",
    """
package com.systemdr.quizdeck;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;
import java.nio.file.Path;
import java.util.List;
import static org.junit.jupiter.api.Assertions.*;

class CapstoneTest {
    @TempDir Path temp;

    @Test
    void repository_round_trip() throws Exception {
        CardRepository repo = new CardRepository(temp.resolve("deck.csv"));
        List<Askable> seed = repo.loadOrSeed();
        assertFalse(seed.isEmpty());
        List<Askable> again = new CardRepository(temp.resolve("deck.csv")).load();
        assertEquals(seed.size(), again.size());
    }

    @Test
    void score_history_appends() throws Exception {
        ScoreHistory history = new ScoreHistory(temp.resolve("scores.csv"));
        history.append(80);
        history.append(90);
        assertEquals(List.of(80, 90), history.readPercents());
        assertEquals(85.0, QuizService.average(history.readPercents()));
    }

    @Test
    void short_answer_check() {
        assertTrue(new ShortAnswerCard("q", "extends").check(" Extends "));
    }
}
""",
)

print("L05-L10 written")
