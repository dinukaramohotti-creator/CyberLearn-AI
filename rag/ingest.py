from pathlib import Path
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter

print("RAG ingest file running")

DATA_FOLDER = Path("data/cybersecurity_documents")

pdf_files = list(DATA_FOLDER.glob("*.pdf"))

print("Number of PDF files found:", len(pdf_files))

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=150
)

all_chunks = []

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

    print("Chunks created:", len(chunks))

print("\nTotal chunks created:", len(all_chunks))

print("\nPDF loading completed.")