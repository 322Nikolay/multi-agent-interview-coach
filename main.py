from agents.observer import ObserverAgent
from agents.interviewer import InterviewerAgent
from agents.profile_parser import ProfileParserAgent

from core.memory import InterviewMemory
from loggers.interview_logger import InterviewLogger
from feedback.summary import FeedbackGenerator
from ui.cli_chat import get_user_input


print("👋 Добро пожаловать в Multi-Agent Interview Coach")

# ===== PROFILE =====
print("\nОпишите себя и свой опыт:")
profile_text = input("> ")

profile = ProfileParserAgent().parse(profile_text)

participant_name = profile["name"]
position = profile["position"]
grade = profile["grade"]
experience = profile["experience"]

# ===== INIT =====
observer = ObserverAgent()
interviewer = InterviewerAgent()
memory = InterviewMemory()
logger = InterviewLogger(participant_name)
feedback = FeedbackGenerator()

base_context = {
    "position": position,
    "grade": grade,
    "experience": experience
}

turn_id = 1
current_question = "Расскажите кратко о своём опыте и ключевых технологиях."

# ===== INTERVIEW LOOP =====
while True:
    print(f"\nИнтервьюер: {current_question}")
    user_answer = get_user_input()

    if user_answer.strip().lower() in ["stop", "стоп", "стоп интервью"]:
        logger.log_turn(
            turn_id,
            user_answer,
            "Interview stopped by user.",
            current_question
        )
        break

    analysis = observer.analyze(
        current_question,
        user_answer,
        memory.get_context()
    )

    logger.log_turn(
        turn_id,
        user_answer,
        str(analysis),
        current_question
    )

    memory.add_turn(current_question, user_answer)
    memory.maybe_advance_stage()

    # ===== INTENT CONTROL =====
    intent = analysis.get("instruction", "generic")

    if not memory.register_intent(intent):
        # intent уже спрашивали → меняем тему
        current_question = interviewer.next_question(
            instruction="Смени тему. Кандидат уже уклонялся от этого вопроса.",
            context={**base_context, **memory.get_context()}
        )
    else:
        current_question = interviewer.next_question(
            instruction=analysis["instruction"],
            context={**base_context, **memory.get_context()}
        )

    turn_id += 1

# ===== FEEDBACK =====
final = feedback.generate(participant_name, memory.get_context())
logger.log["final_feedback"] = final
logger.save()

print("\n📋 FINAL FEEDBACK")
print(final)
