from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from idea_manager import load_ideas


def find_similar():

    ideas = load_ideas()

    if len(ideas) < 2:
        print("Not enough ideas to compare.")
        return

    texts = [i["description"] for i in ideas]

    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform(texts)

    similarity_matrix = cosine_similarity(matrix)

    for i in range(len(ideas)):
        for j in range(i + 1, len(ideas)):

            score = similarity_matrix[i][j]

            if score > 0.4:

                print("\n⚠ Similar Ideas Found")
                print(ideas[i]["title"], "<->", ideas[j]["title"])
                print("Similarity Score:", round(score, 2))