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
