package com.systemdr.quizdeck;

public interface Askable {
    String prompt();
    boolean check(String answer);
    String toCsvRow();
}
