from pathlib import Path
import fitz

from app.rag.chunker import chunk_text
from app.rag.embeddings import get_embedding
from app.rag.vectorstore import collection


PDF_FOLDER = Path(
    r"D:\PSX Index Brochure Chatbot\PSX Index brochures"
)


def extract_text_from_pdf(pdf_path):

    doc = fitz.open(pdf_path)

    pages = []

    for page_num in range(len(doc)):

        page = doc[page_num]

        text = page.get_text()

        pages.append({
            "page": page_num + 1,
            "text": text
        })

    return pages


def ingest_pdf(pdf_path):

    print(f"\nProcessing: {pdf_path.name}")

    pages = extract_text_from_pdf(pdf_path)

    total_chunks = 0

    for page_data in pages:

        page_num = page_data["page"]

        text = page_data["text"]

        if not text.strip():
            continue

        chunks = chunk_text(text)

        for i, chunk in enumerate(chunks):

            embedding = get_embedding(chunk)

            chunk_id = f"{pdf_path.stem}_page{page_num}_chunk{i}"

            metadata = {
                "source": pdf_path.name,
                "page": page_num
            }

            collection.add(
                ids=[chunk_id],
                documents=[chunk],
                embeddings=[embedding],
                metadatas=[metadata]
            )

            total_chunks += 1

    print(f"Stored {total_chunks} chunks")


def main():

    pdf_files = PDF_FOLDER.glob("*.pdf")

    for pdf in pdf_files:

        ingest_pdf(pdf)

    print("\nDONE")
    print("All brochures stored in ChromaDB")


if __name__ == "__main__":
    main()
    