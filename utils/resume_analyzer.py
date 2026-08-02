import fitz  # PyMuPDF
import os
from llm.gemini_client import generate_response

def extract_text_from_pdf(pdf_path):
    """Extract text from uploaded PDF resume"""
    try:
        doc = fitz.open(pdf_path)
        text = ""
        for page in doc:
            text += page.get_text()
        doc.close()
        return text.strip()
    except Exception as e:
        return f"Error reading PDF: {str(e)}"

def extract_skills_from_resume(resume_text):
    """Use LLM to extract skills from resume text"""
    prompt = f"""
You are an expert resume analyzer.

Analyze this resume and extract ALL technical skills mentioned.

Resume Text:
{resume_text[:3000]}

Return ONLY a Python list of skills in this exact format:
["skill1", "skill2", "skill3", ...]

Rules:
- Include programming languages, frameworks, tools, technologies
- Use lowercase for all skills
- Be specific (e.g. "pandas" not just "python libraries")
- Include soft skills only if clearly technical
- Return ONLY the list, nothing else
"""
    response = generate_response(prompt)

    # Parse the list from response
    try:
        # Clean response
        response = response.strip()
        if "```" in response:
            response = response.split("```")[1]
            if response.startswith("python"):
                response = response[6:]
        # Evaluate as Python list
        skills = eval(response.strip())
        if isinstance(skills, list):
            return [s.lower().strip() for s in skills]
    except:
        # Fallback — extract manually
        skills = []
        common_skills = [
            "python", "sql", "pandas", "numpy", "matplotlib", "seaborn",
            "scikit-learn", "tensorflow", "pytorch", "keras", "opencv",
            "machine learning", "deep learning", "nlp", "langchain",
            "docker", "git", "aws", "gcp", "azure", "fastapi", "flask",
            "django", "streamlit", "power bi", "tableau", "excel",
            "statistics", "data analysis", "eda", "feature engineering",
            "catboost", "lightgbm", "xgboost", "transformers", "huggingface"
        ]
        resume_lower = resume_text.lower()
        for skill in common_skills:
            if skill in resume_lower:
                skills.append(skill)
        return skills

    return []

def analyze_resume(resume_text, target_role, extracted_skills):
    """Generate detailed resume analysis using LLM"""
    prompt = f"""
You are an expert career advisor and resume analyst.

Candidate's Resume Summary:
{resume_text[:2000]}

Extracted Skills: {', '.join(extracted_skills)}
Target Role: {target_role}

Please provide a detailed resume analysis including:

1. **Overall Assessment** — Rate the resume out of 10 for {target_role} role
2. **Strong Points** — What's impressive about this resume
3. **Skill Match** — How well skills match {target_role} requirements
4. **Missing Skills** — Top 5 skills they should add for {target_role}
5. **Experience Gaps** — What experience is missing
6. **Action Plan** — 3 specific steps to improve this resume
7. **Interview Readiness** — How ready are they for {target_role} interviews

Keep the tone encouraging and constructive.
Format with clear sections and bullet points.
"""
    return generate_response(prompt)

def get_resume_score(extracted_skills, target_role):
    """Calculate resume match score for target role"""
    role_requirements = {
        "Data Analyst": [
            "python", "sql", "pandas", "numpy", "statistics",
            "matplotlib", "seaborn", "power bi", "excel", "eda"
        ],
        "ML Engineer": [
            "python", "scikit-learn", "machine learning", "deep learning",
            "feature engineering", "pandas", "numpy", "docker", "mlflow"
        ],
        "GenAI Engineer": [
            "python", "langchain", "llm", "rag", "embeddings",
            "transformers", "nlp", "docker", "fastapi", "prompt engineering"
        ],
        "Data Scientist": [
            "python", "pandas", "scikit-learn", "statistics",
            "machine learning", "sql", "matplotlib", "hypothesis testing"
        ]
    }

    required = role_requirements.get(target_role, [])
    extracted_lower = [s.lower() for s in extracted_skills]
    matched = [s for s in required if s in extracted_lower]
    missing = [s for s in required if s not in extracted_lower]
    score = len(matched) / len(required) * 100 if required else 0

    return {
        "score": round(score, 1),
        "matched_skills": matched,
        "missing_skills": missing,
        "total_required": len(required)
    }