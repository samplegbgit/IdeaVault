from idea_manager import add_idea, list_ideas
from similarity import find_similar
from analyzer import analyze_ideas

while True:

    print("\nIdeaVault")
    print("1 Add Idea")
    print("2 View Ideas")
    print("3 Find Similar Ideas")
    print("4 Analyze Innovation")
    print("5 Exit")

    choice = input("Choose option: ")

    if choice == "1":

        title = input("Idea Title: ")
        description = input("Idea Description: ")

        add_idea(title, description)

        print("Idea saved!")

    elif choice == "2":

        list_ideas()

    elif choice == "3":

        find_similar()

    elif choice == "4":

        analyze_ideas()

    elif choice == "5":

        print("Goodbye!")
        break