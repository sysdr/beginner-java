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
