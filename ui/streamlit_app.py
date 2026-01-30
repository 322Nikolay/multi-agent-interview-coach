import sys
from pathlib import Path

# ==================================================
# FIX PYTHON PATH
# ==================================================
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(PROJECT_ROOT))

# ==================================================
# Imports
# ==================================================
import streamlit as st

from agents.observer import ObserverAgent
from agents.interviewer import InterviewerAgent
from agents.profile_parser import ProfileParserAgent
from core.memory import InterviewMemory
from loggers.interview_logger import InterviewLogger
from feedback.summary import FeedbackGenerator
from loggers.log_archive import save_full_log_txt


st.set_page_config(
    page_title="Multi-Agent Interview Coach",
    page_icon="🤖",
    layout="centered"
)

# ==================================================
# Session state init
# ==================================================
if "initialized" not in st.session_state:
    st.session_state.initialized = False
    st.session_state.messages = []
    st.session_state.turn_id = 1
    st.session_state.interview_finished = False
    st.session_state.final_feedback = None

    st.session_state.observer = ObserverAgent()
    st.session_state.interviewer = InterviewerAgent()
    st.session_state.memory = InterviewMemory()
    st.session_state.feedback_generator = FeedbackGenerator()


# ==================================================
# Header
# ==================================================
st.title("🤖 Multi-Agent Interview Coach")
st.caption("Визуальное техническое интервью с мультиагентной системой")


# ==================================================
# Profile input
# ==================================================
if not st.session_state.initialized:
    st.subheader("👤 Профиль кандидата")

    profile_text = st.text_area(
        "Опишите себя и свой опыт в свободной форме",
        height=150,
        placeholder="Я Александр, 5 лет работаю Python Backend-разработчиком..."
    )

    if st.button("Начать интервью") and profile_text.strip():
        profile = ProfileParserAgent().parse(profile_text)

        st.session_state.participant_name = profile["name"]
        st.session_state.base_context = {
            "position": profile["position"],
            "grade": profile["grade"],
            "experience": profile["experience"]
        }

        st.session_state.logger = InterviewLogger(profile["name"])

        st.session_state.current_question = (
            "Расскажите кратко о своём опыте и ключевых технологиях."
        )

        st.session_state.messages.append({
            "role": "assistant",
            "content": st.session_state.current_question
        })

        st.session_state.initialized = True
        st.rerun()


# ==================================================
# Chat UI
# ==================================================
if st.session_state.initialized and not st.session_state.interview_finished:
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    user_input = st.chat_input("Ваш ответ (можно многострочный)")

    if user_input:
        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        # STOP
        if user_input.strip().lower() in ["stop", "стоп", "стоп интервью"]:
            st.session_state.logger.log_turn(
                st.session_state.turn_id,
                st.session_state.current_question,
                user_input,
                "Interview stopped by user command."
            )

            final_feedback = st.session_state.feedback_generator.generate(
                st.session_state.participant_name,
                st.session_state.memory.get_context()
            )

            st.session_state.logger.log["final_feedback"] = final_feedback
            st.session_state.logger.save()

            save_full_log_txt(
                st.session_state.logger.log,
                st.session_state.participant_name
            )

            st.session_state.final_feedback = final_feedback
            st.session_state.interview_finished = True
            st.rerun()

        # OBSERVER
        analysis = st.session_state.observer.analyze(
            st.session_state.current_question,
            user_input,
            st.session_state.memory.get_context()
        )

        # LOG
        st.session_state.logger.log_turn(
            st.session_state.turn_id,
            st.session_state.current_question,
            user_input,
            str(analysis)
        )

        # MEMORY
        st.session_state.memory.add_turn(
            st.session_state.current_question,
            user_input
        )
        st.session_state.memory.maybe_advance_stage()

        # NEXT QUESTION
        next_q = st.session_state.interviewer.next_question(
            analysis["instruction"],
            {
                **st.session_state.base_context,
                **st.session_state.memory.get_context()
            }
        )

        st.session_state.current_question = next_q
        st.session_state.turn_id += 1

        st.session_state.messages.append({
            "role": "assistant",
            "content": next_q
        })

        st.rerun()


# ==================================================
# FINAL FEEDBACK (FULL WIDTH)
# ==================================================
if st.session_state.interview_finished and st.session_state.final_feedback:
    st.divider()
    st.header("📋 Финальный фидбэк по интервью")

    for section in st.session_state.final_feedback.split("\n---\n"):
        st.markdown(section)
