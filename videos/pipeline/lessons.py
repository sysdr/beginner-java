"""Scene + narration data for QuizDeck L01-L10 explainer videos (16:9)."""

FLOW = """
<svg viewBox="0 0 1100 520" xmlns="http://www.w3.org/2000/svg">
  <defs><marker id="ar" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#AEB8CE"/></marker></defs>
  <g class="node" id="n_spec"><rect x="40" y="200" width="200" height="100" rx="16"/><text x="140" y="245" text-anchor="middle">Spec</text><text x="140" y="275" text-anchor="middle" class="sub">goal</text></g>
  <g class="node" id="n_code"><rect x="300" y="200" width="200" height="100" rx="16"/><text x="400" y="245" text-anchor="middle">Code</text><text x="400" y="275" text-anchor="middle" class="sub">Java 17</text></g>
  <g class="node" id="n_build"><rect x="560" y="200" width="200" height="100" rx="16"/><text x="660" y="245" text-anchor="middle">Maven</text><text x="660" y="275" text-anchor="middle" class="sub">test / run</text></g>
  <g class="node" id="n_demo"><rect x="820" y="200" width="220" height="100" rx="16"/><text x="930" y="245" text-anchor="middle">Demo</text><text x="930" y="275" text-anchor="middle" class="sub">verify</text></g>
  <line class="edge" x1="240" y1="250" x2="290" y2="250" marker-end="url(#ar)"/>
  <line class="edge" x1="500" y1="250" x2="550" y2="250" marker-end="url(#ar)"/>
  <line class="edge" x1="760" y1="250" x2="810" y2="250" marker-end="url(#ar)"/>
</svg>
"""

STACK = """
<svg viewBox="0 0 1100 520" xmlns="http://www.w3.org/2000/svg">
  <g class="node" id="n_src"><rect x="120" y="80" width="280" height="90" rx="16"/><text x="260" y="135" text-anchor="middle">.java source</text></g>
  <g class="node" id="n_javac"><rect x="120" y="210" width="280" height="90" rx="16"/><text x="260" y="265" text-anchor="middle">javac / Maven</text></g>
  <g class="node" id="n_class"><rect x="120" y="340" width="280" height="90" rx="16"/><text x="260" y="395" text-anchor="middle">.class bytecode</text></g>
  <g class="node" id="n_jvm"><rect x="560" y="180" width="400" height="160" rx="18"/><text x="760" y="250" text-anchor="middle">JVM</text><text x="760" y="290" text-anchor="middle" class="sub">runs your program</text></g>
  <line class="edge" x1="260" y1="170" x2="260" y2="210"/>
  <line class="edge" x1="260" y1="300" x2="260" y2="340"/>
  <line class="edge" x1="400" y1="385" x2="560" y2="280"/>
</svg>
"""

MENU = """
<svg viewBox="0 0 1100 520" xmlns="http://www.w3.org/2000/svg">
  <g class="node" id="n_menu"><rect x="400" y="40" width="280" height="90" rx="16"/><text x="540" y="95" text-anchor="middle">MENU</text></g>
  <g class="node" id="n_drill"><rect x="80" y="260" width="280" height="90" rx="16"/><text x="220" y="315" text-anchor="middle">DRILL</text></g>
  <g class="node" id="n_goal"><rect x="400" y="260" width="280" height="90" rx="16"/><text x="540" y="315" text-anchor="middle">SHOW GOAL</text></g>
  <g class="node" id="n_exit"><rect x="720" y="260" width="280" height="90" rx="16"/><text x="860" y="315" text-anchor="middle">EXIT</text></g>
  <line class="edge" x1="450" y1="130" x2="220" y2="260"/>
  <line class="edge" x1="540" y1="130" x2="540" y2="260"/>
  <line class="edge" x1="630" y1="130" x2="860" y2="260"/>
  <line class="edge" x1="220" y1="350" x2="450" y2="130"/>
</svg>
"""

