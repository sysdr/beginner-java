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
