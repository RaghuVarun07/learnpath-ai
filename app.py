import streamlit as st
import os

# Page config
st.set_page_config(
    page_title="LearnPath AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #0a0a1a 0%, #1a0a2e 25%, #0d1b2a 50%, #1a0a2e 75%, #0a0a1a 100%);
        background-size: 400% 400%;
        animation: bgShift 15s ease infinite;
    }
    @keyframes bgShift {
        0%   { background-position: 0% 50%; }
        50%  { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    .main .block-container {
        animation: pageSlideIn 0.5s ease;
        padding-top: 2rem;
    }
    @keyframes pageSlideIn {
        from { opacity:0; transform:translateY(20px); }
        to   { opacity:1; transform:translateY(0); }
    }
    section[data-testid="stSidebar"] {
        background: rgba(10,10,26,0.7) !important;
        backdrop-filter: blur(30px) !important;
        border-right: 1px solid rgba(139,92,246,0.15) !important;
        box-shadow: 4px 0 30px rgba(0,0,0,0.5) !important;
    }
    section[data-testid="stSidebar"] * {
        color: rgba(255,255,255,0.85) !important;
    }
    div[data-testid="metric-container"] {
        background: rgba(255,255,255,0.04) !important;
        backdrop-filter: blur(20px) !important;
        border-radius: 16px !important;
        border: 1px solid rgba(255,255,255,0.08) !important;
        box-shadow: 0 4px 24px rgba(0,0,0,0.3) !important;
        transition: all 0.3s ease !important;
        padding: 1.2rem !important;
    }
    div[data-testid="metric-container"]:hover {
        transform: translateY(-4px) !important;
        border-color: rgba(139,92,246,0.4) !important;
        box-shadow: 0 12px 40px rgba(139,92,246,0.2) !important;
    }
    .stButton > button {
        background: rgba(139,92,246,0.15) !important;
        backdrop-filter: blur(10px) !important;
        color: white !important;
        border: 1px solid rgba(139,92,246,0.4) !important;
        border-radius: 12px !important;
        font-weight: 600 !important;
        width: 100% !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 15px rgba(139,92,246,0.2) !important;
    }
    .stButton > button:hover {
        background: rgba(139,92,246,0.35) !important;
        border-color: rgba(139,92,246,0.8) !important;
        transform: translateY(-3px) !important;
        box-shadow: 0 12px 35px rgba(139,92,246,0.4) !important;
    }
    .stTextInput > div > div > input {
        background: rgba(255,255,255,0.04) !important;
        border: 1px solid rgba(255,255,255,0.1) !important;
        border-radius: 12px !important;
        color: white !important;
        transition: all 0.3s ease !important;
    }
    .stTextInput > div > div > input:focus {
        border-color: rgba(139,92,246,0.6) !important;
        box-shadow: 0 0 20px rgba(139,92,246,0.2) !important;
    }
    .stTabs [data-baseweb="tab-list"] {
        background: rgba(255,255,255,0.04) !important;
        backdrop-filter: blur(20px) !important;
        border-radius: 14px !important;
        padding: 5px !important;
        border: 1px solid rgba(255,255,255,0.08) !important;
    }
    .stTabs [aria-selected="true"] {
        background: rgba(139,92,246,0.3) !important;
        color: white !important;
        border: 1px solid rgba(139,92,246,0.5) !important;
        box-shadow: 0 4px 15px rgba(139,92,246,0.3) !important;
    }
    .main-header {
        font-size: 3rem;
        font-weight: 800;
        background: linear-gradient(135deg, #a78bfa, #60a5fa, #34d399, #a78bfa);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        padding: 1rem 0;
        animation: shimmerText 4s linear infinite;
    }
    @keyframes shimmerText {
        to { background-position: 200% center; }
    }
    .sub-header {
        text-align: center;
        color: rgba(255,255,255,0.5);
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
    .persona-card {
        background: rgba(139,92,246,0.1);
        backdrop-filter: blur(20px);
        border-radius: 20px;
        border: 1px solid rgba(139,92,246,0.25);
        padding: 2rem;
        text-align: center;
        margin: 1rem 0;
        box-shadow: 0 8px 32px rgba(139,92,246,0.15);
        transition: all 0.4s ease;
    }
    .persona-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 16px 50px rgba(139,92,246,0.3);
    }
    hr {
        border: none !important;
        height: 1px !important;
        background: linear-gradient(90deg, transparent, rgba(139,92,246,0.4), transparent) !important;
        margin: 1.5rem 0 !important;
    }
    ::-webkit-scrollbar { width: 6px; }
    ::-webkit-scrollbar-track { background: rgba(255,255,255,0.02); }
    ::-webkit-scrollbar-thumb { background: rgba(139,92,246,0.4); border-radius: 3px; }
    ::-webkit-scrollbar-thumb:hover { background: rgba(139,92,246,0.7); }
    .stFileUploader > div {
        background: rgba(255,255,255,0.03) !important;
        border: 2px dashed rgba(139,92,246,0.3) !important;
        border-radius: 16px !important;
        transition: all 0.3s ease !important;
    }
    .stRadio > div > label {
        background: rgba(255,255,255,0.03) !important;
        border-radius: 10px !important;
        padding: 8px 12px !important;
        border: 1px solid rgba(255,255,255,0.06) !important;
        transition: all 0.2s ease !important;
        width: 100% !important;
    }
    .stChatMessage {
        background: rgba(255,255,255,0.04) !important;
        backdrop-filter: blur(10px) !important;
        border-radius: 16px !important;
        border: 1px solid rgba(255,255,255,0.07) !important;
        margin: 0.5rem 0 !important;
    }
    @keyframes orbFloat1 {
        0%,100% { transform: translate(0,0) scale(1); }
        33% { transform: translate(60px,40px) scale(1.1); }
        66% { transform: translate(-30px,60px) scale(0.9); }
    }
    @keyframes orbFloat2 {
        0%,100% { transform: translate(0,0) scale(1); }
        33% { transform: translate(-50px,30px) scale(0.95); }
        66% { transform: translate(40px,-40px) scale(1.05); }
    }
    @keyframes orbFloat3 {
        0%,100% { transform: translate(0,0) scale(1); }
        50% { transform: translate(30px,-50px) scale(1.1); }
    }
    @keyframes floatUp {
        0% { transform:translateY(100vh); opacity:0; }
        10% { opacity:1; }
        90% { opacity:1; }
        100% { transform:translateY(-10vh); opacity:0; }
    }
    .orb-container {
        position: fixed;
        top: 0; left: 0;
        width: 100%; height: 100%;
        overflow: hidden;
        z-index: 0;
        pointer-events: none;
    }
    .orb1 {
        position: absolute;
        width: 600px; height: 600px;
        background: radial-gradient(circle, rgba(139,92,246,0.08) 0%, transparent 70%);
        top: -200px; left: -200px;
        animation: orbFloat1 20s ease-in-out infinite;
    }
    .orb2 {
        position: absolute;
        width: 500px; height: 500px;
        background: radial-gradient(circle, rgba(96,165,250,0.06) 0%, transparent 70%);
        top: 30%; right: -150px;
        animation: orbFloat2 25s ease-in-out infinite;
    }
    .orb3 {
        position: absolute;
        width: 400px; height: 400px;
        background: radial-gradient(circle, rgba(52,211,153,0.05) 0%, transparent 70%);
        bottom: -100px; left: 30%;
        animation: orbFloat3 18s ease-in-out infinite;
    }
    .p1 { position:absolute; width:3px; height:3px; background:rgba(139,92,246,0.6); border-radius:50%; left:15%; bottom:0; animation:floatUp 8s linear infinite; box-shadow:0 0 6px rgba(139,92,246,0.8); }
    .p2 { position:absolute; width:2px; height:2px; background:rgba(96,165,250,0.7); border-radius:50%; left:35%; bottom:0; animation:floatUp 12s linear infinite 3s; box-shadow:0 0 4px rgba(96,165,250,0.8); }
    .p3 { position:absolute; width:4px; height:4px; background:rgba(52,211,153,0.5); border-radius:50%; left:65%; bottom:0; animation:floatUp 10s linear infinite 1s; box-shadow:0 0 8px rgba(52,211,153,0.7); }
    .p4 { position:absolute; width:2px; height:2px; background:rgba(251,191,36,0.6); border-radius:50%; left:80%; bottom:0; animation:floatUp 9s linear infinite 4s; box-shadow:0 0 5px rgba(251,191,36,0.8); }
    .p5 { position:absolute; width:3px; height:3px; background:rgba(139,92,246,0.5); border-radius:50%; left:50%; bottom:0; animation:floatUp 11s linear infinite 2s; box-shadow:0 0 6px rgba(139,92,246,0.7); }
</style>
<div class="orb-container">
    <div class="orb1"></div>
    <div class="orb2"></div>
    <div class="orb3"></div>
    <div class="p1"></div>
    <div class="p2"></div>
    <div class="p3"></div>
    <div class="p4"></div>
    <div class="p5"></div>
</div>
""", unsafe_allow_html=True)

# Session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user" not in st.session_state:
    st.session_state.user = None
if "user_skills" not in st.session_state:
    st.session_state.user_skills = []
if "target_role" not in st.session_state:
    st.session_state.target_role = "Data Analyst"
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "learning_path" not in st.session_state:
    st.session_state.learning_path = None
if "chatbot" not in st.session_state:
    st.session_state.chatbot = None
if "show_landing" not in st.session_state:
    st.session_state.show_landing = True
if "streak" not in st.session_state:
    st.session_state.streak = None
# Imports
from database.auth import init_database, register_user, login_user, update_password, get_user_by_email
from database.progress import (init_progress_tables, save_user_profile,
                                get_user_profile, update_progress,
                                get_user_progress, save_feedback,
                                init_streak_table, update_streak, get_streak)
from models.clustering import get_user_persona, get_skill_gap, ALL_SKILLS
from rag.retriever import retrieve_courses
from llm.path_generator import generate_learning_path, generate_career_advice
from llm.chatbot import CareerChatbot
from utils.visualizer import plot_skill_gap, plot_progress_chart, plot_persona_radar

# Init DB
init_database()
init_progress_tables()
init_streak_table()

def show_landing_page():
    st.markdown("""
    <div style="text-align:center;padding:3rem 0 2rem;">
        <h1 style="font-size:3.5rem;font-weight:800;
        background:linear-gradient(135deg,#a78bfa,#60a5fa,#34d399);
        -webkit-background-clip:text;-webkit-text-fill-color:transparent;">
            🎓 LearnPath AI
        </h1>
        <p style="font-size:1.3rem;color:rgba(255,255,255,0.7);margin-top:1rem;">
            Your Personalized AI-Powered Learning Companion
        </p>
        <p style="font-size:1rem;color:rgba(255,255,255,0.5);">
            Tell us your skills → Get a personalized roadmap → Land your dream job!
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1.5, 1, 1.5])
    with col2:
        if st.button("🚀 Get Started Free!", key="landing_start"):
            st.session_state.show_landing = False
            st.rerun()

    st.divider()

    st.markdown("""
    <h2 style="text-align:center;color:white;margin-bottom:2rem;">
        ✨ What LearnPath AI Does For You
    </h2>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div style="background:rgba(99,102,241,0.2);border-radius:16px;
        padding:1.5rem;text-align:center;border:1px solid rgba(99,102,241,0.3);
        backdrop-filter:blur(10px);height:200px;">
            <div style="font-size:2.5rem;">🤖</div>
            <h3 style="color:white;margin:0.5rem 0;">AI Learning Paths</h3>
            <p style="color:rgba(255,255,255,0.6);font-size:0.9rem;">
                Personalized week-by-week plans generated by Llama AI
            </p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div style="background:rgba(16,185,129,0.2);border-radius:16px;
        padding:1.5rem;text-align:center;border:1px solid rgba(16,185,129,0.3);
        backdrop-filter:blur(10px);height:200px;">
            <div style="font-size:2.5rem;">📊</div>
            <h3 style="color:white;margin:0.5rem 0;">Skill Gap Analysis</h3>
            <p style="color:rgba(255,255,255,0.6);font-size:0.9rem;">
                See exactly which skills you're missing for your dream role
            </p>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div style="background:rgba(245,158,11,0.2);border-radius:16px;
        padding:1.5rem;text-align:center;border:1px solid rgba(245,158,11,0.3);
        backdrop-filter:blur(10px);height:200px;">
            <div style="font-size:2.5rem;">🎯</div>
            <h3 style="color:white;margin:0.5rem 0;">Smart Recommendations</h3>
            <p style="color:rgba(255,255,255,0.6);font-size:0.9rem;">
                RAG-powered course recommendations that match your profile
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.markdown("""
    <h2 style="text-align:center;color:white;margin-bottom:2rem;">
        🗺️ How It Works — 3 Simple Steps
    </h2>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div style="text-align:center;padding:1rem;background:rgba(255,255,255,0.03);
        border-radius:16px;border:1px solid rgba(255,255,255,0.06);backdrop-filter:blur(10px);">
            <div style="font-size:3rem;">📝</div>
            <h3 style="color:white;">Tell Us Your Skills</h3>
            <p style="color:rgba(255,255,255,0.6);font-size:0.9rem;">
                Select your current skills and choose your target role
            </p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div style="text-align:center;padding:1rem;background:rgba(255,255,255,0.03);
        border-radius:16px;border:1px solid rgba(255,255,255,0.06);backdrop-filter:blur(10px);">
            <div style="font-size:3rem;">🤖</div>
            <h3 style="color:white;">AI Analyzes Your Profile</h3>
            <p style="color:rgba(255,255,255,0.6);font-size:0.9rem;">
                Our ML + GenAI engine creates your personalized roadmap
            </p>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div style="text-align:center;padding:1rem;background:rgba(255,255,255,0.03);
        border-radius:16px;border:1px solid rgba(255,255,255,0.06);backdrop-filter:blur(10px);">
            <div style="font-size:3rem;">🚀</div>
            <h3 style="color:white;">Start Learning & Track</h3>
            <p style="color:rgba(255,255,255,0.6);font-size:0.9rem;">
                Follow your path, track progress and land your dream job!
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.markdown("""
    <h3 style="text-align:center;color:rgba(255,255,255,0.6);
    margin-bottom:1rem;font-size:1rem;">POWERED BY</h3>
    <div style="text-align:center;">
        <span style="background:rgba(99,102,241,0.3);color:#a78bfa;
        padding:6px 16px;border-radius:20px;margin:4px;display:inline-block;
        font-size:0.85rem;border:1px solid rgba(99,102,241,0.3);">🤖 Llama 3.3</span>
        <span style="background:rgba(16,185,129,0.3);color:#34d399;
        padding:6px 16px;border-radius:20px;margin:4px;display:inline-block;
        font-size:0.85rem;border:1px solid rgba(16,185,129,0.3);">🔗 LangChain RAG</span>
        <span style="background:rgba(245,158,11,0.3);color:#fbbf24;
        padding:6px 16px;border-radius:20px;margin:4px;display:inline-block;
        font-size:0.85rem;border:1px solid rgba(245,158,11,0.3);">⚡ FAISS</span>
        <span style="background:rgba(239,68,68,0.3);color:#f87171;
        padding:6px 16px;border-radius:20px;margin:4px;display:inline-block;
        font-size:0.85rem;border:1px solid rgba(239,68,68,0.3);">🧠 KMeans ML</span>
        <span style="background:rgba(59,130,246,0.3);color:#60a5fa;
        padding:6px 16px;border-radius:20px;margin:4px;display:inline-block;
        font-size:0.85rem;border:1px solid rgba(59,130,246,0.3);">🎨 Streamlit</span>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    col1, col2, col3 = st.columns([1.5, 1, 1.5])
    with col2:
        if st.button("🎓 Start Your Journey!", key="landing_end"):
            st.session_state.show_landing = False
            st.rerun()

def show_login_page():
    st.markdown('<h1 class="main-header">🎓 LearnPath AI</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Your Personalized AI Learning Companion</p>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        tab1, tab2, tab3 = st.tabs(["🔑 Login", "📝 Register", "🔓 Forgot Password"])

        with tab1:
            st.subheader("Welcome back!")
            username = st.text_input("Username", key="login_user")
            password = st.text_input("Password", type="password", key="login_pass")
            if st.button("Login", key="login_btn"):
                if username and password:
                    result = login_user(username, password)
                    if result["success"]:
                        st.session_state.logged_in = True
                        st.session_state.user = result
                        profile = get_user_profile(result["user_id"])
                        if profile:
                            st.session_state.user_skills = profile["skills"]
                            st.session_state.target_role = profile["target_role"]
                        streak = update_streak(result["user_id"])
                        st.session_state.streak = streak
                        st.success(f"Welcome back, {result['username']}! 🎉")
                        st.rerun()
                    else:
                        st.error(result["message"])
                else:
                    st.warning("Please fill in all fields!")

        with tab2:
            st.subheader("Create your account!")
            new_username = st.text_input("Username", key="reg_user")
            new_email = st.text_input("Email", key="reg_email")
            new_password = st.text_input("Password", type="password", key="reg_pass")
            if st.button("Register", key="reg_btn"):
                if new_username and new_email and new_password:
                    result = register_user(new_username, new_email, new_password)
                    if result["success"]:
                        st.success("Account created! Please login. 🎉")
                    else:
                        st.error(result["message"])
                else:
                    st.warning("Please fill in all fields!")

        with tab3:
            st.subheader("Reset your password!")
            st.info("Enter your registered email and set a new password.")
            reset_email = st.text_input("Registered Email", key="reset_email")
            new_pass = st.text_input("New Password", type="password", key="new_pass")
            confirm_pass = st.text_input("Confirm New Password", type="password", key="confirm_pass")
            if st.button("Reset Password", key="reset_btn"):
                if reset_email and new_pass and confirm_pass:
                    user = get_user_by_email(reset_email)
                    if not user:
                        st.error("❌ No account found with this email!")
                    elif new_pass != confirm_pass:
                        st.error("❌ Passwords do not match!")
                    elif len(new_pass) < 6:
                        st.warning("⚠️ Password must be at least 6 characters!")
                    else:
                        result = update_password(reset_email, new_pass)
                        if result["success"]:
                            st.success(f"✅ {result['message']} Please login!")
                        else:
                            st.error(result["message"])
                else:
                    st.warning("Please fill in all fields!")

def show_skill_assessment():
    st.markdown("## 🎯 Skill Assessment")
    st.write("Tell us about yourself so we can personalize your learning path!")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Your Current Skills")
        selected_skills = st.multiselect(
            "Select all skills you know:",
            options=ALL_SKILLS,
            default=st.session_state.user_skills
        )
    with col2:
        st.subheader("Your Goal")
        target_role = st.selectbox(
            "What role are you targeting?",
            ["Data Analyst", "ML Engineer", "GenAI Engineer", "Data Scientist", "Python Developer", "Data Engineer", "Business Analyst", "NLP Engineer", "Computer Vision Engineer", "MLOps Engineer"],
            index=["Data Analyst", "ML Engineer", "GenAI Engineer", "Data Scientist", "Python Developer", "Data Engineer", "Business Analyst", "NLP Engineer", "Computer Vision Engineer", "MLOps Engineer"].index(
                st.session_state.target_role)
            if st.session_state.target_role in
            ["Data Analyst", "ML Engineer", "GenAI Engineer", "Data Scientist", "Python Developer", "Data Engineer", "Business Analyst", "NLP Engineer", "Computer Vision Engineer", "MLOps Engineer"] else 0
        )
        experience_level = st.selectbox("Experience Level", ["Beginner", "Intermediate", "Advanced"])

    if st.button("🚀 Generate My Learning Path!"):
        if selected_skills:
            with st.spinner("🤖 AI is analyzing your profile..."):
                st.session_state.user_skills = selected_skills
                st.session_state.target_role = target_role
                save_user_profile(st.session_state.user["user_id"], selected_skills, target_role, experience_level)
                persona = get_user_persona(selected_skills)
                st.session_state.persona = persona
                path, courses = generate_learning_path(
                    user_name=st.session_state.user["username"],
                    user_skills=selected_skills,
                    target_role=target_role,
                    experience_level=experience_level,
                    persona=persona
                )
                st.session_state.learning_path = path
                st.session_state.recommended_courses = courses
                st.session_state.chatbot = CareerChatbot(user_skills=selected_skills, target_role=target_role)
            st.success("✅ Learning path generated!")
            st.rerun()
        else:
            st.warning("Please select at least one skill!")

def show_dashboard():
    user = st.session_state.user
    skills = st.session_state.user_skills
    role = st.session_state.target_role

    st.markdown(f"## 👋 Welcome, {user['username']}!")
    if not st.session_state.streak:
        streak_data = get_streak(user["user_id"])
        st.session_state.streak = streak_data
    else:
        streak_data = st.session_state.streak

    if streak_data:
        current = streak_data.get("current_streak", 0)
        longest = streak_data.get("longest_streak", 0)
        total = streak_data.get("total_days", 0)
        if current >= 30:
            flame = "🏆"
        elif current >= 14:
            flame = "💎"
        elif current >= 7:
            flame = "🔥"
        elif current >= 3:
            flame = "⚡"
        else:
            flame = "🌱"
        st.markdown(f"""
        <div style="background:linear-gradient(135deg,rgba(245,158,11,0.15),
        rgba(239,68,68,0.15));border-radius:16px;padding:1rem 1.5rem;
        border:1px solid rgba(245,158,11,0.3);margin-bottom:1rem;
        display:flex;align-items:center;justify-content:space-between;
        backdrop-filter:blur(10px);">
            <div style="display:flex;align-items:center;gap:1rem;">
                <span style="font-size:2.5rem;">{flame}</span>
                <div>
                    <div style="color:white;font-weight:700;font-size:1.2rem;">
                        {current} Day Streak!</div>
                    <div style="color:rgba(255,255,255,0.6);font-size:0.85rem;">
                        Keep learning every day!</div>
                </div>
            </div>
            <div style="display:flex;gap:2rem;text-align:center;">
                <div>
                    <div style="color:#fbbf24;font-weight:700;font-size:1.3rem;">
                    {longest}</div>
                    <div style="color:rgba(255,255,255,0.5);font-size:0.75rem;">
                    Best Streak</div>
                </div>
                <div>
                    <div style="color:#34d399;font-weight:700;font-size:1.3rem;">
                    {total}</div>
                    <div style="color:rgba(255,255,255,0.5);font-size:0.75rem;">
                    Total Days</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    skill_gap = get_skill_gap(skills, role)
    progress_data = get_user_progress(user["user_id"])
    completed = len([p for p in progress_data if p["status"] == "completed"])

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("🎯 Target Role", role)
    with col2:
        st.metric("✅ Skills Known", len(skills))
    with col3:
        st.metric("📊 Role Readiness", f"{skill_gap['completion_percentage']}%")
    with col4:
        st.metric("🏆 Courses Done", completed)

    st.divider()

    if hasattr(st.session_state, "persona"):
        persona = st.session_state.persona
        st.markdown(f"""
        <div class="persona-card">
            <h2>{persona['persona_icon']} {persona['persona_name']}</h2>
            <p>{persona['persona_description']}</p>
        </div>
        """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        fig_gap = plot_skill_gap(skill_gap)
        st.plotly_chart(fig_gap, use_container_width=True)
    with col2:
        fig_radar = plot_persona_radar(skills)
        st.plotly_chart(fig_radar, use_container_width=True)

def show_learning_path():
    st.markdown("## 📚 Your Personalized Learning Path")

    if not st.session_state.learning_path:
        st.info("👈 Please complete the Skill Assessment first!")
        return

    st.markdown(st.session_state.learning_path)
    st.divider()

    if hasattr(st.session_state, "recommended_courses"):
        st.subheader("🎯 Recommended Courses")
        for course in st.session_state.recommended_courses:
            with st.expander(f"📖 {course['title']} — {course['platform']}"):
                col1, col2 = st.columns(2)
                with col1:
                    st.write(f"**Level:** {course['level']}")
                    st.write(f"**Domain:** {course['domain']}")
                    st.write(f"**Duration:** {course['duration']}")
                with col2:
                    st.write(f"**Skills:** {course['skills']}")
                    status = st.selectbox("Progress",
                        ["not_started", "in_progress", "completed"],
                        key=f"status_{course['title']}")
                    rating = st.slider("Rate this course", 0, 5, 0, key=f"rating_{course['title']}")
                    if st.button("Save Progress", key=f"save_{course['title']}"):
                        update_progress(st.session_state.user["user_id"], course["title"], status, rating)
                        if rating > 0:
                            save_feedback(st.session_state.user["user_id"], course["title"], rating)
                        st.success("Progress saved! ✅")

def show_progress():
    st.markdown("## 📈 Your Learning Progress")
    progress_data = get_user_progress(st.session_state.user["user_id"])

    if not progress_data:
        st.info("No progress tracked yet. Start learning and mark courses as complete!")
        return

    fig = plot_progress_chart(progress_data)
    if fig:
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Course Progress Details")
    for p in progress_data:
        col1, col2, col3 = st.columns([3, 1, 1])
        with col1:
            st.write(f"📖 {p['course_title']}")
        with col2:
            status_emoji = {"completed": "✅", "in_progress": "🔄", "not_started": "⏳"}
            st.write(status_emoji.get(p["status"], "⏳"))
        with col3:
            if p["rating"]:
                st.write("⭐" * p["rating"])

def show_resume_analyzer():
    st.markdown("## 📄 Resume Analyzer")
    st.write("Upload your resume and get instant AI-powered feedback!")

    from utils.resume_analyzer import (extract_text_from_pdf,
                                        extract_skills_from_resume,
                                        analyze_resume,
                                        get_resume_score)
    import tempfile

    col1, col2 = st.columns(2)
    with col1:
        uploaded_file = st.file_uploader(
            "Upload your Resume (PDF)",
            type=["pdf"],
            help="Upload your resume in PDF format"
        )
    with col2:
        target_role = st.selectbox(
            "Target Role",
            ["Data Analyst", "ML Engineer", "GenAI Engineer", "Data Scientist", "Python Developer", "Data Engineer", "Business Analyst", "NLP Engineer", "Computer Vision Engineer", "MLOps Engineer"],
            key="resume_role"
        )

    if uploaded_file and st.button("🔍 Analyze My Resume!", key="analyze_btn"):
        with st.spinner("🤖 AI is analyzing your resume..."):
            with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                tmp.write(uploaded_file.read())
                tmp_path = tmp.name
            resume_text = extract_text_from_pdf(tmp_path)
            os.unlink(tmp_path)

            if "Error" in resume_text:
                st.error(resume_text)
                return

            extracted_skills = extract_skills_from_resume(resume_text)
            score_data = get_resume_score(extracted_skills, target_role)
            analysis = analyze_resume(resume_text, target_role, extracted_skills)

        st.divider()

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("🎯 Resume Match Score", f"{score_data['score']}%")
        with col2:
            st.metric("✅ Matched Skills", len(score_data['matched_skills']))
        with col3:
            st.metric("❌ Missing Skills", len(score_data['missing_skills']))

        st.divider()

        col1, col2 = st.columns(2)
        with col1:
            st.subheader("✅ Skills Found in Resume")
            if extracted_skills:
                for skill in extracted_skills:
                    st.markdown(f"""
                    <span style="background:rgba(16,185,129,0.2);color:#34d399;
                    padding:4px 12px;border-radius:20px;margin:3px;
                    display:inline-block;font-size:0.85rem;
                    border:1px solid rgba(16,185,129,0.3);">✅ {skill}</span>
                    """, unsafe_allow_html=True)
            else:
                st.warning("No skills detected!")

        with col2:
            st.subheader("❌ Missing Skills for Target Role")
            if score_data['missing_skills']:
                for skill in score_data['missing_skills']:
                    st.markdown(f"""
                    <span style="background:rgba(239,68,68,0.2);color:#f87171;
                    padding:4px 12px;border-radius:20px;margin:3px;
                    display:inline-block;font-size:0.85rem;
                    border:1px solid rgba(239,68,68,0.3);">❌ {skill}</span>
                    """, unsafe_allow_html=True)
            else:
                st.success("🎉 You have all required skills!")

        st.divider()
        st.subheader("🤖 AI Resume Analysis")
        st.markdown(analysis)
        st.divider()

        if extracted_skills:
            if st.button("🔄 Update My Profile With Resume Skills"):
                st.session_state.user_skills = extracted_skills
                save_user_profile(
                    st.session_state.user["user_id"],
                    extracted_skills, target_role, "Intermediate"
                )
                st.success("✅ Profile updated with resume skills!")
                st.balloons()

def show_interview_page():
    st.markdown("## 🎤 Mock Interview Generator")
    st.write("Practice interviews and get AI feedback on your answers!")

    from utils.interview_generator import (generate_interview_questions,
                                            evaluate_answer,
                                            get_interview_summary)

    if "interview_questions" not in st.session_state:
        st.session_state.interview_questions = []
    if "current_question" not in st.session_state:
        st.session_state.current_question = 0
    if "interview_answers" not in st.session_state:
        st.session_state.interview_answers = []
    if "interview_scores" not in st.session_state:
        st.session_state.interview_scores = []
    if "interview_started" not in st.session_state:
        st.session_state.interview_started = False
    if "interview_complete" not in st.session_state:
        st.session_state.interview_complete = False
    if "current_evaluation" not in st.session_state:
        st.session_state.current_evaluation = None
    if "answer_submitted" not in st.session_state:
        st.session_state.answer_submitted = False

    # ── Setup Screen ──
    if not st.session_state.interview_started:
        st.markdown("""
        <div style="background:rgba(99,102,241,0.1);border-radius:16px;
        padding:1.5rem;border:1px solid rgba(99,102,241,0.2);
        backdrop-filter:blur(10px);margin-bottom:1rem;">
            <h3 style="color:white;margin:0;">🎯 Configure Your Mock Interview</h3>
            <p style="color:rgba(255,255,255,0.6);margin:0.5rem 0 0;">
                Get 10 AI-generated questions and instant feedback on your answers
            </p>
        </div>
        """, unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3)
        with col1:
            target_role = st.selectbox(
                "🎯 Target Role",
                ["Data Analyst", "ML Engineer", "GenAI Engineer", "Data Scientist", "Python Developer", "Data Engineer", "Business Analyst", "NLP Engineer", "Computer Vision Engineer", "MLOps Engineer"],
                index=["Data Analyst", "ML Engineer",
                       "GenAI Engineer", "Data Scientist"].index(
                    st.session_state.target_role)
                if st.session_state.target_role in
                ["Data Analyst", "ML Engineer",
                 "GenAI Engineer", "Data Scientist"] else 0,
                key="interview_role"
            )
        with col2:
            interview_type = st.selectbox(
                "📋 Interview Type",
                ["Technical", "HR", "Case Study"],
                key="interview_type"
            )
        with col3:
            difficulty = st.selectbox(
                "⚡ Difficulty",
                ["Easy", "Medium", "Hard"],
                key="interview_difficulty"
            )

        st.divider()

        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown("""
            <div style="background:rgba(16,185,129,0.1);border-radius:12px;
            padding:1rem;text-align:center;border:1px solid rgba(16,185,129,0.2);">
                <div style="font-size:2rem;">❓</div>
                <div style="color:white;font-weight:600;">10 Questions</div>
                <div style="color:rgba(255,255,255,0.5);font-size:0.85rem;">AI Generated</div>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown("""
            <div style="background:rgba(245,158,11,0.1);border-radius:12px;
            padding:1rem;text-align:center;border:1px solid rgba(245,158,11,0.2);">
                <div style="font-size:2rem;">🤖</div>
                <div style="color:white;font-weight:600;">AI Evaluation</div>
                <div style="color:rgba(255,255,255,0.5);font-size:0.85rem;">Instant feedback</div>
            </div>
            """, unsafe_allow_html=True)
        with col3:
            st.markdown("""
            <div style="background:rgba(139,92,246,0.1);border-radius:12px;
            padding:1rem;text-align:center;border:1px solid rgba(139,92,246,0.2);">
                <div style="font-size:2rem;">📊</div>
                <div style="color:white;font-weight:600;">Score & Report</div>
                <div style="color:rgba(255,255,255,0.5);font-size:0.85rem;">Detailed summary</div>
            </div>
            """, unsafe_allow_html=True)

        st.divider()

        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("🚀 Start Mock Interview!", key="start_interview"):
                with st.spinner("🤖 AI is generating your questions..."):
                    questions = generate_interview_questions(
                        target_role=target_role,
                        interview_type=interview_type,
                        user_skills=st.session_state.user_skills,
                        difficulty=difficulty
                    )
                    st.session_state.interview_questions = questions
                    st.session_state.current_question = 0
                    st.session_state.interview_answers = []
                    st.session_state.interview_scores = []
                    st.session_state.interview_started = True
                    st.session_state.interview_complete = False
                    st.session_state.answer_submitted = False
                    st.session_state.current_evaluation = None
                    st.session_state.i_role = target_role
                    st.session_state.i_type = interview_type
                st.rerun()

    # ── Interview Complete Screen ──
    elif st.session_state.interview_complete:
        st.balloons()
        st.markdown("""
        <div style="background:rgba(16,185,129,0.1);border-radius:16px;
        padding:1.5rem;text-align:center;border:1px solid rgba(16,185,129,0.2);
        margin-bottom:1rem;">
            <h2 style="color:#34d399;">🎉 Interview Complete!</h2>
        </div>
        """, unsafe_allow_html=True)

        scores = st.session_state.interview_scores
        avg = sum(scores) / len(scores) if scores else 0

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("📊 Average Score", f"{avg:.1f}/10")
        with col2:
            st.metric("✅ Questions Done", len(scores))
        with col3:
            rating = "🌟 Excellent" if avg >= 8 else "👍 Good" if avg >= 6 else "📚 Keep Practicing"
            st.metric("🏆 Rating", rating)

        st.divider()

        st.subheader("📈 Question-by-Question Scores")
        for i, score in enumerate(scores):
            color = "#34d399" if score >= 7 else "#fbbf24" if score >= 5 else "#f87171"
            st.markdown(f"""
            <div style="display:flex;align-items:center;gap:1rem;
            padding:0.5rem;margin:0.3rem 0;background:rgba(255,255,255,0.03);
            border-radius:8px;border:1px solid rgba(255,255,255,0.06);">
                <span style="color:rgba(255,255,255,0.6);width:100px;">Question {i+1}</span>
                <div style="flex:1;background:rgba(255,255,255,0.05);
                border-radius:4px;height:8px;">
                    <div style="width:{score*10}%;height:100%;
                    background:{color};border-radius:4px;"></div>
                </div>
                <span style="color:{color};font-weight:600;width:50px;">{score}/10</span>
            </div>
            """, unsafe_allow_html=True)

        st.divider()

        with st.spinner("🤖 Generating your interview report..."):
            summary = get_interview_summary(
                scores=scores,
                target_role=st.session_state.get("i_role", "Data Analyst"),
                interview_type=st.session_state.get("i_type", "Technical")
            )
        st.subheader("🤖 AI Interview Report")
        st.markdown(summary)
        st.divider()

        col1, col2 = st.columns(2)
        with col1:
            if st.button("🔄 Try Again", key="retry_interview"):
                st.session_state.interview_started = False
                st.session_state.interview_complete = False
                st.session_state.interview_questions = []
                st.session_state.interview_scores = []
                st.rerun()
        with col2:
            if st.button("🎯 New Interview", key="new_interview"):
                st.session_state.interview_started = False
                st.session_state.interview_complete = False
                st.rerun()

    # ── Active Interview Screen ──
    else:
        questions = st.session_state.interview_questions
        current = st.session_state.current_question

        if current >= len(questions):
            st.session_state.interview_complete = True
            st.rerun()
            return

        progress = current / len(questions)
        st.markdown(f"""
        <div style="margin-bottom:1rem;">
            <div style="display:flex;justify-content:space-between;
            color:rgba(255,255,255,0.6);font-size:0.85rem;margin-bottom:4px;">
                <span>Question {current+1} of {len(questions)}</span>
                <span>{int(progress*100)}% Complete</span>
            </div>
            <div style="background:rgba(255,255,255,0.05);
            border-radius:4px;height:6px;">
                <div style="width:{progress*100}%;height:100%;
                background:linear-gradient(90deg,#8b5cf6,#60a5fa);
                border-radius:4px;"></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        q = questions[current]
        st.markdown(f"""
        <div style="background:rgba(139,92,246,0.1);border-radius:16px;
        padding:1.5rem;border:1px solid rgba(139,92,246,0.2);
        backdrop-filter:blur(10px);margin-bottom:1rem;">
            <div style="display:flex;justify-content:space-between;
            align-items:center;margin-bottom:0.5rem;">
                <span style="background:rgba(139,92,246,0.3);color:#a78bfa;
                padding:2px 10px;border-radius:20px;font-size:0.8rem;">
                    {q.get('category', 'General')}
                </span>
                <span style="background:rgba(245,158,11,0.2);color:#fbbf24;
                padding:2px 10px;border-radius:20px;font-size:0.8rem;">
                    {q.get('difficulty', 'Medium')}
                </span>
            </div>
            <h3 style="color:white;margin:0.5rem 0;">{q.get('question', '')}</h3>
        </div>
        """, unsafe_allow_html=True)

        with st.expander("💡 Show Hint"):
            st.info(q.get('hint', 'Think about your experience and knowledge'))

        # Only show answer input if not yet submitted
        if not st.session_state.answer_submitted:
            user_answer = st.text_area(
                "✍️ Your Answer:",
                placeholder="Type your answer here... Be specific and detailed!",
                height=150,
                key=f"answer_{current}"
            )

            col1, col2 = st.columns(2)
            with col1:
                if st.button("⏭️ Skip Question", key=f"skip_{current}"):
                    st.session_state.interview_scores.append(0)
                    st.session_state.interview_answers.append("Skipped")
                    st.session_state.current_question += 1
                    st.session_state.answer_submitted = False
                    st.session_state.current_evaluation = None
                    st.rerun()
            with col2:
                if st.button("✅ Submit Answer", key=f"submit_{current}"):
                    if user_answer.strip():
                        with st.spinner("🤖 Evaluating your answer..."):
                            evaluation = evaluate_answer(
                                question=q.get('question', ''),
                                user_answer=user_answer,
                                target_role=st.session_state.get("i_role", "Data Analyst"),
                                interview_type=st.session_state.get("i_type", "Technical")
                            )
                        st.session_state.current_evaluation = evaluation
                        st.session_state.answer_submitted = True
                        st.session_state.interview_scores.append(evaluation.get('score', 5))
                        st.session_state.interview_answers.append(user_answer)
                        st.rerun()
                    else:
                        st.warning("Please type your answer first!")

        # Show evaluation after submission
        if st.session_state.answer_submitted and st.session_state.current_evaluation:
            evaluation = st.session_state.current_evaluation
            score = evaluation.get('score', 5)
            color = "#34d399" if score >= 7 else "#fbbf24" if score >= 5 else "#f87171"

            st.markdown(f"""
            <div style="background:rgba(255,255,255,0.04);
            border-radius:16px;padding:1.5rem;
            border:1px solid rgba(255,255,255,0.08);margin-top:1rem;">
                <div style="text-align:center;margin-bottom:1rem;">
                    <span style="font-size:2.5rem;font-weight:700;
                    color:{color};">{score}/10</span>
                    <div style="color:rgba(255,255,255,0.5);font-size:0.85rem;">Your Score</div>
                </div>
                <div style="margin-bottom:0.8rem;">
                    <span style="color:#34d399;font-weight:600;">✅ Good Points:</span>
                    <p style="color:rgba(255,255,255,0.7);margin:0.3rem 0;">
                    {evaluation.get('good_points', '')}</p>
                </div>
                <div style="margin-bottom:0.8rem;">
                    <span style="color:#fbbf24;font-weight:600;">🔧 Improvements:</span>
                    <p style="color:rgba(255,255,255,0.7);margin:0.3rem 0;">
                    {evaluation.get('improvements', '')}</p>
                </div>
                <div style="margin-bottom:0.8rem;">
                    <span style="color:#60a5fa;font-weight:600;">💡 Ideal Answer:</span>
                    <p style="color:rgba(255,255,255,0.7);margin:0.3rem 0;">
                    {evaluation.get('ideal_answer', '')}</p>
                </div>
                <div>
                    <span style="color:#a78bfa;font-weight:600;">🎯 Tip:</span>
                    <p style="color:rgba(255,255,255,0.7);margin:0.3rem 0;">
                    {evaluation.get('tip', '')}</p>
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.divider()

            if current + 1 >= len(questions):
                if st.button("🏁 See Final Results!", key=f"finish_{current}"):
                    st.session_state.answer_submitted = False
                    st.session_state.current_evaluation = None
                    st.session_state.current_question += 1
                    st.session_state.interview_complete = True
                    st.rerun()
            else:
                if st.button("➡️ Next Question", key=f"next_{current}"):
                    st.session_state.answer_submitted = False
                    st.session_state.current_evaluation = None
                    st.session_state.current_question += 1
                    st.rerun()
def show_profile_page():
    st.markdown("## 👤 My Profile")

    user = st.session_state.user
    skills = st.session_state.user_skills
    role = st.session_state.target_role

    # Get stats
    skill_gap = get_skill_gap(skills, role)
    progress_data = get_user_progress(user["user_id"])
    completed = len([p for p in progress_data if p["status"] == "completed"])
    in_progress = len([p for p in progress_data if p["status"] == "in_progress"])

    # ── Profile Header ──
    st.markdown(f"""
    <div style="background:linear-gradient(135deg,rgba(139,92,246,0.2),rgba(96,165,250,0.2));
    border-radius:20px;padding:2rem;border:1px solid rgba(139,92,246,0.3);
    backdrop-filter:blur(20px);margin-bottom:1.5rem;">
        <div style="display:flex;align-items:center;gap:1.5rem;">
            <div style="width:80px;height:80px;border-radius:50%;
            background:linear-gradient(135deg,#8b5cf6,#60a5fa);
            display:flex;align-items:center;justify-content:center;
            font-size:2rem;font-weight:700;color:white;flex-shrink:0;">
                {user['username'][0].upper()}
            </div>
            <div>
                <h2 style="color:white;margin:0;font-size:1.8rem;">
                    {user['username'].title()}
                </h2>
                <p style="color:rgba(255,255,255,0.6);margin:0.3rem 0;">
                    🎯 Targeting: <strong style="color:#a78bfa;">{role}</strong>
                </p>
                <p style="color:rgba(255,255,255,0.5);margin:0;font-size:0.85rem;">
                    📧 {user.get('email', 'Not provided')}
                </p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Stats Row ──
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("🧠 Skills Known", len(skills))
    with col2:
        st.metric("📊 Role Readiness", f"{skill_gap['completion_percentage']}%")
    with col3:
        st.metric("✅ Courses Done", completed)
    with col4:
        st.metric("🔄 In Progress", in_progress)

    st.divider()

    # ── Achievements / Badges ──
    st.subheader("🏆 Achievements")

    badges = []
    if len(skills) >= 1:
        badges.append(("🌱", "First Skill", "Added your first skill!"))
    if len(skills) >= 5:
        badges.append(("⭐", "Skill Collector", "Know 5+ skills!"))
    if len(skills) >= 10:
        badges.append(("🔥", "Skill Master", "Know 10+ skills!"))
    if completed >= 1:
        badges.append(("📚", "First Course", "Completed first course!"))
    if completed >= 3:
        badges.append(("🎓", "Learner", "Completed 3+ courses!"))
    if skill_gap['completion_percentage'] >= 50:
        badges.append(("🚀", "Halfway There", "50% ready for target role!"))
    if skill_gap['completion_percentage'] >= 80:
        badges.append(("💎", "Almost Ready", "80%+ ready for target role!"))
    if st.session_state.learning_path:
        badges.append(("🗺️", "Pathfinder", "Generated learning path!"))
    # Streak badges
    streak_data = get_streak(user["user_id"])
    current_streak = streak_data.get("current_streak", 0)
    if current_streak >= 3:
        badges.append(("⚡", "3 Day Streak", "Logged in 3 days in a row!"))
    if current_streak >= 7:
        badges.append(("🔥", "Week Warrior", "7 day streak achieved!"))
    if current_streak >= 14:
        badges.append(("💎", "Fortnight Focus", "14 day streak achieved!"))
    if current_streak >= 30:
        badges.append(("🏆", "Monthly Master", "30 day streak achieved!"))
    if badges:
        cols = st.columns(4)
        for i, (icon, name, desc) in enumerate(badges):
            with cols[i % 4]:
                st.markdown(f"""
                <div style="background:rgba(255,255,255,0.04);border-radius:12px;
                padding:1rem;text-align:center;border:1px solid rgba(255,255,255,0.08);
                margin-bottom:0.5rem;transition:all 0.3s ease;">
                    <div style="font-size:2rem;">{icon}</div>
                    <div style="color:white;font-weight:600;font-size:0.9rem;
                    margin:0.3rem 0;">{name}</div>
                    <div style="color:rgba(255,255,255,0.5);font-size:0.75rem;">
                    {desc}</div>
                </div>
                """, unsafe_allow_html=True)
    else:
        st.info("Complete tasks to earn badges! 🏆")

    st.divider()

    # ── Skills Section ──
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("🧠 My Skills")
        if skills:
            for skill in skills:
                st.markdown(f"""
                <span style="background:rgba(139,92,246,0.2);color:#a78bfa;
                padding:4px 12px;border-radius:20px;margin:3px;
                display:inline-block;font-size:0.85rem;
                border:1px solid rgba(139,92,246,0.3);">
                ✅ {skill}</span>
                """, unsafe_allow_html=True)
        else:
            st.info("No skills added yet! Go to Skill Assessment.")

    with col2:
        st.subheader("❌ Skills to Learn")
        missing = skill_gap.get('missing_skills', [])
        if missing:
            for skill in missing:
                st.markdown(f"""
                <span style="background:rgba(239,68,68,0.2);color:#f87171;
                padding:4px 12px;border-radius:20px;margin:3px;
                display:inline-block;font-size:0.85rem;
                border:1px solid rgba(239,68,68,0.3);">
                📌 {skill}</span>
                """, unsafe_allow_html=True)
        else:
            st.success("🎉 You have all required skills!")

    st.divider()

    # ── Edit Profile ──
    st.subheader("✏️ Edit Profile")

    with st.expander("Update your target role & experience"):
        new_role = st.selectbox(
            "Target Role",
            ["Data Analyst", "ML Engineer", "GenAI Engineer", "Data Scientist", "Python Developer", "Data Engineer", "Business Analyst", "NLP Engineer", "Computer Vision Engineer", "MLOps Engineer"],
            index=["Data Analyst", "ML Engineer",
                   "GenAI Engineer", "Data Scientist"].index(role)
            if role in ["Data Analyst", "ML Engineer",
                        "GenAI Engineer", "Data Scientist"] else 0,
            key="profile_role"
        )
        new_experience = st.selectbox(
            "Experience Level",
            ["Beginner", "Intermediate", "Advanced"],
            key="profile_experience"
        )
        if st.button("💾 Save Changes", key="save_profile"):
            st.session_state.target_role = new_role
            save_user_profile(
                user["user_id"],
                skills,
                new_role,
                new_experience
            )
            st.success("✅ Profile updated successfully!")
            st.rerun()

    st.divider()

    # ── Learning Journey Timeline ──
    st.subheader("📅 Learning Journey")
    if progress_data:
        for p in progress_data:
            status_color = {
                "completed": "#34d399",
                "in_progress": "#fbbf24",
                "not_started": "#6b7280"
            }
            status_icon = {
                "completed": "✅",
                "in_progress": "🔄",
                "not_started": "⏳"
            }
            color = status_color.get(p["status"], "#6b7280")
            icon = status_icon.get(p["status"], "⏳")
            st.markdown(f"""
            <div style="display:flex;align-items:center;gap:1rem;
            padding:0.8rem 1rem;margin:0.4rem 0;
            background:rgba(255,255,255,0.03);border-radius:10px;
            border-left:3px solid {color};
            border-top:1px solid rgba(255,255,255,0.05);
            border-right:1px solid rgba(255,255,255,0.05);
            border-bottom:1px solid rgba(255,255,255,0.05);">
                <span style="font-size:1.2rem;">{icon}</span>
                <div style="flex:1;">
                    <div style="color:white;font-size:0.9rem;
                    font-weight:500;">{p['course_title']}</div>
                    <div style="color:rgba(255,255,255,0.4);
                    font-size:0.75rem;">{p['status'].replace('_',' ').title()}</div>
                </div>
                <div style="color:{color};font-size:0.85rem;font-weight:600;">
                    {'⭐' * (p['rating'] or 0) if p['rating'] else ''}
                </div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("Start learning courses to see your journey here! 🚀")
def show_youtube_recommendations():
    st.markdown("## 📺 YouTube Learning Resources")
    st.write("Free YouTube tutorials matched to your skills!")

    from utils.youtube_recommender import get_videos_for_skills, search_youtube_videos

    skills = st.session_state.user_skills
    role = st.session_state.target_role

    if not skills:
        st.warning("👈 Please complete Skill Assessment first to get recommendations!")
        return

    # Search by skill or topic
    col1, col2 = st.columns([3, 1])
    with col1:
        search_query = st.text_input(
            "🔍 Search for any topic:",
            placeholder="e.g. pandas, machine learning, sql...",
            key="youtube_search"
        )
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        search_btn = st.button("🔍 Search", key="yt_search_btn")

    if search_query and search_btn:
        with st.spinner("🔍 Finding best tutorials..."):
            videos = search_youtube_videos(search_query, max_results=6)
        st.subheader(f"📺 Results for '{search_query}'")
        display_videos(videos)
        st.divider()

    # Recommended based on skills
    st.subheader("🎯 Recommended For Your Skills")
    st.write(f"Based on your profile targeting **{role}**")

    with st.spinner("🔍 Loading recommendations..."):
        skill_videos = get_videos_for_skills(skills, max_per_skill=2)

    if skill_videos:
        for skill, videos in skill_videos.items():
            st.markdown(f"""
            <div style="background:rgba(139,92,246,0.1);border-radius:12px;
            padding:0.8rem 1.2rem;margin:1rem 0 0.5rem;
            border:1px solid rgba(139,92,246,0.2);">
                <h4 style="color:#a78bfa;margin:0;">📚 {skill.title()} Tutorials</h4>
            </div>
            """, unsafe_allow_html=True)
            display_videos(videos)

def display_videos(videos):
    """Display YouTube video cards"""
    if not videos:
        st.info("No videos found for this topic!")
        return

    cols = st.columns(min(len(videos), 3))
    for i, video in enumerate(videos[:3]):
        with cols[i % 3]:
            st.markdown(f"""
            <div style="background:rgba(255,255,255,0.04);border-radius:12px;
            overflow:hidden;border:1px solid rgba(255,255,255,0.08);
            margin-bottom:1rem;transition:all 0.3s ease;">
                <img src="{video.get('thumbnail', '')}"
                style="width:100%;height:140px;object-fit:cover;"
                onerror="this.style.display='none'">
                <div style="padding:0.8rem;">
                    <div style="color:white;font-weight:600;font-size:0.85rem;
                    margin-bottom:0.3rem;line-height:1.3;
                    display:-webkit-box;-webkit-line-clamp:2;
                    -webkit-box-orient:vertical;overflow:hidden;">
                        {video.get('title', 'Tutorial')[:60]}
                    </div>
                    <div style="color:#a78bfa;font-size:0.75rem;margin-bottom:0.5rem;">
                        📺 {video.get('channel', 'YouTube')}
                    </div>
                    <div style="color:rgba(255,255,255,0.5);font-size:0.75rem;
                    margin-bottom:0.8rem;">
                        {video.get('description', '')[:60]}...
                    </div>
                    <a href="{video.get('url', '#')}" target="_blank"
                    style="background:rgba(239,68,68,0.8);color:white;
                    padding:5px 12px;border-radius:6px;text-decoration:none;
                    font-size:0.8rem;font-weight:600;">
                        ▶ Watch Now
                    </a>
                </div>
            </div>
            """, unsafe_allow_html=True)
def show_chatbot():
    st.markdown("## 🤖 AI Career Advisor")
    st.write("Ask me anything about your learning journey!")

    if not st.session_state.chatbot:
        st.session_state.chatbot = CareerChatbot(
            user_skills=st.session_state.user_skills,
            target_role=st.session_state.target_role
        )

    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    if prompt := st.chat_input("Ask your career question..."):
        with st.chat_message("user"):
            st.write(prompt)
        st.session_state.chat_history.append({"role": "user", "content": prompt})

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = st.session_state.chatbot.send_message(prompt)
            st.write(response)
        st.session_state.chat_history.append({"role": "assistant", "content": response})

# ── MAIN ──
if not st.session_state.logged_in:
    if st.session_state.show_landing:
        show_landing_page()
    else:
        show_login_page()
else:
    with st.sidebar:
        st.markdown("### 🎓 LearnPath AI")
        st.write(f"👤 {st.session_state.user['username']}")
        st.divider()
        page = st.radio("Navigate", [
            "🏠 Dashboard",
            "👤 Profile",
            "🎯 Skill Assessment",
            "📚 Learning Path",
            "📈 Progress",
            "🤖 AI Chatbot",
            "📄 Resume Analyzer",
            "🎤 Mock Interview",
            "📺 YouTube Resources"
        ])
        st.divider()
        if st.button("🚪 Logout"):
            st.session_state.logged_in = False
            st.session_state.user = None
            st.session_state.chat_history = []
            st.session_state.learning_path = None
            st.rerun()

    if page == "🏠 Dashboard":
        show_dashboard()
    elif page == "👤 Profile":
        show_profile_page()
    elif page == "🎯 Skill Assessment":
        show_skill_assessment()
    elif page == "📚 Learning Path":
        show_learning_path()
    elif page == "📈 Progress":
        show_progress()
    elif page == "🤖 AI Chatbot":
        show_chatbot()
    elif page == "📄 Resume Analyzer":
        show_resume_analyzer()
    elif page == "🎤 Mock Interview":
        show_interview_page()
    elif page == "📺 YouTube Resources":
        show_youtube_recommendations()