OOP = """
<svg viewBox="0 0 1100 520" xmlns="http://www.w3.org/2000/svg">
  <g class="node" id="n_class"><rect x="80" y="160" width="280" height="160" rx="18"/><text x="220" y="220" text-anchor="middle">Card</text><text x="220" y="260" text-anchor="middle" class="sub">blueprint</text></g>
  <g class="node" id="n_o1"><rect x="480" y="80" width="240" height="120" rx="16"/><text x="600" y="135" text-anchor="middle">card A</text><text x="600" y="170" text-anchor="middle" class="sub">heap</text></g>
  <g class="node" id="n_o2"><rect x="480" y="280" width="240" height="120" rx="16"/><text x="600" y="335" text-anchor="middle">card B</text><text x="600" y="370" text-anchor="middle" class="sub">heap</text></g>
  <g class="node" id="n_deck"><rect x="800" y="180" width="220" height="120" rx="16"/><text x="910" y="235" text-anchor="middle">Deck</text><text x="910" y="270" text-anchor="middle" class="sub">owns cards</text></g>
  <line class="edge" x1="360" y1="220" x2="480" y2="140"/>
  <line class="edge" x1="360" y1="260" x2="480" y2="340"/>
  <line class="edge" x1="720" y1="140" x2="800" y2="220"/>
  <line class="edge" x1="720" y1="340" x2="800" y2="260"/>
</svg>
"""

POLY = """
<svg viewBox="0 0 1100 520" xmlns="http://www.w3.org/2000/svg">
  <g class="node" id="n_iface"><rect x="360" y="40" width="360" height="100" rx="18"/><text x="540" y="100" text-anchor="middle">Askable</text></g>
  <g class="node" id="n_mcq"><rect x="120" y="260" width="300" height="110" rx="16"/><text x="270" y="310" text-anchor="middle">McqCard</text><text x="270" y="345" text-anchor="middle" class="sub">check()</text></g>
  <g class="node" id="n_tf"><rect x="660" y="260" width="300" height="110" rx="16"/><text x="810" y="310" text-anchor="middle">TrueFalseCard</text><text x="810" y="345" text-anchor="middle" class="sub">check()</text></g>
  <g class="node" id="n_engine"><rect x="360" y="420" width="360" height="80" rx="16"/><text x="540" y="470" text-anchor="middle">DrillEngine</text></g>
  <line class="edge" x1="450" y1="140" x2="270" y2="260"/>
  <line class="edge" x1="630" y1="140" x2="810" y2="260"/>
  <line class="edge" x1="270" y1="370" x2="480" y2="420"/>
  <line class="edge" x1="810" y1="370" x2="600" y2="420"/>
</svg>
"""

CSV = """
<svg viewBox="0 0 1100 520" xmlns="http://www.w3.org/2000/svg">
  <g class="node" id="n_app"><rect x="80" y="180" width="260" height="120" rx="16"/><text x="210" y="235" text-anchor="middle">QuizDeck</text><text x="210" y="270" text-anchor="middle" class="sub">app</text></g>
  <g class="node" id="n_store"><rect x="420" y="180" width="260" height="120" rx="16"/><text x="550" y="235" text-anchor="middle">CsvStore</text><text x="550" y="270" text-anchor="middle" class="sub">load / save</text></g>
  <g class="node" id="n_disk"><rect x="760" y="180" width="260" height="120" rx="16"/><text x="890" y="235" text-anchor="middle">cards.csv</text><text x="890" y="270" text-anchor="middle" class="sub">disk</text></g>
  <line class="edge" x1="340" y1="240" x2="420" y2="240"/>
  <line class="edge" x1="680" y1="240" x2="760" y2="240"/>
</svg>
"""

