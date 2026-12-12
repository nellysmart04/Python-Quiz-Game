
import json
from pathlib import Path

from models import Deck


BASE_DIR = Path(__file__).parent

DECKS_FILE = BASE_DIR / "decks.json"
PROGRESS_FILE = BASE_DIR / "progress.json"


def load_decks():
    with open(DECKS_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    decks = []

    for deck_data in data["decks"]:
        deck = Deck.from_dict(deck_data)
        decks.append(deck)

    return decks


def load_progress():
    try:
        with open(PROGRESS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        return {}

    except json.JSONDecodeError:
        print("Warning: progress.json is empty or invalid.")
        return {}


def save_result(player_name, result):
    progress = load_progress()

    if player_name not in progress:
        progress[player_name] = {
            "results": []
        }

    progress[player_name]["results"].append(result)

    with open(PROGRESS_FILE, "w", encoding="utf-8") as file:
        json.dump(progress, file, indent=4)


def save_deck(deck):
    """
    Save a new Deck to decks.json.

    Prevent duplicate deck names.
    """

    if DECKS_FILE.exists():
        with open(DECKS_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
    else:
        data = {"decks": []}

    existing_names = [
        item["name"].casefold()
        for item in data.get("decks", [])
    ]

    if deck.name.casefold() in existing_names:
        raise ValueError(
            f"A deck named '{deck.name}' already exists."
        )

    # Convert Question objects into dictionaries.
    questions_data = []

    for question in deck.questions:
        questions_data.append({
            "text": question.text,
            "answer": question.answer,
            "choices": question.choices
        })

    # Create the deck dictionary.
    deck_data = {
        "name": deck.name,
        "description": deck.description,
        "questions": questions_data
    }

    data.setdefault("decks", []).append(deck_data)

    with open(DECKS_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    return deck
