
import chromadb
from sentence_transformers import SentenceTransformer

# STEP 1: Load the existing embedding model

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# STEP 2: Connect to the existing database

client = chromadb.PersistentClient(
    path="./vector_db"
)

# STEP 3: Access the existing collection

collection = client.get_collection(
    name="yocto_documentation"
)

# STEP 4: Ask a question

question = "What is the role of BitBake as a task execution engine in the Yocto Project?"

# STEP 5: Convert question into an embedding

question_embedding = model.encode(question)

# STEP 6: Search for similar document chunks

results = collection.query(
    query_embeddings=[question_embedding.tolist()],
    n_results=5
)

# STEP 7: Display retrieved results

print("\n========== RETRIEVAL RESULTS ==========")

for i in range(len(results["documents"][0])):

    print(f"\nResult {i + 1}")

    print("Document:")
    print(results["documents"][0][i])

    print("Metadata:")
    print(results["metadatas"][0][i])

    print("Distance:")
    print(results["distances"][0][i])