ARCH = """
<svg viewBox="0 0 1100 520" xmlns="http://www.w3.org/2000/svg">
  <g class="node" id="n_cli"><rect x="400" y="30" width="280" height="80" rx="16"/><text x="540" y="80" text-anchor="middle">CLI App</text></g>
  <g class="node" id="n_svc"><rect x="80" y="180" width="280" height="90" rx="16"/><text x="220" y="235" text-anchor="middle">QuizService</text></g>
  <g class="node" id="n_repo"><rect x="400" y="180" width="280" height="90" rx="16"/><text x="540" y="235" text-anchor="middle">CardRepository</text></g>
  <g class="node" id="n_hist"><rect x="720" y="180" width="280" height="90" rx="16"/><text x="860" y="235" text-anchor="middle">ScoreHistory</text></g>
  <g class="node" id="n_csv"><rect x="250" y="360" width="280" height="90" rx="16"/><text x="390" y="415" text-anchor="middle">deck.csv</text></g>
  <g class="node" id="n_scores"><rect x="560" y="360" width="280" height="90" rx="16"/><text x="700" y="415" text-anchor="middle">scores.csv</text></g>
  <line class="edge" x1="480" y1="110" x2="220" y2="180"/>
  <line class="edge" x1="540" y1="110" x2="540" y2="180"/>
  <line class="edge" x1="600" y1="110" x2="860" y2="180"/>
  <line class="edge" x1="500" y1="270" x2="390" y2="360"/>
  <line class="edge" x1="860" y1="270" x2="700" y2="360"/>
</svg>
"""


def lesson(num, skill, footer, diagram, scenes):
    import re

    slug_skill = re.sub(r"[^a-z0-9]+", "-", skill.lower()).strip("-")
    return {
        "num": num,
        "skill": skill,
        "slug": f"quizdeck-{slug_skill}",
        "footer": footer,
        "diagram": diagram,
        "scenes": scenes,
    }


