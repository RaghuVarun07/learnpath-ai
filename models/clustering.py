import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import MultiLabelBinarizer
import pickle
import os

# All possible skills in our system
ALL_SKILLS = [
    "python", "pandas", "numpy", "matplotlib", "seaborn", "sql",
    "statistics", "probability", "machine learning", "deep learning",
    "neural networks", "pytorch", "tensorflow", "sklearn", "catboost",
    "lightgbm", "xgboost", "nlp", "transformers", "langchain", "llm",
    "rag", "embeddings", "power bi", "tableau", "excel", "docker",
    "mlflow", "fastapi", "streamlit", "aws", "gcp", "feature engineering",
    "data cleaning", "eda", "hypothesis testing", "a/b testing"
]

# User personas based on clusters
PERSONAS = {
    0: {
        "name": "Complete Beginner",
        "description": "Just starting your data journey!",
        "icon": "🌱"
    },
    1: {
        "name": "Python Learner",
        "description": "Know Python basics, ready for data tools!",
        "icon": "🐍"
    },
    2: {
        "name": "Data Analyst Ready",
        "description": "Strong in analysis, ready for advanced topics!",
        "icon": "📊"
    },
    3: {
        "name": "ML Practitioner",
        "description": "Solid ML skills, moving towards deployment!",
        "icon": "🤖"
    },
    4: {
        "name": "GenAI Explorer",
        "description": "Advanced skills, ready for cutting-edge AI!",
        "icon": "🚀"
    }
}

def encode_skills(user_skills):
    """Convert user skills list to binary vector"""
    skill_vector = []
    user_skills_lower = [s.lower().strip() for s in user_skills]
    for skill in ALL_SKILLS:
        skill_vector.append(1 if skill in user_skills_lower else 0)
    return np.array(skill_vector)

def train_clustering_model():
    """Train KMeans clustering model with sample data"""
    training_data = [
        # Complete beginners
        ["python"],
        ["excel"],
        [],
        ["python", "sql"],
        # Python learners
        ["python", "pandas", "numpy"],
        ["python", "matplotlib", "sql"],
        ["python", "pandas", "statistics"],
        # Data analyst ready
        ["python", "pandas", "numpy", "sql", "matplotlib", "statistics"],
        ["python", "sql", "power bi", "excel", "statistics"],
        ["pandas", "numpy", "seaborn", "sql", "hypothesis testing"],
        # ML practitioners
        ["python", "pandas", "sklearn", "machine learning", "statistics", "feature engineering"],
        ["python", "sklearn", "catboost", "lightgbm", "eda", "sql"],
        ["machine learning", "deep learning", "pytorch", "neural networks"],
        # GenAI explorers
        ["python", "langchain", "llm", "rag", "embeddings", "transformers"],
        ["nlp", "transformers", "pytorch", "langchain", "embeddings"],
        ["python", "sklearn", "langchain", "llm", "docker", "mlflow"],
    ]

    X = np.array([encode_skills(skills) for skills in training_data])

    model = KMeans(n_clusters=5, random_state=42, n_init=10)
    model.fit(X)

    # The persona each training sample was meant to belong to
    true_personas = [0]*4 + [1]*3 + [2]*3 + [3]*3 + [4]*3

    # Match each cluster to the persona most of its members belong to
    cluster_to_persona = {}
    for c in range(5):
        members = [true_personas[i] for i in range(len(true_personas)) if model.labels_[i] == c]
        cluster_to_persona[c] = max(set(members), key=members.count) if members else c

    model.cluster_to_persona = cluster_to_persona

    os.makedirs("models", exist_ok=True)
    with open("models/kmeans_model.pkl", "wb") as f:
        pickle.dump(model, f)

    print("✅ Clustering model trained and saved!")
    return model

def get_user_persona(user_skills):
    """Predict user persona based on their skills"""
    # Load or train model
    model_path = "models/kmeans_model.pkl"
    if os.path.exists(model_path):
        with open(model_path, "rb") as f:
            model = pickle.load(f)
    else:
        model = train_clustering_model()

    # Encode user skills
    skill_vector = encode_skills(user_skills).reshape(1, -1)

    # Predict cluster
    cluster = model.predict(skill_vector)[0]
    persona = PERSONAS[model.cluster_to_persona[cluster]]
    return {
        "cluster": int(cluster),
        "persona_name": persona["name"],
        "persona_description": persona["description"],
        "persona_icon": persona["icon"]
    }

def get_skill_gap(user_skills, target_role):
    """Calculate skill gap between user skills and target role requirements"""
    role_requirements = {
    "Data Analyst": [
        "python", "pandas", "numpy", "sql", "statistics",
        "matplotlib", "seaborn", "power bi", "excel", "eda"
    ],
    "ML Engineer": [
        "python", "sklearn", "machine learning", "deep learning",
        "feature engineering", "pandas", "numpy", "docker", "mlflow", "statistics"
    ],
    "GenAI Engineer": [
        "python", "langchain", "llm", "rag", "embeddings",
        "transformers", "nlp", "docker", "fastapi", "prompt engineering"
    ],
    "Data Scientist": [
        "python", "pandas", "sklearn", "statistics", "machine learning",
        "sql", "matplotlib", "hypothesis testing", "feature engineering", "eda"
    ],
    "Python Developer": [
        "python", "django", "flask", "fastapi", "rest api",
        "sql", "docker", "git", "testing", "object oriented programming"
    ],
    "Data Engineer": [
        "python", "sql", "spark", "airflow", "kafka",
        "docker", "aws", "data warehouse", "etl", "pipeline"
    ],
    "Business Analyst": [
        "sql", "excel", "power bi", "tableau", "statistics",
        "business analysis", "reporting", "data visualization", "python", "communication"
    ],
    "NLP Engineer": [
        "python", "nlp", "transformers", "huggingface", "bert",
        "text classification", "sentiment analysis", "langchain", "pytorch", "sklearn"
    ],
    "Computer Vision Engineer": [
        "python", "opencv", "pytorch", "cnn", "object detection",
        "image processing", "deep learning", "tensorflow", "yolo", "segmentation"
    ],
    "MLOps Engineer": [
        "python", "docker", "kubernetes", "mlflow", "airflow",
        "ci/cd", "aws", "fastapi", "git", "monitoring"
    ]
}

    required = role_requirements.get(target_role, [])
    user_skills_lower = [s.lower().strip() for s in user_skills]

    known = [s for s in required if s in user_skills_lower]
    missing = [s for s in required if s not in user_skills_lower]

    completion = len(known) / len(required) * 100 if required else 0

    return {
        "required_skills": required,
        "known_skills": known,
        "missing_skills": missing,
        "completion_percentage": round(completion, 1)
    }

if __name__ == "__main__":
    # Test the model
    train_clustering_model()
    test_skills = ["python", "pandas", "sql", "statistics"]
    persona = get_user_persona(test_skills)
    print(f"Persona: {persona}")
    gap = get_skill_gap(test_skills, "Data Analyst")
    print(f"Skill Gap: {gap}")
