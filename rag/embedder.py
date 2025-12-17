import json
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

MODEL_NAME = "all-MiniLM-L6-v2"
model = SentenceTransformer(MODEL_NAME)

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "shl_catalog.json")

def load_catalog(path=DATA_PATH):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def build_embeddings(catalog):
    texts = []
    for item in catalog:
        text = f"{item['name']} {item['description']} {' '.join(item['skills'])}"
        texts.append(text)

    embeddings = model.encode(texts)
    return embeddings

def build_faiss_index(embeddings):
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(np.array(embeddings))
    return index
