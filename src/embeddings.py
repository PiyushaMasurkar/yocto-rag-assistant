
from sentence_transformers import SentenceTransformer
from chunking import chunks


# STEP 1: Load the embedding model
print("Loading embedding model...")

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

print("Model loaded successfully!")


# STEP 2: Extract text from chunks
texts = [
    chunk.page_content
    for chunk in chunks
]


# STEP 3: Generate embeddings
print("\nGenerating embeddings...")

embeddings = model.encode(
    texts,
    show_progress_bar=True
)


# STEP 4: Display results
print("\n========== EMBEDDING RESULTS ==========")

print("Total chunks:", len(texts))

print("Embedding shape:", embeddings.shape)

print("\nFirst chunk:")
print(texts[0][:200])

print("\nFirst embedding:")
print(embeddings[0][:10])
