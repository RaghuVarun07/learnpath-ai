# 🎓 LearnPath AI
### Personalized AI Learning Recommendation System

A full-stack AI web application that creates personalized learning paths using ML + GenAI.

## 🚀 Live Demo
[Click here to try LearnPath AI]: https://learnpath-ai.streamlit.app/

## ✨ Features
- 🤖 AI-powered personalized learning paths
- 📊 Skill gap analysis with visualizations
- 🎯 RAG-based course recommendations
- 📄 Resume analyzer with AI feedback
- 🎤 Mock interview generator
- 📺 YouTube resource recommendations
- 🔥 Daily learning streak tracker
- 🏆 Achievement badges system
- 👤 User profiles & progress tracking
- 💬 AI career advisor chatbot

## 🛠️ Tech Stack
- **Frontend:** Streamlit
- **LLM:** Groq API (Llama 3.3 70B)
- **RAG:** LangChain + FAISS
- **ML:** KMeans Clustering (Scikit-learn)
- **Embeddings:** Sentence Transformers
- **Database:** SQLite
- **Auth:** bcrypt
- **Visualization:** Plotly

## ⚙️ Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/RaghuVarun07/learnpath-ai.git
cd learnpath-ai
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
pip install torch==2.2.0+cpu --index-url https://download.pytorch.org/whl/cpu
```

### 4. Create .env file
```
GROQ_API_KEY=your_groq_api_key_here
```
Get a free API key at https://console.groq.com


### 5. Run the app
```
streamlit run app.py
```

## 📸 Screenshots

![Skill Gap Analysis](skill-gap.png)
![Dashboard](dashboard.png)
![Recommendations](recommendations.png)


## 📊 Data & Method

**Course catalog:** 50 sample courses (`data/courses.csv`) with 9 fields: title, platform, level, domain, skills, duration, URL and description. The catalog was generated with an LLM as sample data for this prototype.

**Learner personas (KMeans):** a skill profile is encoded as a binary vector over 37 skills. KMeans (scikit-learn, k = 5) is trained on 16 hand-written sample profiles and assigns each user to one of five personas: Complete Beginner, Python Learner, Data Analyst Ready, ML Practitioner and GenAI Explorer.

**Skill gap analysis:** compares the user's skills with the required skills for 10 target roles (for example Data Analyst) and shows the result as Plotly bar and radar charts with a completion percentage.

**Recommendations:** course descriptions are embedded with Sentence Transformers and indexed in FAISS. A RAG pipeline (LangChain + Llama 3.3 70B via Groq) builds a personalized 4-week learning path.

**Limitations:** the clustering uses a small synthetic training set and the catalog is sample data. Next steps are real learner data and a larger verified course catalog.
