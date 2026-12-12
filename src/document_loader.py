
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader

# Find the project directory
PROJECT_DIR = Path(__file__).resolve().parents[1]

# Find the documents folder
DOCUMENTS_DIR = PROJECT_DIR / "documents"


def load_documents():

    # Find all PDF files
    pdf_files = list(DOCUMENTS_DIR.glob("*.pdf"))

    all_documents = []

    if not pdf_files:
        print("No PDF files found!")
        return all_documents

    for pdf_file in pdf_files:

        print(f"Loading: {pdf_file.name}")

        loader = PyPDFLoader(str(pdf_file))

        pages = loader.load()

        all_documents.extend(pages)

        print(f"Pages loaded: {len(pages)}")

    print("Total pages:", len(all_documents))

    return all_documents


# Run this file directly to test document loading
if __name__ == "__main__":
    documents = load_documents()
    print("Documents loaded successfully:", len(documents))
