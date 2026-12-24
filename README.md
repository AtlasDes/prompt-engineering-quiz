# Prompt Engineering Concepts Quiz

A 10-question multiple-choice quiz testing understanding of core GenAI
concepts — RAG, CO-STAR, shot-based prompting, Agentic AI, and the AI tools
covered in the training material.

🔗 Live app: https://prompt-engineering-quiz-ipzxzuabdv2a3saeh8p3zp.streamlit.app/

## How it works

* Questions are shuffled each time you start the quiz.
* Immediate feedback after each answer: correct answer highlighted green,
your wrong pick (if any) highlighted red, plus a one-line explanation.
* A final score screen with a "Try again" option to reshuffle and retake.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy for free

1. Push this folder to a public GitHub repo.
2. Go to [share.streamlit.io](https://share.streamlit.io), sign in with GitHub.
3. Click "New app", select the repo and `app.py` as the entry point.
4. Deploy — you'll get a public URL for your portfolio/resume/LinkedIn.

## Project structure

```
quiz\_app/
├── app.py          # Streamlit app (quiz logic + UI)
├── quiz\_data.py    # Question bank
├── requirements.txt
└── README.md
```

## Credits

Questions adapted from the "AI Foundations \& Prompt Engineering Mastery"
training material by Disha Kharbanda (Be10x).

