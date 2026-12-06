
from models import QuizSession
from storage import load_decks, load_progress, save_result


def welcome():
    print("\n======================================")
    print("       QUIZCRAFT: QUIZ TRAINER")
    print("======================================")

    player_name = ""

    while not player_name:
        player_name = input("Enter your name: ").strip()

        if not player_name:
            print("Your name cannot be empty.")

    print(f"\nWelcome, {player_name}!")
    return player_name


def show_decks(decks):
    print("\n========== AVAILABLE DECKS ==========")

    for index, deck in enumerate(decks, start=1):
        print(f"{index}. {deck.name} ({len(deck)} questions)")
        print(f"   {deck.description}")

    print("0. Return to main menu")


def play_quiz(player_name, decks):
    show_decks(decks)

    while True:
        choice = input("\nSelect a deck: ").strip()

        if choice == "0":
            return

        if not choice.isdigit():
            print("Please enter a valid number.")
            continue

        deck_number = int(choice)

        if 1 <= deck_number <= len(decks):
            selected_deck = decks[deck_number - 1]

            session = QuizSession(player_name, selected_deck)
            result = session.run()

            percentage = (result["score"] / result["total"]) * 100

            print("\n========== QUIZ RESULT ==========")
            print(f"Player: {player_name}")
            print(f"Deck: {result['deck']}")
            print(f"Score: {result['score']}/{result['total']}")
            print(f"Percentage: {percentage:.1f}%")

            save_result(player_name, result)
            print("\nYour result has been saved!")
            return

        print("That deck number does not exist.")


def show_stats(player_name, decks):
    progress = load_progress()
    player_data = progress.get(player_name, {})
    results = player_data.get("results", [])

    print("\n========== YOUR STATISTICS ==========")
    print(f"Player: {player_name}")

    for deck in decks:
        deck_results = [
            result for result in results
            if result["deck"] == deck.name
        ]

        print(f"\nDeck: {deck.name}")

        if not deck_results:
            print("Attempts: 0")
            print("Best score: Not played yet")
            continue

        attempts = len(deck_results)

        best_result = max(
            deck_results,
            key=lambda result: (
                result["score"] / result["total"]
                if result["total"] else 0
            )
        )

        best_percentage = (
            best_result["score"] / best_result["total"] * 100
            if best_result["total"] else 0
        )

        print(f"Attempts: {attempts}")
        print(
            f"Best score: {best_result['score']}/"
            f"{best_result['total']} ({best_percentage:.1f}%)"
        )


def main():
    decks = load_decks()

    if not decks:
        print("No quiz decks were found.")
        return

    player_name = welcome()

    while True:
        print("\n======================================")
        print("               MAIN MENU")
        print("======================================")
        print("1. Play a quiz")
        print("2. View my statistics")
        print("3. Quit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            play_quiz(player_name, decks)

        elif choice == "2":
            show_stats(player_name, decks)

        elif choice == "3":
            print(f"\nGoodbye, {player_name}! Keep learning.")
            break

        else:
            print("Invalid option. Please choose 1, 2 or 3.")


if __name__ == "__main__":
    main()
