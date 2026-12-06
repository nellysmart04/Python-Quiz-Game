
from models import Question, Deck
from storage import load_decks, load_progress, save_result


print("\n========== FOUNDATION TEST ==========")

# TEST 1: Load decks
decks = load_decks()

print("\nTEST 1: Loading decks")

for deck in decks:
    print(f"{deck.name}: {len(deck)} questions")

assert len(decks) >= 2
print("PASSED: Decks loaded successfully.")


# TEST 2: Multiple-choice question
print("\nTEST 2: Multiple-choice checking")

question = Question(
    "What does CPU stand for?",
    "Central Processing Unit",
    [
        "Central Processing Unit",
        "Computer Personal Unit",
        "Central Program Utility",
        "Control Processing User"
    ]
)

assert question.check("A") is True
assert question.check("B") is False

print("PASSED: Multiple-choice checking works.")


# TEST 3: Typed-answer question
print("\nTEST 3: Typed-answer checking")

question = Question(
    "What is the Python file extension?",
    ".py"
)

assert question.check(".py") is True
assert question.check(".java") is False

print("PASSED: Typed-answer checking works.")


# TEST 4: Progress loading
print("\nTEST 4: Progress storage")

progress = load_progress()

assert isinstance(progress, dict)

print("PASSED: Progress data loaded.")


# TEST 5: Save a quiz result
print("\nTEST 5: Saving player results")

test_result = {
    "deck": "Python Programming",
    "score": 5,
    "total": 7,
    "date": "2026-12-05T22:00:00"
}

save_result("Foundation Test", test_result)

progress = load_progress()

assert "Foundation Test" in progress
assert len(progress["Foundation Test"]["results"]) == 1

print("PASSED: Player result saved successfully.")

print("\n========== ALL TESTS COMPLETED ==========")
