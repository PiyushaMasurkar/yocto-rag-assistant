
import chromadb
from embeddings import model, chunks

# STEP 1: Create a persistent ChromaDB client

client = chromadb.PersistentClient(
    path="./vector_db"
)

# STEP 2: Create a collection

collection = client.get_or_create_collection(
    name="yocto_documentation"
)

# STEP 3: Extract text from chunks

texts = [
    chunk.page_content
    for chunk in chunks
]

# STEP 4: Generate embeddings

embeddings = model.encode(
    texts,
    show_progress_bar=True
)

# STEP 5: Prepare unique IDs

ids = [
    f"chunk_{i}"
    for i in range(len(chunks))
]

# STEP 6: Extract metadata

metadatas = [
    {
        "page": int(chunk.metadata.get("page", 0)),
        "source": str(chunk.metadata.get("source", "unknown"))
    }
    for chunk in chunks
]

# STEP 7: Store records in smaller batches

BATCH_SIZE = 500

for start in range(0, len(chunks), BATCH_SIZE):

    end = min(start + BATCH_SIZE, len(chunks))

    collection.upsert(
        ids=ids[start:end],
        documents=texts[start:end],
        embeddings=embeddings[start:end].tolist(),
        metadatas=metadatas[start:end]
    )

    print(f"Stored records: {end}/{len(chunks)}")


# STEP 8: Display results

print("\n========== VECTOR DATABASE RESULTS ==========")

print("Total records stored:", collection.count())
print("Collection name:", collection.name)
print("Database created successfully!")

