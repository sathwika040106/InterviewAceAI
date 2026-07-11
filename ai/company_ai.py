from ai.gemini_ai import model


def generate_company_question(company, language):

    prompt = f"""
You are a senior interviewer at {company}.

Generate ONE {language} interview question.

Return only the question.
"""

    response = model.generate_content(prompt)

    return response.text.strip()