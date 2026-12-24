# quiz_data.py
# Question bank drawn from the AI Foundations & Prompt Engineering training
# material's two "Quiz Time" slides, plus a few additions for coverage.

QUESTIONS = [
    {
        "question": "Which AI tool converts text and ideas into diagrams and visual frameworks?",
        "options": ["Napkin AI", "Consensus", "Elicit", "Gemini Gems"],
        "answer": "Napkin AI",
        "explanation": "Napkin AI takes text you paste in and generates diagrams, flowcharts, and mind maps from it.",
    },
    {
        "question": "What is the framework used for writing structured prompts (Context, Objective, Style, Tone, Audience, Response)?",
        "options": ["CO-STAR", "RAG", "Agentic AI", "Deep Research"],
        "answer": "CO-STAR",
        "explanation": "CO-STAR names the six elements a prompt needs to go from vague to structured.",
    },
    {
        "question": "Which tool provides evidence-backed conclusions from research studies, using a Yes/No/Maybe meter?",
        "options": ["Consensus", "Elicit", "Perplexity", "Napkin AI"],
        "answer": "Consensus",
        "explanation": "Consensus analyzes academic papers and gives a definitive answer based on scientific consensus.",
    },
    {
        "question": "What is the full form of RAG?",
        "options": [
            "Retrieval-Augmented Generation",
            "Rapid AI Generation",
            "Reinforced Answer Grounding",
            "Research and Generation",
        ],
        "answer": "Retrieval-Augmented Generation",
        "explanation": "RAG retrieves relevant external information and adds it to the model's context before it generates a response.",
    },
    {
        "question": "Which tool lets users create personalized, reusable AI agents?",
        "options": ["Gemini Gems", "Deep Research", "Consensus", "Napkin AI"],
        "answer": "Gemini Gems",
        "explanation": "Gemini Gems save instructions, context, and knowledge files once into a reusable custom assistant.",
    },
    {
        "question": "What is the practice of designing inputs to get better AI outputs called?",
        "options": ["Prompt Engineering", "Data Mining", "Model Training", "Fine-Tuning"],
        "answer": "Prompt Engineering",
        "explanation": "Prompt engineering is the practice of crafting prompts to get the most accurate, relevant AI responses.",
    },
    {
        "question": "Which tool is built natively on RAG, citing sources for nearly every answer?",
        "options": ["Perplexity", "ChatGPT", "Napkin AI", "Gemini Gems"],
        "answer": "Perplexity",
        "explanation": "Perplexity searches the web and provides citations for almost every query it answers.",
    },
    {
        "question": "Which type of AI can independently plan, decide, and execute multi-step tasks rather than just respond to one prompt?",
        "options": ["Agentic AI", "Generative AI", "Traditional AI", "Voice Assistants"],
        "answer": "Agentic AI",
        "explanation": "Agentic AI breaks a goal into sub-tasks and executes them autonomously, like booking a flight without step-by-step guidance.",
    },
    {
        "question": "Which tool helps users find, compare, and synthesize academic research papers?",
        "options": ["Elicit", "Consensus", "Perplexity", "Deep Research"],
        "answer": "Elicit",
        "explanation": "Elicit searches academic papers and extracts specific data points into a structured comparison table.",
    },
    {
        "question": "Which feature investigates complex questions by browsing and synthesizing multiple web sources into a long report?",
        "options": ["Deep Research", "Gemini Gems", "Napkin AI", "Agentic AI"],
        "answer": "Deep Research",
        "explanation": "Deep Research takes 15-20 minutes to autonomously browse the web and produce a structured, cited report.",
    },
]
