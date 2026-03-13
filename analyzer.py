import nltk
from idea_manager import load_ideas


def innovation_score(text):

    words = nltk.word_tokenize(text)

    tech_words = [
        "ai","blockchain","automation",
        "robotics","data","analytics",
        "machine","learning","climate",
        "iot","cloud"
    ]

    score = 0

    for word in words:

        if word.lower() in tech_words:
            score += 2
        else:
            score += 0.5

    return round(score,2)


def analyze_ideas():

    ideas = load_ideas()

    if not ideas:
        print("No ideas available.")
        return

    for idea in ideas:

        score = innovation_score(idea["description"])

        print("\nIdea:", idea["title"])
        print("Innovation Score:", score)