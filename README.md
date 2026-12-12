# QuizCraft: Flashcard & Quiz Trainer

QuizCraft is a Python-based terminal quiz application that allows users to test their knowledge through multiple quiz decks. It supports multiple-choice and typed-answer questions, online quizzes through an external API, player progress tracking and performance statistics.

This project is being developed as part of my remote Python internship at SkillMe.

## Features

- **Multiple Quiz Decks:** Organises questions into categories such as Python Programming and Computer Fundamentals.
- **Multiple-Choice Questions:** Answer questions using A, B, C or D.
- **Typed Answers:** Enter answers directly for questions without options.
- **Question Shuffling:** Randomises question order during each quiz.
- **Online Quizzes:** Fetches questions from the Open Trivia Database API.
- **Difficulty Selection:** Allows users to choose quiz difficulty.
- **Answer Randomisation:** Shuffles answer options in online quizzes.
- **Player Progress Tracking:** Saves quiz results for individual players.
- **Performance Statistics:** Displays attempts and best scores for each deck.
- **JSON Data Storage:** Stores quiz questions and player progress in JSON files.
- **Offline Fallback:** Allows users to continue using locally stored decks when online quiz requests fail.
- **Modular Structure:** Separates application logic, data models, API integration and storage operations.

## Technologies Used

- Python 3
- Requests
- JSON
- Object-Oriented Programming (OOP)
- Python modules and functions
- File handling
- Open Trivia Database API

## Project Structure

```text
Python-Quiz-Game/
│
├── main.py
├── models.py
├── storage.py
├── api.py
├── decks.json
├── requirements.txt
├── test_foundation.py
├── README.md
└── progress.json
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/nellysmart04/Python-Quiz-Game.git
```

### 2. Enter the project directory

```bash
cd Python-Quiz-Game
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python main.py
```

## How to Use

1. Launch the application.
2. Enter your player name.
3. Select a quiz option from the main menu.
4. Choose a local quiz deck or start an online quiz.
5. For online quizzes, select the number and difficulty of questions.
6. Answer the questions presented.
7. View your final score.
8. Save an online quiz as a local deck if prompted.
9. Select the statistics option to review your attempts and best scores.

Your results are saved automatically and remain available when you restart the application.

## Data Storage

The application uses JSON files:

- `decks.json` – Contains quiz deck names, descriptions and questions.
- `progress.json` – Stores player names and their quiz results.

## API Integration

QuizCraft uses the Open Trivia Database API to retrieve online multiple-choice questions.

The integration includes:

- HTTP requests using the Requests library.
- Question quantity and difficulty parameters.
- JSON response processing.
- HTML entity decoding.
- Randomisation of answer options.
- API response validation and error handling.
- Offline fallback to locally stored quiz decks.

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
- Integrating external APIs using Requests.
- Handling HTTP responses and API errors.
- Organising code into reusable modules.
- Handling user input and application menus.
- Tracking and analysing player performance.
- Testing application functionality.

## Author

Developed as a Python programming project during my remote internship at SkillMe.

**GitHub:** [nellysmart04](https://github.com/nellysmart04)
