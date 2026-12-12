
# Yocto RAG Assistant

A Retrieval-Augmented Generation (RAG) application that answers questions using the official Yocto Project documentation.

The application retrieves relevant information from the Yocto documentation PDF and uses Google's Gemini API to generate context-aware answers.

## Features

- PDF document loading using PyPDFLoader
- Text chunking using RecursiveCharacterTextSplitter
- Semantic embeddings using Sentence Transformers
- Persistent vector storage using ChromaDB
- Similarity-based document retrieval
- Answer generation using Google Gemini API
- Context-based responses with PDF page references

## Architecture

```text
Yocto Documentation PDF
        |
        v
   PDF Loader
        |
        v
     Chunking
        |
        v
    Embeddings
        |
        v
     ChromaDB
        |
        v
   User Question
        |
        v
  Query Embedding
        |
        v
 Document Retrieval
        |
        v
 Context + Question
        |
        v
    Gemini API
        |
        v
   Generated Answer
```

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| PDF Processing | PyPDFLoader |
| Text Splitting | LangChain Text Splitters |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| LLM | Google Gemini API |

## Project Structure

```text
yocto-rag-assistant/
├── documents/
│   └── yocto.pdf
├── src/
│   ├── document_loader.py
│   ├── chunking.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── test_gemini.py
│   └── rag_pipeline.py
├── vector_db/
├── requirements.txt
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone Yhttps://github.com/PiyushaMasurkar/yocto-rag-assistant.git
cd yocto-rag-assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add the Yocto documentation

Place the PDF inside:

```text
documents/yocto.pdf
```

### 5. Configure Gemini API

Create an API key through Google AI Studio.

Set it securely in your terminal:

```bash
read -s -p "Enter Gemini API key: " GEMINI_API_KEY
export GEMINI_API_KEY
echo
```

### 6. Run the application

```bash
python src/rag_pipeline.py
```

## Current Progress

- [x] Project setup
- [x] PDF document loading
- [x] Text chunking
- [x] Embedding generation
- [x] ChromaDB integration
- [x] Document retrieval
- [x] Gemini API integration
- [x] Basic end-to-end RAG pipeline
- [ ] Retrieval quality evaluation
- [ ] Improved chunking and retrieval
- [ ] Source citation improvements
- [ ] Interactive user interface

## Future Scope

- Improve retrieval accuracy
- Add conversation history
- Add source-aware answer generation
- Explore agentic AI capabilities
- Explore Model Context Protocol (MCP) integration

## Project Goal

Build an intelligent documentation assistant that helps developers understand Yocto Project concepts through natural-language questions and answers.