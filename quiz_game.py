
import random
import time


# STAGE 1: Welcome screen
def welcome():
    print("==============================")
    print("       PYTHON QUIZ GAME")
    print("==============================")
    print("Test your Computer and Python knowledge!")
    print()


# STAGE 2: Load questions from the file
def load_questions(path):

    questions = []

    with open(path, "r", encoding="utf-8") as file:

        for line in file:

            parts = line.strip().split("|")

            # Skip lines that do not have exactly 6 fields
            if len(parts) != 6:
                continue

            question_text = parts[0]

            options = {
                "A": parts[1],
                "B": parts[2],
                "C": parts[3],
                "D": parts[4]
            }

            correct_answer = parts[5].strip().upper()

            # Skip questions with an invalid correct answer
            if correct_answer not in options:
                continue

            # Store each valid question once
            question = {
                "question": question_text,
                "options": options,
                "answer": correct_answer
            }

            questions.append(question)

    return questions


# STAGE 3: Display questions and check answers
def ask_question(q):

    print()
    print(q["question"])
    print()

    for letter, option in q["options"].items():
        print(f"{letter}. {option}")

    correct_answer = q["answer"].strip().lower()

    # Validate the player's answer
    while True:

        user_answer = input("Your answer (A/B/C/D): ")
        user_answer = user_answer.strip().lower()

        if user_answer in ["a", "b", "c", "d"]:
            break

        print("Invalid choice. Please enter A, B, C or D.")

    # Check the answer
    if user_answer == correct_answer:
        print("Correct!")
        return True

    else:
        print("Incorrect!")
        print("Correct answer:", q["answer"])
        return False


# STAGE 4: Choose the number of questions
def choose_question_count(total_questions):

    while True:

        try:
            amount = int(input(
                f"How many questions would you like? (1-{total_questions}): "
            ))

            if 1 <= amount <= total_questions:
                return amount

            print("Please choose a number within the available range.")

        except ValueError:
            print("Please enter a valid number.")


# STAGE 5: Main quiz function
def main():

    welcome()

    player_name = input("Enter your name: ").strip()

    if not player_name:
        player_name = "Player"

    print(f"Welcome, {player_name}!")

    all_questions = load_questions("questions.txt")

    if not all_questions:
        print("No valid questions found.")
        return

    print()
    print("Welcome to the quiz!")
    print("Available questions:", len(all_questions))

    # Randomize the questions
    random.shuffle(all_questions)

    # Select the number of questions
    amount = choose_question_count(len(all_questions))

    selected_questions = all_questions[:amount]

    score = 0
    wrong_answers = []

    start_time = time.time()

    # Ask the selected questions
    for number, question in enumerate(selected_questions, start=1):

        print()
        print("------------------------------")
        print(f"Question {number} of {amount}")
        print("------------------------------")

        result = ask_question(question)

        if result:
            score += 1
        else:
            wrong_answers.append(question)

    # Calculate results
    end_time = time.time()
    total_time = end_time - start_time
    print(f"Time taken: {total_time:.2f} seconds")
    
    percentage = (score / amount) * 100
    # Save player's score
    with open("scores.txt", "a", encoding="utf-8") as file:
        file.write(f"{player_name}|{score}|{amount}|{percentage:.1f}\n")

    print()
    print("==============================")
    print("         QUIZ RESULTS")
    print("==============================")

    print("Total questions:", amount)
    print("Correct answers:", score)
    print("Incorrect answers:", len(wrong_answers))

    print(f"Final score: {score}/{amount}")
    print(f"Percentage: {percentage:.1f}%")

    # Performance feedback
    if percentage >= 80:
        print("Excellent! You have great knowledge.")

    elif percentage >= 60:
        print("Good job! Keep improving.")

    elif percentage >= 40:
        print("Not bad. More practice will help.")

    else:
        print("Keep learning. You can do better!")

    # Review incorrect answers
    if wrong_answers:

        print()
        print("==============================")
        print("       REVIEW YOUR MISTAKES")
        print("==============================")

        for question in wrong_answers:

            print()
            print("Question:", question["question"])

            correct_letter = question["answer"]

            print("Correct answer:")
            print(
                correct_letter + ".",
                question["options"][correct_letter]
            )


# STAGE 6: Play again functionality
def play_game():

    while True:

        main()

        print()

        while True:

            play_again = input("Play again? (y/n): ")
            play_again = play_again.strip().lower()

            if play_again == "y":
                print()
                print("Starting a new game...")
                break

            elif play_again == "n":
                print("Thank you for playing!")
                return

            else:
                print("Invalid choice. Please enter y or n.")


# PROGRAM ENTRY POINT
if __name__ == "__main__":
    play_game()