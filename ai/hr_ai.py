from ai.gemini_ai import model


def generate_hr_question():

    prompt = """
Generate ONE professional HR interview question.

Only return the question.
"""

    response = model.generate_content(prompt)

    return response.text.strip()


def evaluate_hr_answer(question, answer):

    prompt = f"""
Question:
{question}

Candidate Answer:
{answer}

Evaluate professionally.

Return:

⭐ Score /10

✅ Strengths

❌ Weaknesses

💡 Better Answer

🚀 Suggestions
"""

    response = model.generate_content(prompt)

    return response.text