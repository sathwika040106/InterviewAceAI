import google.generativeai as genai
from google.api_core.exceptions import ResourceExhausted

# ==========================================
# Gemini Configuration
# ==========================================

API_KEY = " "

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


# ==========================================
# Common Safe Function
# ==========================================

def safe_generate(prompt):

    try:

        response = model.generate_content(prompt)

        return response.text

    except ResourceExhausted:

        return """
❌ Gemini API quota exceeded.

Your free quota has finished.

Please:

1. Wait for quota reset
OR
2. Use another API Key
OR
3. Use Offline Question Bank

"""

    except Exception as e:

        return f"Error:\n{e}"


# ==========================================
# Resume Analysis
# ==========================================

def analyze_resume(resume):

    prompt = f"""
You are an ATS Resume Reviewer.

Analyze this resume.

Resume:

{resume}

Return:

⭐ ATS Score /100

✅ Strengths

❌ Weaknesses

💡 Missing Skills

🚀 Suggestions
"""

    return safe_generate(prompt)


# ==========================================
# Resume Score
# ==========================================

def resume_score(text):

    prompt = f"""
Analyze this resume.

{text}

Return:

Resume Score /100

Strengths

Weaknesses

Missing Skills

Suggestions
"""

    return safe_generate(prompt)


# ==========================================
# Technical Question
# ==========================================

def generate_question(language):

    prompt = f"""
Generate ONE {language} technical interview question.

Return ONLY the question.
"""

    return safe_generate(prompt)


# ==========================================
# Company Question
# ==========================================

def generate_company_question(company, language):

    prompt = f"""
Generate ONE {language} technical interview question asked in {company}.

Return ONLY the question.
"""

    return safe_generate(prompt)


# ==========================================
# Technical Evaluation
# ==========================================

def evaluate_answer(question, answer):

    prompt = f"""
Question:

{question}

Candidate Answer:

{answer}

Evaluate the answer.

Return:

⭐ Score /10

✅ Strengths

❌ Weaknesses

💡 Correct Answer

🚀 Suggestions
"""

    return safe_generate(prompt)


# ==========================================
# HR Question
# ==========================================

def generate_hr_question():

    prompt = """
Generate ONE HR Interview Question.

Return ONLY the question.
"""

    return safe_generate(prompt)


# ==========================================
# HR Evaluation
# ==========================================

def evaluate_hr_answer(question, answer):

    prompt = f"""
Question:

{question}

Candidate Answer:

{answer}

Evaluate it.

Return:

⭐ Score /10

✅ Strengths

❌ Weaknesses

💡 Better Answer

🚀 Suggestions
"""

    return safe_generate(prompt)


# ==========================================
# Aptitude Question
# ==========================================

def generate_aptitude_question(category):

    prompt = f"""
Generate ONE {category} aptitude MCQ.

Format:

Question:

A)

B)

C)

D)

Correct Answer:

Explanation:
"""

    return safe_generate(prompt)