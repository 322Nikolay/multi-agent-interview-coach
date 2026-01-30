class InterviewMemory:
    """
    Хранит состояние интервью и предотвращает зацикливание.
    """

    def __init__(self):
        self.turns = []
        self.stage = "intro"  # intro → hard_skills → deep → wrap_up

        # NEW
        self.question_intents = {}  # intent -> count

    def add_turn(self, question: str, answer: str):
        self.turns.append({
            "question": question,
            "answer": answer
        })

    def register_intent(self, intent: str) -> bool:
        """
        Регистрирует intent вопроса.
        Возвращает False, если этот intent уже задавался 2 раза.
        """
        count = self.question_intents.get(intent, 0) + 1
        self.question_intents[intent] = count
        return count <= 2

    def maybe_advance_stage(self):
        turns_count = len(self.turns)

        if self.stage == "intro" and turns_count >= 1:
            self.stage = "hard_skills"
        elif self.stage == "hard_skills" and turns_count >= 3:
            self.stage = "deep"
        elif self.stage == "deep" and turns_count >= 5:
            self.stage = "wrap_up"

    def get_context(self):
        return {
            "stage": self.stage,
            "turns": self.turns[-3:]
        }
