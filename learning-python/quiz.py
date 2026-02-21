#!/usr/bin/env python3
"""Simple interactive quiz program.

Run normally to answer interactively:
    python3 learning-python/quiz.py

Run with `--auto` to auto-answer correctly (used for automated testing):
    python3 learning-python/quiz.py --auto
"""
import random
import sys

QUESTIONS = [
    {
        "question": "What is the output of `len([1, 2, 3])`?",
        "options": {"A": "2", "B": "3", "C": "1", "D": "Error"},
        "answer": "B",
    },
    {
        "question": "Which keyword starts a function definition in Python?",
        "options": {"A": "func", "B": "define", "C": "def", "D": "function"},
        "answer": "C",
    },
    {
        "question": "What data type is `{'a': 1, 'b': 2}`?",
        "options": {"A": "list", "B": "tuple", "C": "set", "D": "dict"},
        "answer": "D",
    },
    {
        "question": "Which operator is used for exponentiation in Python?",
        "options": {"A": "^", "B": "**", "C": "pow", "D": "%%"},
        "answer": "B",
    },
    {
        "question": "What does `str.split()` return by default?",
        "options": {"A": "A list of substrings", "B": "A single string", "C": "A tuple", "D": "A dict"},
        "answer": "A",
    },
    {
        "question": "Which built-in function returns the memory address of an object?",
        "options": {"A": "id()", "B": "addr()", "C": "memory()", "D": "ref()"},
        "answer": "A",
    },
    {
        "question": "What is the boolean value of an empty list `[]`?",
        "options": {"A": "True", "B": "False", "C": "None", "D": "0"},
        "answer": "B",
    },
    {
        "question": "How do you write a comment in Python?",
        "options": {"A": "// comment", "B": "<!-- comment -->", "C": "# comment", "D": "/* comment */"},
        "answer": "C",
    },
]


def ask_question(q, auto_answer=None):
    print()
    print(q["question"])
    for key, val in sorted(q["options"].items()):
        print(f"  {key}. {val}")

    if auto_answer is not None:
        print(f"Auto-answer: {auto_answer}")
        return auto_answer.upper()

    while True:
        ans = input("Your answer (A/B/C/D): ").strip().upper()
        if ans in q["options"]:
            return ans
        print("Please enter A, B, C, or D.")


def run_quiz(auto=False):
    questions = QUESTIONS.copy()
    random.shuffle(questions)
    score = 0

    if auto:
        # Auto-answers with the correct answers for testing
        answers = [q["answer"] for q in questions]
    else:
        answers = [None] * len(questions)

    for i, q in enumerate(questions, start=1):
        print(f"Question {i} of {len(questions)}")
        user_ans = ask_question(q, auto_answer=answers[i - 1] if auto else None)
        if user_ans == q["answer"]:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong. Correct answer: {q['answer']}")

    pct = score / len(questions) * 100
    print()
    print(f"You scored {score}/{len(questions)} ({pct:.1f}%)")
    return score


def main():
    auto = "--auto" in sys.argv
    print("Welcome to the Python quiz!")
    if auto:
        print("Running in auto-test mode (answers will be correct).")
    try:
        run_quiz(auto=auto)
    except (KeyboardInterrupt, EOFError):
        print("\nQuiz aborted.")


if __name__ == "__main__":
    main()
