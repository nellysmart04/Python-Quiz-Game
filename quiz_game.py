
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

        for line_number, line in enumerate(file, start=1):

            parts = line.strip().split("|")

            # Check that the line contains exactly 2 fields
            if len(parts) != 2:
                print(f"Warning: Skipping invalid line {line_number}.")
                continue

            question_text = parts[0].strip()
            correct_answer = parts[1].strip()

            # Skip empty questions or answers
            if not question_text or not correct_answer:
                print(f"Warning: Empty question or answer on line {line_number}.")
                continue

            question = {
                "question": question_text,
                "answer": correct_answer
            }

            questions.append(question)

    return questions



# STAGE 3: Display questions and check answers
def ask_question(q):

    print()
    print(q["question"])
    print()

    correct_answer = q["answer"].strip().lower()

    user_answer = input("Your answer: ")
    user_answer = user_answer.strip().lower()

    # Compare answers without considering case or extra spaces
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
        file.write(
            f"{player_name}|{score}|{amount}|{percentage:.1f}\n"
        )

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
            print("Correct answer:", question["answer"])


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
