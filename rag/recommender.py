from genai_reasoner import generate_reason
import numpy as np
from sentence_transformers import SentenceTransformer
from embedder import load_catalog, build_embeddings, build_faiss_index

model = SentenceTransformer("all-MiniLM-L6-v2")

catalog = load_catalog()
embeddings = build_embeddings(catalog)
index = build_faiss_index(embeddings)

def recommend(job_description, top_k=3):
    query_embedding = model.encode([job_description])
    distances, indices = index.search(np.array(query_embedding), top_k)

    seen = set()
    recommendations = []

    for idx in indices[0]:
        item = catalog[idx]
        if item["id"] in seen:
            continue

        seen.add(item["id"])

        recommendations.append({
    "assessment_name": item["name"],
    "test_type": item["test_type"],
    "skills": item["skills"],
    "reason": generate_reason(job_description, item)
})



    return recommendations
