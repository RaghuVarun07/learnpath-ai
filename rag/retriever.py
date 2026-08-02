import numpy as np
import pandas as pd
from rag.embeddings import get_embedding_model, generate_embeddings
from rag.vector_store import load_vector_store

def retrieve_courses(query, user_skills=None, level=None, top_k=5):
    """Retrieve most relevant courses for a given query"""

    # Load vector store
    index, df = load_vector_store()

    # Generate query embedding
    model = get_embedding_model()
    query_embedding = generate_embeddings([query], model).astype(np.float32)

    # Search in FAISS
    distances, indices = index.search(query_embedding, top_k * 2)

    # Get results
    results = []
    for i, idx in enumerate(indices[0]):
        if idx < len(df):
            course = df.iloc[idx].to_dict()
            course["relevance_score"] = float(1 / (1 + distances[0][i]))
            results.append(course)

    # Filter by level if specified
    if level and level != "All":
        results = [r for r in results if r.get("level") == level] or results

    # Filter out skills user already knows
    if user_skills:
        user_skills_lower = [s.lower().strip() for s in user_skills]
        def is_relevant(course):
            course_skills = str(course.get("skills", "")).lower()
            # Keep courses that have at least some skills user doesn't know
            course_skill_list = [s.strip() for s in course_skills.split(",")]
            new_skills = [s for s in course_skill_list if s not in user_skills_lower]
            return len(new_skills) > 0
        results = [r for r in results if is_relevant(r)] or results

    return results[:top_k]

def format_courses_for_llm(courses):
    """Format courses into text for LLM context"""
    formatted = []
    for i, course in enumerate(courses, 1):
        text = f"""
Course {i}: {course['title']}
Platform: {course['platform']}
Level: {course['level']}
Domain: {course['domain']}
Skills covered: {course['skills']}
Duration: {course['duration']}
Description: {course['description']}
"""
        formatted.append(text)
    return "\n".join(formatted)

if __name__ == "__main__":
    # Test retriever
    results = retrieve_courses(
        query="I want to learn data analysis with Python",
        user_skills=["python"],
        top_k=3
    )
    print(f"Found {len(results)} courses:")
    for r in results:
        print(f"  - {r['title']} ({r['platform']}) - Score: {r['relevance_score']:.3f}")