LESSONS = [
    lesson(
        "01",
        "Setup, Git & Run",
        "QuizDeck L01",
        STACK,
        [
            {
                "title": "Lesson <em>01</em>: Setup, Git &amp; Run",
                "caption": "No reproducible build → <b>no team</b>.",
                "card": '<span class="c">// today</span>\nJDK 17 → Git clone\nmvn test → exec:java',
                "active": ["n_src"],
                "say": "Welcome to Hands-on Coding Beginner Java by Systemdr. Lesson one: setup, Git, and run. If you cannot reproduce the build, you cannot collaborate.",
            },
            {
                "title": "Source → bytecode → <em>JVM</em>",
                "caption": "Trust the <b>CLI</b>, not only the IDE button.",
                "card": '<span class="k">java</span> -version\n<span class="k">mvn</span> -pl quizdeck-L01 test',
                "active": ["n_src", "n_javac", "n_class", "n_jvm"],
                "say": "Java source compiles to bytecode, then the JVM runs it. In this course the command line is the source of truth.",
            },
            {
                "title": "Get the <em>code</em>",
                "caption": "Clone → open <b>quizdeck-L01</b>",
                "card": "git clone &lt;repo&gt;\ncd beginner-java\nmvn -pl quizdeck-L01 test",
                "active": ["n_javac"],
                "say": "Clone the GitHub repository, open quizdeck L zero one, and run Maven test until it is green.",
            },
            {
                "title": "Hello <em>QuizDeck</em>",
                "caption": "Greeting + Java version = toolchain proof",
                "card": '<span class="k">public class</span> HelloQuizDeck {\n  greeting(<span class="s">"Ada"</span>);\n}',
                "active": ["n_jvm"],
                "say": "Hello QuizDeck prints a welcome line and the Java version. That proves your toolchain works end to end.",
            },
            {
                "title": "Break it, then <em>fix</em>",
                "caption": "Read the error. Fix. Re-run tests.",
                "card": "mvn -pl quizdeck-L01 test\nmvn -pl quizdeck-L01 exec:java",
                "active": ["n_class", "n_jvm"],
                "say": "If a test fails, read the message, fix the code, and re-run. Definition of done: tests green and the app runs.",
            },
            {
                "title": "Next: Types &amp; <em>I/O</em>",
                "caption": "Follow for Lesson <b>02</b>",
                "card": '<span class="c">// tomorrow</span>\nSessionConfig\nInputParsers',
                "active": [],
                "end": True,
                "say": "Next lesson: types and console input as we shape the QuizDeck session. Systemdr, systemdrd.com.",
            },
        ],
    ),
    lesson(
        "02",
        "Types & Console I/O",
        "QuizDeck L02",
        FLOW,
        [
            {
                "title": "Lesson <em>02</em>: Types &amp; I/O",
                "caption": "Bad parsing is a <b>production</b> incident.",
                "card": "String name\nint goalMinutes",
                "active": ["n_spec"],
                "say": "Lesson two: types and console I/O. Bad parsing is how small programs become production incidents.",
            },
            {
                "title": "Input → typed <em>values</em>",
                "caption": "Validate before you <b>trust</b> the value.",
                "card": "requireName(raw)\nrequireGoalMinutes(raw)",
                "active": ["n_spec", "n_code"],
                "say": "We parse a learner name and a daily goal in minutes, then reject blank or out-of-range input.",
            },
            {
                "title": "Pure parsers, <em>testable</em>",
                "caption": "Keep Scanner at the edge",
                "card": '<span class="k">assertEquals</span>(25,\n  requireGoalMinutes(<span class="s">"25"</span>));',
                "active": ["n_code", "n_build"],
                "say": "Parsers are pure functions so JUnit can specify correct behavior without the console.",
            },
            {
                "title": "Run the <em>session</em>",
                "caption": "Name + goal → SessionConfig summary",
                "card": "mvn -pl quizdeck-L02 test\nmvn -pl quizdeck-L02 exec:java",
                "active": ["n_build", "n_demo"],
                "say": "Run the tests, then the app. Enter a name and goal, and see the session summary.",
            },
            {
                "title": "Next: <em>menus</em> &amp; loops",
                "caption": "Control flow becomes product UX",
                "card": '<span class="c">// L03</span>\nMenuAction\nwhile (running)',
                "active": [],
                "end": True,
                "say": "Next: decisions and loops as we build QuizDeck's main menu. Systemdr, Inc.",
            },
        ],
    ),
    lesson(
        "03",
        "Decisions & Loops",
        "QuizDeck L03",
        MENU,
        [
            {
                "title": "Lesson <em>03</em>: Decisions &amp; Loops",
                "caption": "Menus <b>are</b> the CLI UX.",
                "card": "1) Start drill\n2) Show goal\n3) Exit",
                "active": ["n_menu"],
                "say": "Lesson three: decisions and loops. For a CLI tool, the menu is the user experience.",
            },
            {
                "title": "State machine: MENU ⇄ <em>DRILL</em>",
                "caption": "Invalid input must not crash",
                "card": "MenuAction.fromInput(raw)\nswitch (action)",
                "active": ["n_menu", "n_drill", "n_goal", "n_exit"],
                "say": "Model the app as a small state machine: menu, drill, show goal, or exit. Invalid choices print a hint and loop.",
            },
            {
                "title": "Early returns beat <em>nesting</em>",
                "caption": "Keep branches shallow",
                "card": "case INVALID ->\n  print(\"choose 1-3\")",
                "active": ["n_menu"],
                "say": "Prefer shallow branches and clear enum actions over nested if soup.",
            },
            {
                "title": "Demo the <em>paths</em>",
                "caption": "Happy path, bad choice, clean exit",
                "card": "mvn -pl quizdeck-L03 test\nmvn -pl quizdeck-L03 exec:java",
                "active": ["n_drill", "n_exit"],
                "say": "Run tests, then demo a drill, an invalid choice, and a clean exit.",
            },
            {
                "title": "Next: <em>methods</em>",
                "caption": "Thin main, testable seams",
                "card": "ScoreCalculator\nDrillEngine",
                "active": [],
                "end": True,
                "say": "Next lesson extracts methods so scoring is unit-tested. Systemdr.",
            },
        ],
    ),
    lesson(
        "04",
        "Methods & Testing Seams",
        "QuizDeck L04",
        FLOW,
        [
            {
                "title": "Lesson <em>04</em>: Methods",
                "caption": "Untestable <b>main</b> is a trap.",
                "card": "percent(correct, total)\nlabel(percent)",
                "active": ["n_spec"],
                "say": "Lesson four: methods and testing seams. An untestable main method is how juniors get stuck.",
            },
            {
                "title": "Extract <em>ScoreCalculator</em>",
                "caption": "Pure functions → clear JUnit specs",
                "card": '<span class="k">return</span> Math.round(\n  correct * 100.0 / total);',
                "active": ["n_code"],
                "say": "Extract ScoreCalculator and DrillEngine so scoring logic is pure and table-tested.",
            },
            {
                "title": "Failing test <em>first</em>",
                "caption": "TDD-lite: red → green → refactor",
                "card": "assertEquals(67,\n  percent(2, 3));",
                "active": ["n_build"],
                "say": "Write or watch a failing assertion, implement the method, then watch the bar go green.",
            },
            {
                "title": "Run the <em>drill</em>",
                "caption": "Thin main only wires I/O",
                "card": "mvn -pl quizdeck-L04 test\nmvn -pl quizdeck-L04 exec:java",
                "active": ["n_demo"],
                "say": "Main only asks questions and prints the labeled score. Domain logic lives in methods.",
            },
            {
                "title": "Next: <em>collections</em>",
                "caption": "Question bank in memory",
                "card": "ArrayList&lt;Item&gt;\naverage / highest",
                "active": [],
                "end": True,
                "say": "Next: ArrayList-powered question banks. Systemdr, Inc.",
            },
        ],
    ),
    lesson(
        "05",
        "Arrays & ArrayList",
        "QuizDeck L05",
        FLOW,
        [
            {
                "title": "Lesson <em>05</em>: Collections",
                "caption": "Business data is almost always a <b>list</b>.",
                "card": "QuestionBank bank =\n  new QuestionBank();",
                "active": ["n_spec"],
                "say": "Lesson five: arrays and ArrayList. Almost all business data is a list.",
            },
            {
                "title": "Growable <em>question bank</em>",
                "caption": "Add cards, snapshot safely",
                "card": "bank.add(prompt, answer);\nbank.snapshot();",
                "active": ["n_code"],
                "say": "QuestionBank stores items in an ArrayList and returns an unmodifiable snapshot for drilling.",
            },
            {
                "title": "Edge cases in <em>tests</em>",
                "caption": "Empty list: average zero, highest throws",
                "card": "averageScore(List.of()) → 0\nhighest(empty) → error",
                "active": ["n_build"],
                "say": "Encode empty-list behavior in tests so stats never silently lie.",
            },
            {
                "title": "Demo stats",
                "caption": "Score this run, show average and high",
                "card": "mvn -pl quizdeck-L05 test\nmvn -pl quizdeck-L05 exec:java",
                "active": ["n_demo"],
                "say": "Run the drill and print this run percent, average, and highest.",
            },
            {
                "title": "Next: real <em>objects</em>",
                "caption": "Card, Deck, Attempt",
                "card": '<span class="k">new</span> Card(...)\n<span class="k">new</span> Deck("Java")',
                "active": [],
                "end": True,
                "say": "Next we model the domain with classes and objects. Systemdr.",
            },
        ],
    ),
    lesson(
        "06",
        "Classes & Objects",
        "QuizDeck L06",
        OOP,
        [
            {
                "title": "Lesson <em>06</em>: Objects",
                "caption": "Classes are how teams share a <b>language</b>.",
                "card": "Card / Deck / Attempt",
                "active": ["n_class"],
                "say": "Lesson six: classes and objects. Classes give your team a shared domain language.",
            },
            {
                "title": "Blueprint vs <em>instances</em>",
                "caption": "One class, many heap objects",
                "card": "card.matches(attempt)\ndeck.cards() // unmodifiable",
                "active": ["n_class", "n_o1", "n_o2"],
                "say": "Card is the blueprint. Each instance on the heap holds its own prompt and answer.",
            },
            {
                "title": "Encapsulation",
                "caption": "Do not leak mutable internals",
                "card": "deck.cards()\n // UnsupportedOperation",
                "active": ["n_deck"],
                "say": "Deck returns an unmodifiable list so callers cannot corrupt the collection by accident.",
            },
            {
                "title": "Demo object <em>drill</em>",
                "caption": "Attempts record correct or not",
                "card": "mvn -pl quizdeck-L06 test\nmvn -pl quizdeck-L06 exec:java",
                "active": ["n_o1", "n_deck"],
                "say": "Run the object drill and see attempts scored against each card.",
            },
            {
                "title": "Next: <em>polymorphism</em>",
                "caption": "One engine, many card types",
                "card": "interface Askable",
                "active": [],
                "end": True,
                "say": "Next: interfaces so MCQ and true false share one drill engine. Systemdr.",
            },
        ],
    ),
    lesson(
        "07",
        "Interfaces & Polymorphism",
        "QuizDeck L07",
        POLY,
        [
            {
                "title": "Lesson <em>07</em>: Polymorphism",
                "caption": "Extend without a <b>rewrite</b>.",
                "card": "<span class=\"k\">interface</span> Askable {\n  prompt(); check();\n}",
                "active": ["n_iface"],
                "say": "Lesson seven: interfaces and polymorphism. Depend on a contract so new card types do not rewrite the engine.",
            },
            {
                "title": "MCQ + True/False",
                "caption": "Same drill loop, different check()",
                "card": "McqCard\nTrueFalseCard",
                "active": ["n_mcq", "n_tf"],
                "say": "McqCard and TrueFalseCard both implement Askable with their own prompt and check logic.",
            },
            {
                "title": "Engine depends on <em>abstraction</em>",
                "caption": "Avoid instanceof soup",
                "card": "for (Askable c : cards)\n  c.check(answer)",
                "active": ["n_engine", "n_iface"],
                "say": "The drill grades through the interface. No instanceof soup required.",
            },
            {
                "title": "Demo mixed <em>deck</em>",
                "caption": "One loop, two behaviors",
                "card": "mvn -pl quizdeck-L07 test\nmvn -pl quizdeck-L07 exec:java",
                "active": ["n_engine"],
                "say": "Run tests and demo a mixed deck graded in one loop.",
            },
            {
                "title": "Next: <em>exceptions</em>",
                "caption": "Failure as a feature",
                "card": "EmptyDeckException\nrecover in CLI",
                "active": [],
                "end": True,
                "say": "Next we treat failure as a feature with exceptions and recovery. Systemdr, Inc.",
            },
        ],
    ),
    lesson(
        "08",
        "Exceptions & Recovery",
        "QuizDeck L08",
        FLOW,
        [
            {
                "title": "Lesson <em>08</em>: Exceptions",
                "caption": "Happy-path-only software is not <b>shippable</b>.",
                "card": "QuizDeckException\nEmptyDeckException",
                "active": ["n_spec"],
                "say": "Lesson eight: exceptions and recovery. Happy path only software is not shippable.",
            },
            {
                "title": "Validate at the <em>edge</em>",
                "caption": "Domain throws, CLI recovers",
                "card": "parseMenuChoice(raw)\nrequireNotEmpty()",
                "active": ["n_code"],
                "say": "Validate menu choices and empty decks in the domain, then catch at the CLI edge with a clear message.",
            },
            {
                "title": "Never swallow errors",
                "caption": "Users see messages, not stack traces",
                "card": "catch (QuizDeckException ex)\n  print(ex.getMessage())",
                "active": ["n_build"],
                "say": "Catch QuizDeckException, show a recoverable message, and keep the loop alive.",
            },
            {
                "title": "Demo recovery",
                "caption": "Bad menu and empty deck paths",
                "card": "mvn -pl quizdeck-L08 test\nmvn -pl quizdeck-L08 exec:java",
                "active": ["n_demo"],
                "say": "Demo invalid menu input and the empty deck path, then exit cleanly.",
            },
            {
                "title": "Next: <em>CSV</em> persistence",
                "caption": "Memory dies when the process exits",
                "card": "CsvCardStore.save / load",
                "active": [],
                "end": True,
                "say": "Next lesson saves the deck to CSV so data survives restart. Systemdr.",
            },
        ],
    ),
    lesson(
        "09",
        "Packages & CSV Persistence",
        "QuizDeck L09",
        CSV,
        [
            {
                "title": "Lesson <em>09</em>: CSV Persistence",
                "caption": "Process memory is not a <b>database</b>.",
                "card": "data/cards.csv",
                "active": ["n_app"],
                "say": "Lesson nine: packages and CSV persistence. Process memory disappears when the app exits.",
            },
            {
                "title": "App → store → <em>disk</em>",
                "caption": "Round-trip must be tested",
                "card": "CsvCardStore.save(file, cards)\nCsvCardStore.load(file)",
                "active": ["n_app", "n_store", "n_disk"],
                "say": "CsvCardStore writes cards atomically and loads them back. A temp-dir round trip test locks the contract.",
            },
            {
                "title": "Restart demo",
                "caption": "Run once to seed, run again to load",
                "card": "mvn -pl quizdeck-L09 test\nmvn -pl quizdeck-L09 exec:java",
                "active": ["n_disk"],
                "say": "First run seeds cards.csv. Second run loads the same cards from disk.",
            },
            {
                "title": "Packages",
                "caption": "com.systemdr.quizdeck",
                "card": "package com.systemdr.quizdeck;",
                "active": ["n_store"],
                "say": "All course code lives under the Systemdr QuizDeck package namespace.",
            },
            {
                "title": "Next: <em>capstone</em> release",
                "caption": "Ship QuizDeck end to end",
                "card": "CardRepository\nScoreHistory",
                "active": [],
                "end": True,
                "say": "Final lesson: polish QuizDeck into a releasable capstone. Systemdr, Inc.",
            },
        ],
    ),
    lesson(
        "10",
        "Ship QuizDeck Capstone",
        "QuizDeck L10",
        ARCH,
        [
            {
                "title": "Lesson <em>10</em>: Ship QuizDeck",
                "caption": "Done means <b>someone else</b> can run it.",
                "card": "Take quiz\nScore history\nCSV deck",
                "active": ["n_cli"],
                "say": "Lesson ten: ship the QuizDeck capstone. Done means someone else can clone, build, and run it.",
            },
            {
                "title": "Architecture one-pager",
                "caption": "CLI → services → CSV files",
                "card": "QuizService\nCardRepository\nScoreHistory",
                "active": ["n_cli", "n_svc", "n_repo", "n_hist"],
                "say": "The CLI wires QuizService, CardRepository, and ScoreHistory. Persistence is plain CSV.",
            },
            {
                "title": "Cold clone verify",
                "caption": "mvn test must stay green",
                "card": "mvn -pl quizdeck-L10 test\nmvn -pl quizdeck-L10 exec:java",
                "active": ["n_csv", "n_scores"],
                "say": "Verify on a clean path: Maven test green, take a quiz, then show score history after restart.",
            },
            {
                "title": "Portfolio ready",
                "caption": "Tag v1.0 and demo in under five minutes",
                "card": "git tag v1.0\nREADME + DEMO.md",
                "active": ["n_cli"],
                "say": "Tag a release, keep README commands honest, and keep the demo under five minutes.",
            },
            {
                "title": "You built <em>QuizDeck</em>",
                "caption": "Systemdr · Hands-on Coding Beginner Java",
                "card": "Follow @SystemDR\nsystemdrd.com",
                "active": [],
                "end": True,
                "say": "You built QuizDeck across ten lessons. Follow Systemdr for the next hands-on build. systemdrd.com.",
            },
        ],
    ),
]
