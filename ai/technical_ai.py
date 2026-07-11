from ai.gemini_ai import model


def generate_question(language):

    prompt = f"""
You are a Senior Software Engineer Interviewer.

Generate ONE {language} interview question.

Only return the question.
"""

    response = model.generate_content(prompt)

    return response.text.strip()


def evaluate_answer(question, answer):

    prompt = f"""
Question:
{question}

Candidate Answer:
{answer}

Evaluate the answer.

Return:

⭐ Score: X/10

✅ Strengths

❌ Weaknesses

💡 Correct Answer

🚀 Suggestions
"""

    response = model.generate_content(prompt)

    return response.text.strip()