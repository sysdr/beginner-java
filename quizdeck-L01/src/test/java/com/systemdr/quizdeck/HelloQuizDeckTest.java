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
