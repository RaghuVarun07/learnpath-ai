from llm.gemini_client import generate_response
from rag.retriever import retrieve_courses, format_courses_for_llm

def generate_learning_path(user_name, user_skills, target_role, experience_level, persona):
    """Generate personalized learning path using Gemini + RAG"""

    # Retrieve relevant courses using RAG
    query = f"Learn {target_role} skills {' '.join(user_skills)}"
    courses = retrieve_courses(query, user_skills=user_skills, top_k=6)
    courses_context = format_courses_for_llm(courses)

    # Build prompt
    prompt = f"""
You are an expert career advisor and learning path generator.

Student Profile:
- Name: {user_name}
- Current Skills: {', '.join(user_skills) if user_skills else 'Beginner - no skills yet'}
- Target Role: {target_role}
- Experience Level: {experience_level}
- Learning Persona: {persona['persona_name']} - {persona['persona_description']}

Available Courses (from our course catalog):
{courses_context}

Please create a personalized week-by-week learning path for this student.
Your response should include:

1. A warm personalized greeting using their name
2. Assessment of their current level
3. A clear week-by-week learning plan (4-6 weeks) using the courses above
4. Specific topics to focus on each week
5. Motivational tips
6. Expected outcome after completing the plan

Keep the tone friendly, encouraging and specific.
Format with clear sections and bullet points.
"""

    response = generate_response(prompt)
    return response, courses

def generate_career_advice(user_skills, target_role, question):
    """Generate career advice for specific questions"""

    prompt = f"""
You are an expert career advisor for tech and data science roles.

User's current skills: {', '.join(user_skills) if user_skills else 'Beginner'}
Target role: {target_role}
Question: {question}

Please provide helpful, specific and actionable advice.
Keep response concise (under 200 words) and encouraging.
"""

    return generate_response(prompt)

if __name__ == "__main__":
    # Test
    test_skills = ["python", "pandas", "sql"]
    persona = {
        "persona_name": "Python Learner",
        "persona_description": "Know Python basics, ready for data tools!"
    }
    path, courses = generate_learning_path(
        user_name="Varun",
        user_skills=test_skills,
        target_role="Data Analyst",
        experience_level="Beginner",
        persona=persona
    )
    print(path)