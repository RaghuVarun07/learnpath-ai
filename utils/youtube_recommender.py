import requests
import os
from dotenv import load_dotenv

load_dotenv()

YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")

def search_youtube_videos(query, max_results=5):
    """Search YouTube for relevant tutorials"""

    # If no API key use a fallback
    if not YOUTUBE_API_KEY:
        return get_fallback_videos(query)

    try:
        url = "https://www.googleapis.com/youtube/v3/search"
        params = {
            "part": "snippet",
            "q": f"{query} tutorial for beginners",
            "type": "video",
            "maxResults": max_results,
            "key": YOUTUBE_API_KEY,
            "relevanceLanguage": "en",
            "videoDuration": "medium"
        }
        response = requests.get(url, params=params)
        data = response.json()

        videos = []
        for item in data.get("items", []):
            video_id = item["id"]["videoId"]
            title = item["snippet"]["title"]
            channel = item["snippet"]["channelTitle"]
            description = item["snippet"]["description"][:100]
            thumbnail = item["snippet"]["thumbnails"]["medium"]["url"]

            videos.append({
                "title": title,
                "channel": channel,
                "description": description,
                "thumbnail": thumbnail,
                "url": f"https://www.youtube.com/watch?v={video_id}",
                "video_id": video_id
            })
        return videos

    except Exception as e:
        return get_fallback_videos(query)

