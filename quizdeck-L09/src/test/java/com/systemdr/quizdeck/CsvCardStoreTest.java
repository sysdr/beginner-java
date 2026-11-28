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
