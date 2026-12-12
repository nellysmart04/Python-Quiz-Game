
from models import QuizSession
from storage import (
    load_decks,
    load_progress,
    save_result,
    save_deck
)

from api import (
    fetch_questions,
    create_online_deck,
    TriviaAPIError
)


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


def display_result(player_name, result):
    percentage = (
        result["score"] / result["total"] * 100
        if result["total"] else 0
    )

    print("\n========== QUIZ RESULT ==========")
    print(f"Player: {player_name}")
    print(f"Deck: {result['deck']}")
    print(f"Score: {result['score']}/{result['total']}")
    print(f"Percentage: {percentage:.1f}%")


def run_quiz(player_name, deck):
    session = QuizSession(player_name, deck)

    result = session.run()

    display_result(player_name, result)

    save_result(player_name, result)

    print("\nYour result has been saved!")

    return result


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

            run_quiz(player_name, selected_deck)
            return

        print("That deck number does not exist.")


def choose_difficulty():
    print("\n========== SELECT DIFFICULTY ==========")
    print("1. Any difficulty")
    print("2. Easy")
    print("3. Medium")
    print("4. Hard")

    while True:
        choice = input("\nChoose difficulty: ").strip()

        difficulties = {
            "1": None,
            "2": "easy",
            "3": "medium",
            "4": "hard"
        }

        if choice in difficulties:
            return difficulties[choice]

        print("Invalid choice. Select 1, 2, 3 or 4.")


def get_question_amount():
    while True:
        amount = input(
            "\nHow many questions would you like? (1-50): "
        ).strip()

        if amount.isdigit():
            amount = int(amount)

            if 1 <= amount <= 50:
                return amount

        print("Please enter a number between 1 and 50.")



def play_online_quiz(player_name, decks):
    print("\n========== ONLINE QUIZ ==========")
    print("Powered by Open Trivia Database")

    amount = get_question_amount()
    difficulty = choose_difficulty()

    print("\nConnecting to Open Trivia Database...")
    print("Downloading your questions...")

    try:
        questions = fetch_questions(
            amount=amount,
            difficulty=difficulty
        )

        online_deck = create_online_deck(
            questions,
            difficulty
        )

        print(
            f"\nSuccessfully downloaded "
            f"{len(questions)} questions!"
        )

        # Decide whether to save the deck.
        while True:
            choice = input(
                "\nSave this quiz as a new local deck? (y/n): "
            ).strip().lower()

            if choice in ["y", "yes"]:
                save_online_deck = True
                break

            elif choice in ["n", "no"]:
                save_online_deck = False
                break

            print("Please enter y or n.")

        # Choose a unique name before playing.
        if save_online_deck:
            existing_names = {
                deck.name.casefold() for deck in decks
            }

            while True:
                deck_name = input(
                    "Enter a name for your new deck: "
                ).strip()

                if not deck_name:
                    print("Deck name cannot be empty.")
                    continue

                if deck_name.casefold() in existing_names:
                    print("That deck name already exists.")
                    continue

                online_deck.name = deck_name
                break

        # Play the quiz and save the result.
        run_quiz(player_name, online_deck)

        # Save the deck for future offline use.
        if save_online_deck:
            try:
                save_deck(online_deck)
                decks.append(online_deck)

                print(
                    f"\n'{online_deck.name}' saved successfully!"
                )
                print("You can now play it offline.")

            except (ValueError, OSError, json.JSONDecodeError) as error:
                print(f"Unable to save the deck: {error}")

    except TriviaAPIError as error:
        print("\n========== ONLINE QUIZ ERROR ==========")
        print(error)

        print("\nQuizCraft is still available offline.")

        if decks:
            choice = input(
                "\nWould you like to play a local quiz instead? (y/n): "
            ).strip().lower()

            if choice in ["y", "yes"]:
                play_quiz(player_name, decks)

        else:
            print("No local decks are currently available.")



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
    try:
        decks = load_decks()

    except (FileNotFoundError, json.JSONDecodeError, KeyError) as error:
        print(f"Unable to load local decks: {error}")
        decks = []

    player_name = welcome()

    while True:
        print("\n======================================")
        print("               MAIN MENU")
        print("======================================")

        print("1. Play a local quiz")
        print("2. View my statistics")
        print("3. Online quiz")
        print("4. Quit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            if decks:
                play_quiz(player_name, decks)
            else:
                print("No local quiz decks are available.")

        elif choice == "2":
            show_stats(player_name, decks)

        elif choice == "3":
            play_online_quiz(player_name, decks)

        elif choice == "4":
            print(f"\nGoodbye, {player_name}! Keep learning.")
            break

        else:
            print("Invalid option. Please choose 1, 2, 3 or 4.")


if __name__ == "__main__":
    import json
    main()
