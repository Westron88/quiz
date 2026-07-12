# questions.py — All quiz questions and answers

import random

# ══════════════════════════════════════════════════════════════════════════════
# MATH
# ══════════════════════════════════════════════════════════════════════════════

QUESTIONS_MATH_EASY = [
    {"q": "2 + 2 = ?",                          "a": "4"},
    {"q": "10 - 3 = ?",                          "a": "7"},
    {"q": "5 * 3 = ?",                           "a": "15"},
    {"q": "20 / 4 = ?",                          "a": "5"},
    {"q": "How many sides does a triangle have?", "a": "3"},
]

QUESTIONS_MATH_MEDIUM = [
    {"q": "12 * 12 = ?",                                    "a": "144"},
    {"q": "Square root of 81 = ?",                          "a": "9"},
    {"q": "What is 15% of 200?",                            "a": "30"},
    {"q": "2 to the power of 8 = ?",                        "a": "256"},
    {"q": "How many degrees in a right angle?",             "a": "90"},
    {"q": "What is 7 * 8?",                                  "a": "56"},
    {"q": "100 / 4 = ?",                                     "a": "25"},
    {"q": "What is the perimeter of a square with side 5?", "a": "20"},
    {"q": "3 squared + 4 squared = ?",                      "a": "25"},
    {"q": "What is 1000 - 337?",                             "a": "663"},
]

QUESTIONS_MATH_HARD = [
    {"q": "What is 17 * 13?",                                        "a": "221"},
    {"q": "Square root of 169 = ?",                                  "a": "13"},
    {"q": "What is 2 to the power of 10?",                           "a": "1024"},
    {"q": "What is 144 / 12?",                                       "a": "12"},
    {"q": "How many degrees in a full circle?",                      "a": "360"},
    {"q": "What is 25% of 480?",                                     "a": "120"},
    {"q": "What is the sum of angles in a triangle?",                "a": "180"},
    {"q": "What is 9 * 9 * 9?",                                      "a": "729"},
    {"q": "If x + 15 = 40, what is x?",                              "a": "25"},
    {"q": "What is the LCM of 4 and 6?",                             "a": "12"},
    {"q": "How many prime numbers are between 1 and 10?",            "a": "4"},
    {"q": "What is 3/4 as a decimal?",                               "a": "0.75"},
    {"q": "What is 111 * 11?",                                       "a": "1221"},
    {"q": "What is the square root of 225?",                         "a": "15"},
    {"q": "What is 1000 / 8?",                                       "a": "125"},
]

# ══════════════════════════════════════════════════════════════════════════════
# PC COMPONENTS
# ══════════════════════════════════════════════════════════════════════════════

QUESTIONS_PC_EASY = [
    {"q": "What part of the PC is the 'brain'?",                      "a": "cpu"},
    {"q": "What component stores your files and games?",              "a": "hdd"},
    {"q": "What component shows pictures on the monitor?",            "a": "gpu"},
    {"q": "What do you use to type on a computer?",                    "a": "keyboard"},
    {"q": "What do you use to click and move the cursor?",             "a": "mouse"},
    {"q": "What part of the PC do you look at to see things?",         "a": "monitor"},
    {"q": "What gives power to all the parts in the PC?",              "a": "psu"},
    {"q": "What do you call the box that holds all PC parts?",         "a": "case"},
    {"q": "What do you plug headphones into?",                         "a": "motherboard"},
    {"q": "What spins to keep the PC cool?",                           "a": "fan"},
]

QUESTIONS_PC_MEDIUM = [
    {"q": "What component is used for gaming graphics?",              "a": "gpu"},
    {"q": "What component supplies power to the PC?",                 "a": "psu"},
    {"q": "What is the main circuit board called?",                   "a": "motherboard"},
    {"q": "What part cools down the CPU?",                            "a": "heatsink"},
    {"q": "What does RGB usually mean on PC parts?",                  "a": "lighting"},
    {"q": "What stores your data even when the PC is off?",          "a": "hdd"},
    {"q": "What spins inside a fan to create airflow?",              "a": "blades"},
    {"q": "What plugs into the PSU to power the GPU?",               "a": "cable"},
    {"q": "What do you call a PC's memory for open programs?",       "a": "ram"},
    {"q": "What connects all parts together inside the case?",       "a": "wires"},
]

QUESTIONS_PC_HARD = [
    {"q": "Which company makes the Ryzen CPU line?",                   "a": "amd"},
    {"q": "Which company makes the GeForce GPU line?",                 "a": "nvidia"},
    {"q": "What is the term for running a CPU faster than rated?",     "a": "overclocking"},
    {"q": "What is thermal paste used for?",                           "a": "cooling"},
    {"q": "What component manages airflow and cooling in a case?",     "a": "fan"},
    {"q": "What is a CPU's processing unit called?",                   "a": "core"},
    {"q": "What type of storage is faster, SSD or HDD?",               "a": "ssd"},
    {"q": "What part of the PC boots up first?",                       "a": "bios"},
    {"q": "What do you call extra memory for graphics?",               "a": "vram"},
    {"q": "What slot is used to connect a graphics card?",             "a": "pcie"},
]

# ══════════════════════════════════════════════════════════════════════════════
# ALL QUESTIONS COMBINED (shuffled)
# ══════════════════════════════════════════════════════════════════════════════

def _make_all_questions():
    all_q = (
        QUESTIONS_MATH_EASY   +
        QUESTIONS_MATH_MEDIUM +
        QUESTIONS_MATH_HARD   +
        QUESTIONS_PC_EASY     +
        QUESTIONS_PC_MEDIUM   +
        QUESTIONS_PC_HARD
    )
    shuffled = all_q[:]
    random.shuffle(shuffled)
    return shuffled


def _make_hardcore_questions():
    hardcore_q = QUESTIONS_MATH_HARD + QUESTIONS_PC_HARD
    shuffled = hardcore_q[:]
    random.shuffle(shuffled)
    return shuffled

# ══════════════════════════════════════════════════════════════════════════════
# CONFIG
# ══════════════════════════════════════════════════════════════════════════════

PASSING_PERCENT     = 50
TIME_LIMIT          = 10   # seconds per question (used in normal mode only)
TIME_LIMIT_HARDCORE = 5    # seconds per question in hardcore mode

# Subject -> Difficulty -> question list
SUBJECT_QUESTIONS = {
    "math": {
        "easy":   QUESTIONS_MATH_EASY,
        "medium": QUESTIONS_MATH_MEDIUM,
        "hard":   QUESTIONS_MATH_HARD,
    },
    "english": {
        "easy":   QUESTIONS_PC_EASY,
        "medium": QUESTIONS_PC_MEDIUM,
        "hard":   QUESTIONS_PC_HARD,
    },
    # Special "all" subject — regenerated fresh each time via make_all_questions()
}

def make_all_questions():
    """Return a freshly shuffled list of every question from all subjects/difficulties."""
    return _make_all_questions()


def make_hardcore_questions():
    """Return a freshly shuffled list of every HARD question from both subjects."""
    return _make_hardcore_questions()