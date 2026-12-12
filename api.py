
import requests
import random
import html

from models import Question, Deck


API_URL = "https://opentdb.com/api.php"


class TriviaAPIError(Exception):
    """Raised when the Trivia API cannot provide questions."""
    pass


def fetch_questions(amount, difficulty=None):
    """
    Fetch multiple-choice questions from Open Trivia Database.

    Args:
        amount: Number of questions requested.
        difficulty: easy, medium, hard or None.

    Returns:
        A list of Question objects.

    Raises:
        TriviaAPIError: If the request or response fails.
    """

    # Validate the requested number of questions.
    if not isinstance(amount, int) or not 1 <= amount <= 50:
        raise TriviaAPIError(
            "Please request between 1 and 50 questions."
        )

    # Build the API parameters.
    params = {
        "amount": amount,
        "type": "multiple"
    }

    if difficulty:
        params["difficulty"] = difficulty.lower()

    try:
        # Send request with a 10-second timeout.
        response = requests.get(
            API_URL,
            params=params,
            timeout=10
        )

        # Detect HTTP errors.
        response.raise_for_status()

        # Convert JSON response into Python data.
        data = response.json()

    except requests.exceptions.Timeout:
        raise TriviaAPIError(
            "The request timed out. Please try again."
        )

    except requests.exceptions.ConnectionError:
        raise TriviaAPIError(
            "No internet connection. Please check your network."
        )

    except requests.RequestException as error:
        raise TriviaAPIError(
            f"Unable to contact the Trivia API: {error}"
        )

    except ValueError:
        raise TriviaAPIError(
            "The API returned an invalid response."
        )

    # Check that the API returned a valid structure.
    if not isinstance(data, dict):
        raise TriviaAPIError("Unexpected API response format.")

    # Check the API response code.
    response_code = data.get("response_code")

    if response_code == 1:
        raise TriviaAPIError(
            "Not enough questions available for those settings."
        )

    elif response_code == 2:
        raise TriviaAPIError(
            "Invalid API parameters were supplied."
        )

    elif response_code == 3:
        raise TriviaAPIError(
            "The API session token was not found."
        )

    elif response_code == 4:
        raise TriviaAPIError(
            "The API session token has no questions remaining."
        )

    elif response_code == 5:
        raise TriviaAPIError(
            "Too many requests. Please wait before trying again."
        )

    elif response_code != 0:
        raise TriviaAPIError(
            f"Unexpected API response code: {response_code}"
        )

    results = data.get("results")

    if not isinstance(results, list) or not results:
        raise TriviaAPIError(
            "The API did not return any questions."
        )

    questions = []

    for item in results:

        # Validate the question structure.
        if not isinstance(item, dict):
            raise TriviaAPIError(
                "The API returned an invalid question."
            )

        required_fields = [
            "question",
            "correct_answer",
            "incorrect_answers"
        ]

        if not all(field in item for field in required_fields):
            raise TriviaAPIError(
                "A question is missing required information."
            )

        # Decode HTML entities.
        question_text = html.unescape(item["question"])

        correct_answer = html.unescape(
            item["correct_answer"]
        )

        incorrect_answers = [
            html.unescape(answer)
            for answer in item["incorrect_answers"]
        ]

        # Combine correct and incorrect answers.
        choices = [correct_answer] + incorrect_answers

        # Shuffle the answer positions.
        random.shuffle(choices)

        # Create a Question object using our existing class.
        question = Question(
            text=question_text,
            answer=correct_answer,
            choices=choices
        )

        questions.append(question)

    return questions


def create_online_deck(questions, difficulty=None):
    """
    Convert downloaded questions into a QuizCraft Deck.
    """

    difficulty_name = (
        difficulty.capitalize()
        if difficulty else "Mixed"
    )

    return Deck(
        name=f"Online Quiz - {difficulty_name}",
        description=(
            f"Questions downloaded from Open Trivia Database. "
            f"Difficulty: {difficulty_name}."
        ),
        questions=questions
    )
