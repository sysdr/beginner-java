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
        return value.replace("\\", "\\\\").replace(",", "\\,").replace("\n", "\\n");
    }

    private static String unescape(String value) {
        return value.replace("\\n", "\n").replace("\\,", ",").replace("\\\\", "\\");
    }

    private static String[] splitCsv(String line) {
        java.util.List<String> out = new java.util.ArrayList<>();
        StringBuilder cur = new StringBuilder();
        boolean esc = false;
        for (int i = 0; i < line.length(); i++) {
            char c = line.charAt(i);
            if (esc) { cur.append(c); esc = false; continue; }
            if (c == '\\') { esc = true; continue; }
            if (c == ',') { out.add(cur.toString()); cur.setLength(0); continue; }
            cur.append(c);
        }
        out.add(cur.toString());
        return out.toArray(String[]::new);
    }
}
