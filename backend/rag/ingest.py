from __future__ import annotations

import re
from pathlib import Path
from typing import List, Tuple

import chromadb
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer


PROJECT_ROOT = Path(__file__).resolve().parents[2]
KNOWLEDGE_BASE_DIR = PROJECT_ROOT / "knowledge_base"
VECTORSTORE_DIR = PROJECT_ROOT / "backend" / "vectorstore"
COLLECTION_NAME = "techmart_docs"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50


def extract_text_from_pdf(pdf_path: Path) -> str:
    reader = PdfReader(str(pdf_path))
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n\n".join(page for page in pages if page).strip()


def split_text(text: str, chunk_size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> List[str]:
    words = re.findall(r"\S+", text)
    if not words:
        return []

    chunks: List[str] = []
    start = 0
    while start < len(words):
        end = min(start + chunk_size, len(words))
        chunk_words = words[start:end]
        if not chunk_words:
            break
        chunks.append(" ".join(chunk_words))
        if end == len(words):
            break
        start += chunk_size - overlap
    return chunks


def build_index() -> Tuple[int, str]:
    VECTORSTORE_DIR.mkdir(parents=True, exist_ok=True)
    pdf_files = sorted(KNOWLEDGE_BASE_DIR.glob("*.pdf"))
    if not pdf_files:
        raise FileNotFoundError(f"No PDF files found in {KNOWLEDGE_BASE_DIR}")

    model = SentenceTransformer(EMBEDDING_MODEL)
    client = chromadb.PersistentClient(path=str(VECTORSTORE_DIR))
    collection = client.get_or_create_collection(name=COLLECTION_NAME, metadata={"hnsw:space": "cosine"})

    documents: List[str] = []
    metadatas: List[dict] = []
    ids: List[str] = []

    for pdf_path in pdf_files:
        text = extract_text_from_pdf(pdf_path)
        chunks = split_text(text)
        for index, chunk in enumerate(chunks):
            documents.append(chunk)
            metadatas.append({"source": pdf_path.name})
            ids.append(f"{pdf_path.stem}-{index}")

    if not documents:
        raise ValueError("No chunks were generated from the knowledge base")

    embeddings = model.encode(documents, convert_to_numpy=True, normalize_embeddings=True).tolist()
    collection.add(documents=documents, metadatas=metadatas, embeddings=embeddings, ids=ids)

    return len(documents), str(VECTORSTORE_DIR)


if __name__ == "__main__":
    count, path = build_index()
    print(f"Indexed {count} chunks from knowledge base into {path}")
