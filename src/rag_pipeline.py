
import os
import chromadb

from sentence_transformers import SentenceTransformer
from google import genai


# STEP 1: Connect to Gemini

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

client = genai.Client(api_key=api_key)


# STEP 2: Load the embedding model

print("Loading embedding model...")

embedding_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)


# STEP 3: Connect to ChromaDB

db_client = chromadb.PersistentClient(
    path="./vector_db"
)

collection = db_client.get_collection(
    name="yocto_documentation"
)


# STEP 4: Get user question

question = input("\nAsk a question about Yocto: ")


# STEP 5: Convert question into embedding

question_embedding = embedding_model.encode(question)


# STEP 6: Retrieve relevant chunks

results = collection.query(
    query_embeddings=[question_embedding.tolist()],
    n_results=3
)


# STEP 7: Prepare context

retrieved_documents = results["documents"][0]
retrieved_metadata = results["metadatas"][0]

context = ""

for i, document in enumerate(retrieved_documents):

    page = retrieved_metadata[i]["page"] + 1

    context += f"""
    Source: Yocto Documentation, PDF page {page}

    Content:
    {document}

    """


# STEP 8: Create prompt

prompt = f"""
You are a helpful Yocto Project documentation assistant.

Answer the user's question using ONLY the provided context.

Rules:
1. Do not invent information.
2. Explain concepts in simple language.
3. If the context does not contain the answer,
   say that the documentation context is insufficient.
4. Mention the relevant PDF page number.

CONTEXT:
{context}

USER QUESTION:
{question}

ANSWER:
"""


# STEP 9: Generate answer using Gemini

print("\nGenerating answer...\n")

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)


# STEP 10: Display answer

print("=" * 60)
print("YOCTO RAG ASSISTANT")
print("=" * 60)

print(response.text)
