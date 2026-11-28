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
