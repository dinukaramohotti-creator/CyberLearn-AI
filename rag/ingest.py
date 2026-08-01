from pathlib import Path
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from vector_store import get_vector_store


print("RAG ingest file running")

DATA_FOLDER = Path("data/cybersecurity_documents")

pdf_files = list(DATA_FOLDER.glob("*.pdf"))

print("Number of PDF files found:", len(pdf_files))

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=150
)

all_chunks = []
all_metadatas = []

for pdf_file in pdf_files:
    print("\nReading:", pdf_file.name)

    reader = PdfReader(pdf_file)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text

    print("Characters extracted:", len(text))

    chunks = text_splitter.split_text(text)

    all_chunks.extend(chunks)

    # Save the PDF name and chunk number for every chunk
    for chunk_number in range(len(chunks)):
        all_metadatas.append(
            {
                "source": pdf_file.name,
                "chunk_number": chunk_number
            }
        )

    print("Chunks created:", len(chunks))

print("\nTotal chunks created:", len(all_chunks))

print("Connecting to ChromaDB...")

collection = get_vector_store()

print("ChromaDB connected successfully.")

collection.add(
    documents=all_chunks,
    metadatas=all_metadatas,
    ids=[f"chunk_{i}" for i in range(len(all_chunks))]
)

print("All chunks stored in ChromaDB successfully.")

print("\nPDF loading completed.")