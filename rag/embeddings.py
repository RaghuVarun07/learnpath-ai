from sentence_transformers import SentenceTransformer
import numpy as np
import pickle
import os

# Load the embedding model
MODEL_NAME = "all-MiniLM-L6-v2"

def get_embedding_model():
    """Load sentence transformer model"""
    print("⏳ Loading embedding model...")
    model = SentenceTransformer(MODEL_NAME)
    print("✅ Embedding model loaded!")
    return model

def generate_embeddings(texts, model=None):
    """Generate embeddings for a list of texts"""
    if model is None:
        model = get_embedding_model()
    embeddings = model.encode(texts, show_progress_bar=True)
    return embeddings

def save_embeddings(embeddings, filepath="data/embeddings.pkl"):
    """Save embeddings to disk"""
    with open(filepath, "wb") as f:
        pickle.dump(embeddings, f)
    print(f"✅ Embeddings saved to {filepath}")

def load_embeddings(filepath="data/embeddings.pkl"):
    """Load embeddings from disk"""
    if not os.path.exists(filepath):
        return None
    with open(filepath, "rb") as f:
        embeddings = pickle.load(f)
    print("✅ Embeddings loaded!")
    return embeddings

if __name__ == "__main__":
    # Test embeddings
    model = get_embedding_model()
    test_texts = ["Learn Python programming", "Machine learning with sklearn"]
    embeddings = generate_embeddings(test_texts, model)
    print(f"✅ Generated embeddings shape: {embeddings.shape}")