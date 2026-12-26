import csv
import os
import sys
from rag import search, ask

folder = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(folder, "questions.csv"), encoding="utf-8") as f:
    questions = list(csv.DictReader(f))

for k in [1, 3]:
    hits = 0
    total = 0
    for q in questions:
        if q["source"] == "none":
            continue
        total += 1
        sources = [c["source"] for c in search(q["question"], k)]
        if q["source"] in sources:
            hits += 1
        else:
            print("not found:", q["question"], sources)
    print(f"k={k}: {hits} of {total} correct")

# python evaluate.py answers
if "answers" in sys.argv:
    for q in questions:
        answer, _ = ask(q["question"])
        print()
        print("Question:", q["question"])
        print("Expected:", q["expected_answer"])
        print("Answer:  ", answer)
