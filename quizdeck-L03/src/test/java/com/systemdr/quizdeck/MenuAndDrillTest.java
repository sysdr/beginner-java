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
