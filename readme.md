# 🎓 LearnPath AI
### Personalized AI Learning Recommendation System

A full-stack AI web application that creates personalized learning paths using ML + GenAI.

## 🚀 Live Demo
[Click here to try LearnPath AI](#)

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
