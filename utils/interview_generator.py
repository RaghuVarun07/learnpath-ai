from llm.gemini_client import generate_response

def generate_interview_questions(target_role, interview_type, user_skills, difficulty):
    """Generate interview questions using LLM"""

    prompt = f"""
You are an expert technical interviewer at a top tech company.

Candidate Profile:
- Target Role: {target_role}
- Current Skills: {', '.join(user_skills) if user_skills else 'Beginner'}
- Interview Type: {interview_type}
- Difficulty Level: {difficulty}

Generate exactly 10 {interview_type} interview questions for a {target_role} role.

Rules:
- Questions must be specific to {target_role}
- Difficulty should be {difficulty}
- For Technical: focus on coding, concepts, tools
- For HR: focus on behavioral, situational questions
- For Case Study: focus on data problems, business scenarios

Return ONLY a JSON array in this exact format:
[
    {{
        "id": 1,
        "question": "question text here",
        "category": "category name",
        "difficulty": "{difficulty}",
        "hint": "brief hint for answering"
    }},
    ...
]

Return ONLY the JSON array, nothing else.
"""
    response = generate_response(prompt, max_tokens=2000)

    try:
        # Clean response
        response = response.strip()
        if "```" in response:
            response = response.split("```")[1]
            if response.startswith("json"):
                response = response[4:]
        import json
        questions = json.loads(response.strip())
        return questions
    except:
        # Fallback questions
        return [
            {"id": i+1,
             "question": f"Sample {interview_type} question {i+1} for {target_role}",
             "category": interview_type,
             "difficulty": difficulty,
             "hint": "Think about your experience"}
            for i in range(5)
        ]

def evaluate_answer(question, user_answer, target_role, interview_type):
    """Evaluate user's answer using LLM"""

    prompt = f"""
You are an expert interviewer evaluating a candidate's answer.

Role: {target_role}
Interview Type: {interview_type}
Question: {question}
Candidate's Answer: {user_answer}

Evaluate this answer and provide:
1. Score out of 10
2. What was good about the answer
3. What was missing or could be improved
4. A sample ideal answer (2-3 sentences)
5. One tip for next time

Return ONLY a JSON object in this exact format:
{{
    "score": 7,
    "good_points": "What was good...",
    "improvements": "What could be better...",
    "ideal_answer": "A better answer would be...",
    "tip": "Next time try to..."
}}

Return ONLY the JSON, nothing else.
"""
    response = generate_response(prompt, max_tokens=1000)

    try:
        response = response.strip()
        if "```" in response:
            response = response.split("```")[1]
            if response.startswith("json"):
                response = response[4:]
        import json
        evaluation = json.loads(response.strip())
        return evaluation
    except:
        return {
            "score": 5,
            "good_points": "You attempted the question",
            "improvements": "Try to be more specific",
            "ideal_answer": "A complete answer would cover the key concepts",
            "tip": "Practice more questions like this"
        }

def get_interview_summary(scores, target_role, interview_type):
    """Generate overall interview summary"""

    avg_score = sum(scores) / len(scores) if scores else 0

    prompt = f"""
You are an expert career coach summarizing a mock interview.

Candidate Details:
- Target Role: {target_role}
- Interview Type: {interview_type}
- Questions Attempted: {len(scores)}
- Individual Scores: {scores}
- Average Score: {avg_score:.1f}/10

Provide a motivating interview summary including:
1. Overall Performance Rating (Poor/Average/Good/Excellent)
2. Key Strengths shown in this interview
3. Top 3 areas to improve
4. Specific preparation tips for {target_role}
5. Encouragement message

Keep it concise, specific and motivating!
"""
    return generate_response(prompt, max_tokens=1000)