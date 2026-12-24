"""
Prompt Engineering Concepts Quiz
---------------------------------
Tests understanding of core GenAI concepts (RAG, CO-STAR, shot-based
prompting, and the AI tools) using multiple-choice questions.

Run locally:   streamlit run app.py
Deploy free:   push this folder to GitHub, then deploy on
               https://streamlit.io/cloud (Streamlit Community Cloud).
"""

import random
import streamlit as st
from quiz_data import QUESTIONS

st.set_page_config(page_title="Prompt Engineering Quiz", page_icon="🧠", layout="centered")

# ---------- Session state setup ----------
if "started" not in st.session_state:
    st.session_state.started = False
if "current" not in st.session_state:
    st.session_state.current = 0
if "score" not in st.session_state:
    st.session_state.score = 0
if "answered" not in st.session_state:
    st.session_state.answered = False
if "selected" not in st.session_state:
    st.session_state.selected = None
if "shuffled_questions" not in st.session_state:
    st.session_state.shuffled_questions = []


def start_quiz():
    questions = []
    for q in QUESTIONS:
        q_copy = q.copy()
        shuffled_options = q["options"].copy()
        random.shuffle(shuffled_options)
        q_copy["options"] = shuffled_options
        questions.append(q_copy)
    random.shuffle(questions)
    st.session_state.shuffled_questions = questions
    st.session_state.started = True
    st.session_state.current = 0
    st.session_state.score = 0
    st.session_state.answered = False
    st.session_state.selected = None


def submit_answer(choice):
    st.session_state.selected = choice
    st.session_state.answered = True
    q = st.session_state.shuffled_questions[st.session_state.current]
    if choice == q["answer"]:
        st.session_state.score += 1


def next_question():
    st.session_state.current += 1
    st.session_state.answered = False
    st.session_state.selected = None


st.title("🧠 Prompt Engineering Concepts Quiz")

# ---------- Start screen ----------
if not st.session_state.started:
    st.write(
        f"Test your understanding of RAG, CO-STAR, shot-based prompting, and the "
        f"AI tools covered in the training material. {len(QUESTIONS)} questions, "
        f"shuffled each time."
    )
    if st.button("Start quiz", type="primary"):
        start_quiz()
        st.rerun()

# ---------- Quiz in progress ----------
elif st.session_state.current < len(st.session_state.shuffled_questions):
    total = len(st.session_state.shuffled_questions)
    current_num = st.session_state.current + 1
    q = st.session_state.shuffled_questions[st.session_state.current]

    st.progress(st.session_state.current / total)
    st.caption(f"Question {current_num} of {total}")
    st.subheader(q["question"])

    if not st.session_state.answered:
        for option in q["options"]:
            if st.button(option, key=f"opt_{st.session_state.current}_{option}"):
                submit_answer(option)
                st.rerun()
    else:
        for option in q["options"]:
            if option == q["answer"]:
                st.success(f"✅ {option}")
            elif option == st.session_state.selected:
                st.error(f"❌ {option}")
            else:
                st.write(option)
        st.info(q["explanation"])
        button_label = "Next question" if current_num < total else "See results"
        if st.button(button_label, type="primary"):
            next_question()
            st.rerun()

# ---------- Results screen ----------
else:
    total = len(st.session_state.shuffled_questions)
    score = st.session_state.score
    st.subheader(f"You scored {score} out of {total}")
    percentage = round((score / total) * 100)
    st.progress(score / total)
    if percentage == 100:
        st.success("Perfect score! You've got these concepts down.")
    elif percentage >= 70:
        st.info("Solid understanding — review the ones you missed to lock it in.")
    else:
        st.warning("Worth another pass — these concepts come up a lot in practice.")

    if st.button("Try again", type="primary"):
        start_quiz()
        st.rerun()

st.divider()
st.caption("Built as a portfolio project testing core prompt engineering and GenAI concepts.")
