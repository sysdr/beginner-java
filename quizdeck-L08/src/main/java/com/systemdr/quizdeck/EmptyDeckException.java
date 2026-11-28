package com.systemdr.quizdeck;

public final class EmptyDeckException extends QuizDeckException {
    public EmptyDeckException() { super("Deck has no cards"); }
}
