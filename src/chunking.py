
from langchain_text_splitters import RecursiveCharacterTextSplitter
from document_loader import load_documents


# STEP 1: Load the original documents
documents = load_documents()


# STEP 2: Create the text splitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
    length_function=len,
    separators=["\n\n", "\n", " ", ""]
)


# STEP 3: Split documents into chunks
chunks = text_splitter.split_documents(documents)


# STEP 4: Display results
print("\n========== CHUNKING RESULTS ==========")

print("Total original pages:", len(documents))
print("Total chunks created:", len(chunks))


# STEP 5: Display the first chunk
if chunks:

    print("\n========== FIRST CHUNK ==========")

    print(chunks[0].page_content)

    print("\n========== FIRST CHUNK METADATA ==========")

    print(chunks[0].metadata)


# STEP 6: Display the length of the first chunk
if chunks:
    print("\nFirst chunk character count:",
          len(chunks[0].page_content))


# STEP 7: Analyse chunk sizes

chunk_lengths = [
    len(chunk.page_content)
    for chunk in chunks
]

print("\n========== CHUNK SIZE ANALYSIS ==========")

print("Total chunks:", len(chunk_lengths))

print("Smallest chunk:", min(chunk_lengths))

print("Largest chunk:", max(chunk_lengths))

print(
    "Average chunk size:",
    round(sum(chunk_lengths) / len(chunk_lengths), 2)
)

# Display first 10 chunk sizes
print("\nFirst 10 chunk sizes:")

for i, length in enumerate(chunk_lengths[:10]):
    print(f"Chunk {i + 1}: {length} characters")
