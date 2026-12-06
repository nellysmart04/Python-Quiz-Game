# QuizCraft: Flashcard & Quiz Trainer

QuizCraft is a Python-based terminal quiz application that allows users to test their knowledge through multiple quiz decks. It supports multiple-choice and typed-answer questions, saves player results, and tracks performance through a statistics screen.

This project is being developed as part of my remote Python internship at SkillMe.

## Features

- **Multiple Quiz Decks:** Organises questions into categories such as Python Programming and Computer Fundamentals.
- **Multiple-Choice Questions:** Answer questions using A, B, C or D.
- **Typed Answers:** Enter answers directly for questions without options.
- **Question Shuffling:** Randomises the order of questions during each quiz.
- **Player Progress Tracking:** Saves quiz results for individual players.
- **Performance Statistics:** Displays the number of attempts and best score for each deck.
- **JSON Data Storage:** Stores quiz questions and player progress in JSON files.
- **Modular Structure:** Separates application logic, data models and storage operations.

## Technologies Used

- Python 3
- JSON
- Object-Oriented Programming (OOP)
- Python modules and functions
- File handling

## Project Structure

```text
my-python-quiz-game/
│
├── main.py
├── models.py
├── storage.py
├── decks.json
├── progress.json
├── test_foundation.py
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/nellysmart04/my-python-quiz-game.git
```

### 2. Enter the project directory

```bash
cd my-python-quiz-game
```

### 3. Run the application

```bash
python main.py
```

No external Python packages are required. The project uses Python's built-in libraries.

## How to Use

1. Launch the application.
2. Enter your player name.
3. Select **Play a quiz** from the main menu.
4. Choose a quiz deck.
5. Answer the questions presented.
6. View your final score.
7. Select **View my statistics** to check your attempts and best scores.
8. Your results are automatically saved and remain available when you restart the application.

## Data Storage

The application uses two JSON files:

- `decks.json` – Contains quiz deck names, descriptions and questions.
- `progress.json` – Stores player names and their quiz results.

## Testing

The project includes `test_foundation.py`, which checks:

- Loading quiz decks.
- Multiple-choice answer validation.
- Typed-answer validation.
- Loading player progress.
- Saving quiz results.

Run the tests with:

```bash
python test_foundation.py
```

## Learning Outcomes

Through this project, I have practised:

- Building applications using Object-Oriented Programming.
- Creating and working with Python classes.
- Reading and writing JSON data.
- Organising code into reusable modules.
- Handling user input and application menus.
- Tracking and analysing user performance.
- Testing application functionality.

## Author

Developed as a Python programming project during my remote internship at SkillMe.

**GitHub:** [nellysmart04](https://github.com/nellysmart04)