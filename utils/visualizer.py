import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

def plot_skill_gap(skill_gap_data):
    """Create skill gap bar chart"""
    required = skill_gap_data["required_skills"]
    known = skill_gap_data["known_skills"]
    missing = skill_gap_data["missing_skills"]

    skills = required
    values = [1 if s in known else 0 for s in skills]
    colors = ["#22c55e" if v == 1 else "#ef4444" for v in values]
    labels = ["✅ Known" if v == 1 else "❌ Missing" for v in values]

    fig = go.Figure(go.Bar(
        x=skills,
        y=[1] * len(skills),
        marker_color=colors,
        text=labels,
        textposition="inside",
        hovertemplate="<b>%{x}</b><br>Status: %{text}<extra></extra>"
    ))

    fig.update_layout(
        title=f"Skill Gap Analysis — {skill_gap_data['completion_percentage']}% Complete",
        xaxis_title="Skills Required",
        yaxis_visible=False,
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        height=300,
        margin=dict(t=50, b=50, l=20, r=20)
    )
    return fig

def plot_progress_chart(progress_data):
    """Create progress tracking donut chart"""
    if not progress_data:
        return None

    completed = len([p for p in progress_data if p["status"] == "completed"])
    in_progress = len([p for p in progress_data if p["status"] == "in_progress"])
    not_started = len([p for p in progress_data if p["status"] == "not_started"])

    fig = go.Figure(go.Pie(
        labels=["Completed", "In Progress", "Not Started"],
        values=[completed, in_progress, not_started],
        hole=0.6,
        marker_colors=["#22c55e", "#f59e0b", "#6b7280"]
    ))

    fig.update_layout(
        title="Your Learning Progress",
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        height=300,
        margin=dict(t=50, b=20, l=20, r=20)
    )
    return fig

def plot_persona_radar(user_skills):
    """Create radar chart of user skills"""
    categories = [
        "Python", "SQL", "Statistics",
        "Machine Learning", "Data Viz", "GenAI"
    ]

    skill_map = {
        "Python": ["python", "pandas", "numpy"],
        "SQL": ["sql"],
        "Statistics": ["statistics", "probability", "hypothesis testing"],
        "Machine Learning": ["machine learning", "sklearn", "catboost", "lightgbm"],
        "Data Viz": ["matplotlib", "seaborn", "power bi", "tableau", "plotly"],
        "GenAI": ["langchain", "llm", "rag", "embeddings", "transformers"]
    }

    user_skills_lower = [s.lower() for s in user_skills]
    values = []
    for cat, related_skills in skill_map.items():
        known = sum(1 for s in related_skills if s in user_skills_lower)
        score = min(known / len(related_skills) * 10, 10)
        values.append(round(score, 1))

    fig = go.Figure(go.Scatterpolar(
        r=values,
        theta=categories,
        fill="toself",
        fillcolor="rgba(99, 102, 241, 0.3)",
        line=dict(color="#6366f1", width=2),
        marker=dict(size=6, color="#6366f1")
    ))

    fig.update_layout(
        polar=dict(
            radialaxis=dict(visible=True, range=[0, 10])
        ),
        title="Your Skill Radar",
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        height=350,
        margin=dict(t=60, b=20, l=40, r=40)
    )
    return fig