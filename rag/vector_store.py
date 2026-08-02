import faiss
import numpy as np
import pandas as pd
import pickle
import os
from rag.embeddings import get_embedding_model, generate_embeddings

def build_vector_store(courses_path="data/courses.csv"):
    """Build FAISS vector store from courses dataset"""
    print("⏳ Building vector store...")

    # Load courses
    df = pd.read_csv(courses_path)

    # Create text representation for each course
    texts = []
    for _, row in df.iterrows():
        text = f"{row['title']} {row['domain']} {row['skills']} {row['description']} {row['level']}"
        texts.append(text)

    # Generate embeddings
    model = get_embedding_model()
    embeddings = generate_embeddings(texts, model)

    # Build FAISS index
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings.astype(np.float32))

    # Save index and data
    faiss.write_index(index, "data/faiss_index.bin")
    df.to_pickle("data/courses_df.pkl")

    print(f"✅ Vector store built with {len(df)} courses!")
    return index, df

def load_vector_store():
    """Load existing FAISS vector store"""
    index_path = "data/faiss_index.bin"
    df_path = "data/courses_df.pkl"

    if not os.path.exists(index_path) or not os.path.exists(df_path):
        return build_vector_store()

    index = faiss.read_index(index_path)
    df = pd.read_pickle(df_path)
    print("✅ Vector store loaded!")
    return index, df

if __name__ == "__main__":
    index, df = build_vector_store()
    print(f"Total courses indexed: {len(df)}")