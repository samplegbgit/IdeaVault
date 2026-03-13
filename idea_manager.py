import json
import os

FILE = "ideas.json"


def load_ideas():
    if not os.path.exists(FILE):
        return []

    with open(FILE, "r") as f:
        return json.load(f)


def save_ideas(ideas):
    with open(FILE, "w") as f:
        json.dump(ideas, f, indent=4)


def add_idea(title, description):
    ideas = load_ideas()

    idea = {
        "title": title,
        "description": description
    }

    ideas.append(idea)

    save_ideas(ideas)


def list_ideas():

    ideas = load_ideas()

    if not ideas:
        print("No ideas stored.")
        return

    for i, idea in enumerate(ideas, 1):

        print(f"\n{i}. {idea['title']}")
        print(idea['description'])