import json
import random
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

JSON_FILE = os.path.join(BASE_DIR, "data", "aptitude_questions.json")


def generate_aptitude_question(category):

    with open(JSON_FILE, "r", encoding="utf-8") as f:
        questions = json.load(f)

    filtered = [q for q in questions if q["category"] == category]

    return random.choice(filtered)