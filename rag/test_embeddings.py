from embedder import load_catalog, build_embeddings, build_faiss_index

catalog = load_catalog()
embeddings = build_embeddings(catalog)
index = build_faiss_index(embeddings)

print("Embeddings created successfully ✅")
print("Embedding shape:", embeddings.shape)
print("FAISS index size:", index.ntotal)
