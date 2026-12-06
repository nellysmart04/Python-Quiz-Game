
import random
from datetime import datetime


class Question:
    def __init__(self, text, answer, choices=None):
        self.text = text
        self.answer = answer
        self.choices = choices

    def check(self, answer):
        if self.choices:
            answer = answer.strip().upper()

            if answer in ["A", "B", "C", "D"]:
                selected_index = ord(answer) - ord("A")

                if selected_index < len(self.choices):
                    selected_answer = self.choices[selected_index]
                    return selected_answer.casefold() == self.answer.casefold()

            return False

        return answer.strip().casefold() == self.answer.strip().casefold()


class Deck:
    def __init__(self, name, description, questions):
        self.name = name
        self.description = description
        self.questions = questions

    @classmethod
    def from_dict(cls, data):
        questions = []

        for question_data in data["questions"]:
            question = Question(
                text=question_data["text"],
                answer=question_data["answer"],
                choices=question_data.get("choices")
            )

            questions.append(question)

        return cls(
            name=data["name"],
            description=data.get("description", ""),
            questions=questions
        )

    def __len__(self):
        return len(self.questions)


class QuizSession:
    def __init__(self, player_name, deck):
        self.player_name = player_name
        self.deck = deck
        self.score = 0
        self.total = len(deck)

    def run(self, input_func=input, output_func=print):
        questions = self.deck.questions.copy()
        random.shuffle(questions)

        output_func("\n================================")
        output_func(f"QUIZ: {self.deck.name}")
        output_func("================================")

        for number, question in enumerate(questions, start=1):
            output_func(f"\nQuestion {number}/{self.total}")
            output_func(question.text)

            if question.choices:
                for index, choice in enumerate(question.choices):
                    letter = chr(65 + index)
                    output_func(f"{letter}) {choice}")

            answer = input_func("Your answer: ").strip()

            if question.check(answer):
                output_func("Correct!")
                self.score += 1
            else:
                output_func(f"Incorrect! Correct answer: {question.answer}")

        return {
            "deck": self.deck.name,
            "score": self.score,
            "total": self.total,
            "date": datetime.now().isoformat()
        }