def get_fallback_videos(query):
    """Return curated YouTube links when no API key"""
    query_lower = query.lower()

    curated = {
        "python": [
            {"title": "Python for Beginners - Full Course", "channel": "freeCodeCamp",
             "url": "https://www.youtube.com/watch?v=rfscVS0vtbw",
             "description": "Learn Python programming from scratch!",
             "thumbnail": "https://img.youtube.com/vi/rfscVS0vtbw/mqdefault.jpg"},
            {"title": "Python Tutorial for Beginners", "channel": "Programming with Mosh",
             "url": "https://www.youtube.com/watch?v=_uQrJ0TkZlc",
             "description": "Complete Python tutorial for beginners",
             "thumbnail": "https://img.youtube.com/vi/_uQrJ0TkZlc/mqdefault.jpg"},
        ],
        "pandas": [
            {"title": "Pandas Tutorial - Data Analysis with Python", "channel": "freeCodeCamp",
             "url": "https://www.youtube.com/watch?v=vmEHCJofslg",
             "description": "Master Pandas for data analysis!",
             "thumbnail": "https://img.youtube.com/vi/vmEHCJofslg/mqdefault.jpg"},
            {"title": "Pandas Crash Course", "channel": "Keith Galli",
             "url": "https://www.youtube.com/watch?v=2uvysYbKdjM",
             "description": "Complete Pandas crash course",
             "thumbnail": "https://img.youtube.com/vi/2uvysYbKdjM/mqdefault.jpg"},
        ],
        "sql": [
            {"title": "SQL Tutorial - Full Database Course", "channel": "freeCodeCamp",
             "url": "https://www.youtube.com/watch?v=HXV3zeQKqGY",
             "description": "Complete SQL database course for beginners",
             "thumbnail": "https://img.youtube.com/vi/HXV3zeQKqGY/mqdefault.jpg"},
            {"title": "SQL Full Course", "channel": "Edureka",
             "url": "https://www.youtube.com/watch?v=BPHAr4QGGVE",
             "description": "SQL full course in 5 hours",
             "thumbnail": "https://img.youtube.com/vi/BPHAr4QGGVE/mqdefault.jpg"},
        ],
        "machine learning": [
            {"title": "Machine Learning Full Course", "channel": "freeCodeCamp",
             "url": "https://www.youtube.com/watch?v=i_LwzRVP7bg",
             "description": "Complete machine learning course!",
             "thumbnail": "https://img.youtube.com/vi/i_LwzRVP7bg/mqdefault.jpg"},
            {"title": "Machine Learning Crash Course", "channel": "Google Developers",
             "url": "https://www.youtube.com/watch?v=KNAWp2S3w94",
             "description": "Google's machine learning crash course",
             "thumbnail": "https://img.youtube.com/vi/KNAWp2S3w94/mqdefault.jpg"},
        ],
        "deep learning": [
            {"title": "Deep Learning with PyTorch", "channel": "freeCodeCamp",
             "url": "https://www.youtube.com/watch?v=V_xro1bcAuA",
             "description": "Complete deep learning course with PyTorch",
             "thumbnail": "https://img.youtube.com/vi/V_xro1bcAuA/mqdefault.jpg"},
            {"title": "Neural Networks from Scratch", "channel": "Sentdex",
             "url": "https://www.youtube.com/watch?v=Wo5dMEP_BbI",
             "description": "Build neural networks from scratch",
             "thumbnail": "https://img.youtube.com/vi/Wo5dMEP_BbI/mqdefault.jpg"},
        ],
        "power bi": [
            {"title": "Power BI Full Course", "channel": "freeCodeCamp",
             "url": "https://www.youtube.com/watch?v=NNSHu0rkew8",
             "description": "Complete Power BI tutorial for beginners",
             "thumbnail": "https://img.youtube.com/vi/NNSHu0rkew8/mqdefault.jpg"},
            {"title": "Power BI Tutorial for Beginners", "channel": "Guy in a Cube",
             "url": "https://www.youtube.com/watch?v=AGrl-H87pRU",
             "description": "Power BI beginner tutorial",
             "thumbnail": "https://img.youtube.com/vi/AGrl-H87pRU/mqdefault.jpg"},
        ],
        "langchain": [
            {"title": "LangChain Full Course", "channel": "freeCodeCamp",
             "url": "https://www.youtube.com/watch?v=lG7Uxts9SXs",
             "description": "Complete LangChain course for beginners",
             "thumbnail": "https://img.youtube.com/vi/lG7Uxts9SXs/mqdefault.jpg"},
            {"title": "LangChain Crash Course", "channel": "Nicholas Renotte",
             "url": "https://www.youtube.com/watch?v=MoqgmWV1fm8",
             "description": "Build LLM apps with LangChain",
             "thumbnail": "https://img.youtube.com/vi/MoqgmWV1fm8/mqdefault.jpg"},
        ],
        "docker": [
            {"title": "Docker Tutorial for Beginners", "channel": "TechWorld with Nana",
             "url": "https://www.youtube.com/watch?v=3c-iBn73dDE",
             "description": "Complete Docker tutorial for beginners",
             "thumbnail": "https://img.youtube.com/vi/3c-iBn73dDE/mqdefault.jpg"},
            {"title": "Docker Full Course", "channel": "freeCodeCamp",
             "url": "https://www.youtube.com/watch?v=fqMOX6JJhGo",
             "description": "Docker full course for beginners",
             "thumbnail": "https://img.youtube.com/vi/fqMOX6JJhGo/mqdefault.jpg"},
        ],
        "statistics": [
            {"title": "Statistics Full Course", "channel": "freeCodeCamp",
             "url": "https://www.youtube.com/watch?v=xxpc-HPKN28",
             "description": "Complete statistics course for data science",
             "thumbnail": "https://img.youtube.com/vi/xxpc-HPKN28/mqdefault.jpg"},
            {"title": "Statistics for Data Science", "channel": "StatQuest",
             "url": "https://www.youtube.com/watch?v=qBigTkBLU6g",
             "description": "Statistics made easy for data science",
             "thumbnail": "https://img.youtube.com/vi/qBigTkBLU6g/mqdefault.jpg"},
        ],
        "nlp": [
            {"title": "NLP with Python Full Course", "channel": "freeCodeCamp",
             "url": "https://www.youtube.com/watch?v=X2vAabgKiuM",
             "description": "Complete NLP course with Python",
             "thumbnail": "https://img.youtube.com/vi/X2vAabgKiuM/mqdefault.jpg"},
            {"title": "Hugging Face Transformers Tutorial", "channel": "Sentdex",
             "url": "https://www.youtube.com/watch?v=GSt00_-0ncQ",
             "description": "Learn Hugging Face Transformers",
             "thumbnail": "https://img.youtube.com/vi/GSt00_-0ncQ/mqdefault.jpg"},
        ],
        "java": [
            {"title": "Java Full Course for Beginners", "channel": "freeCodeCamp",
             "url": "https://www.youtube.com/watch?v=A74TOX803D0",
             "description": "Complete Java programming course",
             "thumbnail": "https://img.youtube.com/vi/A74TOX803D0/mqdefault.jpg"},
            {"title": "Java Tutorial for Beginners", "channel": "Programming with Mosh",
             "url": "https://www.youtube.com/watch?v=eIrMbAQSU34",
             "description": "Java tutorial from scratch",
             "thumbnail": "https://img.youtube.com/vi/eIrMbAQSU34/mqdefault.jpg"},
        ],
        "tableau": [
            {"title": "Tableau Full Course", "channel": "freeCodeCamp",
             "url": "https://www.youtube.com/watch?v=TPMlZxRRaBQ",
             "description": "Complete Tableau tutorial for beginners",
             "thumbnail": "https://img.youtube.com/vi/TPMlZxRRaBQ/mqdefault.jpg"},
            {"title": "Tableau Tutorial for Beginners", "channel": "Edureka",
             "url": "https://www.youtube.com/watch?v=jEgVto5QME8",
             "description": "Learn Tableau from scratch",
             "thumbnail": "https://img.youtube.com/vi/jEgVto5QME8/mqdefault.jpg"},
        ],
        "excel": [
            {"title": "Excel Full Course", "channel": "freeCodeCamp",
             "url": "https://www.youtube.com/watch?v=Vl0H-qTclOg",
             "description": "Complete Excel course for beginners",
             "thumbnail": "https://img.youtube.com/vi/Vl0H-qTclOg/mqdefault.jpg"},
            {"title": "Excel Tutorial for Beginners", "channel": "Kevin Stratvert",
             "url": "https://www.youtube.com/watch?v=PSNXoAs2FtQ",
             "description": "Learn Excel from scratch",
             "thumbnail": "https://img.youtube.com/vi/PSNXoAs2FtQ/mqdefault.jpg"},
        ],
        "git": [
            {"title": "Git and GitHub Full Course", "channel": "freeCodeCamp",
             "url": "https://www.youtube.com/watch?v=RGOj5yH7evk",
             "description": "Complete Git and GitHub tutorial",
             "thumbnail": "https://img.youtube.com/vi/RGOj5yH7evk/mqdefault.jpg"},
            {"title": "Git Tutorial for Beginners", "channel": "Programming with Mosh",
             "url": "https://www.youtube.com/watch?v=8JJ101D3knE",
             "description": "Learn Git from scratch",
             "thumbnail": "https://img.youtube.com/vi/8JJ101D3knE/mqdefault.jpg"},
        ],
        "spark": [
            {"title": "Apache Spark Full Course", "channel": "freeCodeCamp",
             "url": "https://www.youtube.com/watch?v=zC9cnh8rJd0",
             "description": "Complete Apache Spark tutorial",
             "thumbnail": "https://img.youtube.com/vi/zC9cnh8rJd0/mqdefault.jpg"},
        ],
        "tensorflow": [
            {"title": "TensorFlow Full Course", "channel": "freeCodeCamp",
             "url": "https://www.youtube.com/watch?v=tPYj3fFJGjk",
             "description": "Complete TensorFlow tutorial",
             "thumbnail": "https://img.youtube.com/vi/tPYj3fFJGjk/mqdefault.jpg"},
        ],
        "pytorch": [
            {"title": "PyTorch Full Course", "channel": "freeCodeCamp",
             "url": "https://www.youtube.com/watch?v=V_xro1bcAuA",
             "description": "Complete PyTorch tutorial",
             "thumbnail": "https://img.youtube.com/vi/V_xro1bcAuA/mqdefault.jpg"},
        ],
        "aws": [
            {"title": "AWS Full Course", "channel": "freeCodeCamp",
             "url": "https://www.youtube.com/watch?v=ulprqHHWlng",
             "description": "Complete AWS tutorial for beginners",
             "thumbnail": "https://img.youtube.com/vi/ulprqHHWlng/mqdefault.jpg"},
        ],
        "fastapi": [
            {"title": "FastAPI Full Course", "channel": "freeCodeCamp",
             "url": "https://www.youtube.com/watch?v=0sOvCWFmrtA",
             "description": "Complete FastAPI tutorial",
             "thumbnail": "https://img.youtube.com/vi/0sOvCWFmrtA/mqdefault.jpg"},
        ],
    }

    # Find best match
    for key, videos in curated.items():
        if key in query_lower:
            return videos

    # Default fallback
    # Default fallback — show multiple YouTube search results
    search_url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}+tutorial+for+beginners"
    return [
        {"title": f"{query.title()} Full Course - freeCodeCamp",
         "channel": "freeCodeCamp",
         "url": f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}+full+course+freecodecamp",
         "description": f"Free complete {query} course by freeCodeCamp",
         "thumbnail": "https://yt3.googleusercontent.com/ytc/AOPolaQGaRqnWlByzmjGPExGAEIqCnlGBJQzSijh0z_B=s176-c-k-c0x00ffffff-no-rj"},
        {"title": f"{query.title()} Tutorial for Beginners",
         "channel": "Programming with Mosh",
         "url": f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}+tutorial+mosh",
         "description": f"Learn {query} from scratch with Mosh",
         "thumbnail": "https://yt3.googleusercontent.com/ytc/AOPolaQb2Ew-RnRCerQMDKzn8_j45KBd7PNnHGbZtWB8=s176-c-k-c0x00ffffff-no-rj"},
        {"title": f"Learn {query.title()} in 2025 - Complete Tutorial",
         "channel": "Traversy Media",
         "url": f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}+traversy+media",
         "description": f"Complete {query} tutorial by Traversy Media",
         "thumbnail": "https://yt3.googleusercontent.com/ytc/AOPolaRfwfJG4kWcXSHBnVGRrq_vTBPtSCHUHmH-9pMg=s176-c-k-c0x00ffffff-no-rj"},
        {"title": f"{query.title()} Crash Course",
         "channel": "Academind",
         "url": f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}+crash+course",
         "description": f"Quick {query} crash course",
         "thumbnail": "https://yt3.googleusercontent.com/ytc/AOPolaR5ouFxBNn_E0vQHrU5MG9Aw-iLqxTdgEr1XMHD=s176-c-k-c0x00ffffff-no-rj"},
        {"title": f"{query.title()} - Search All Tutorials",
         "channel": "YouTube Search",
         "url": search_url,
         "description": f"Search all {query} tutorials on YouTube",
         "thumbnail": "https://img.youtube.com/vi/default/mqdefault.jpg"},
    ]

def get_videos_for_skills(skills, max_per_skill=2):
    """Get YouTube videos for a list of skills"""
    all_videos = {}
    for skill in skills[:5]:  # Limit to 5 skills
        videos = search_youtube_videos(skill, max_per_skill)
        if videos:
            all_videos[skill] = videos
    return all_videos