from __future__ import annotations

from pathlib import Path
from typing import List, Dict, Any

import chromadb
from sentence_transformers import SentenceTransformer


PROJECT_ROOT = Path(__file__).resolve().parents[2]
VECTORSTORE_DIR = PROJECT_ROOT / "backend" / "vectorstore"
COLLECTION_NAME = "techmart_docs"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


def retrieve(query: str, k: int = 4) -> List[Dict[str, Any]]:
    model = SentenceTransformer(EMBEDDING_MODEL)
    client = chromadb.PersistentClient(path=str(VECTORSTORE_DIR))
    collection = client.get_collection(name=COLLECTION_NAME)
    query_embedding = model.encode(query, convert_to_numpy=True, normalize_embeddings=True).tolist()
    results = collection.query(query_embeddings=[query_embedding], n_results=k)

    items: List[Dict[str, Any]] = []
    for document, source, distance in zip(
        results.get("documents", [[]])[0],
        results.get("metadatas", [[]])[0],
        results.get("distances", [[]])[0],
    ):
        score = round(1 - float(distance), 4)
        items.append({"text": document, "source": source.get("source", "unknown"), "score": score})
    return items
