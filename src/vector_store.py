"""
ChromaDB Vector Store Manager
Handles document indexing, embeddings, and similarity search for the RAG engine.
"""
import os
import glob
import chromadb
from chromadb.utils import embedding_functions
from typing import List, Dict

# Persist directory
CHROMA_PATH = "chroma_db"
COLLECTION_NAME = "industrial_knowledge_v2"

class SimpleTFIDFEmbeddingFunction(embedding_functions.EmbeddingFunction):
    """Lightweight fallback embedding function using character & word n-grams."""
    def __init__(self):
        pass

    def name(self) -> str:
        return "simple_tfidf"

    def __call__(self, input: List[str]) -> List[List[float]]:
        embeddings = []
        vocab = [
            "pump", "p-101", "compressor", "c-202", "valve", "v-303", "heat", "exchanger", "e-104",
            "vessel", "v-401", "seal", "burgmann", "overhaul", "vibration", "bearing", "temperature",
            "oil", "copper", "ppm", "gas", "testing", "confined", "space", "permit", "saf-01", "oisd",
            "factories", "act", "attendant", "hydro", "hydrostatic", "stroke", "solenoid", "tube",
            "plugging", "eddy", "current", "pressure", "bar", "alignment", "skf", "impeller", "leak",
            "inspection", "maintenance", "log", "sop", "qms", "non-conformance"
        ]
        for text in input:
            text_lower = text.lower()
            vec = [float(text_lower.count(w)) for w in vocab]
            norm = sum(v*v for v in vec) ** 0.5
            if norm > 0:
                vec = [v/norm for v in vec]
            embeddings.append(vec)
        return embeddings

def get_chroma_collection():
    """Initialize or load persistent ChromaDB collection."""
    client = chromadb.PersistentClient(path=CHROMA_PATH)
    ef = SimpleTFIDFEmbeddingFunction()

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=ef
    )
    return collection

def build_vector_index() -> int:
    """
    Ingest all sample raw files (PDFs, CSV, PNG, TXT), parse, chunk, and index into Chroma.
    """
    from src.parsers import parse_document
    from src.chunker import chunk_document

    collection = get_chroma_collection()
    
    # Check raw data directory
    raw_files = glob.glob("data/raw/*") + glob.glob("data/regulations/*")
    all_chunks = []

    for file_path in raw_files:
        if file_path.endswith(".txt") and os.path.exists(file_path.replace(".txt", ".pdf")):
            # Skip txt if pdf exists to avoid duplication
            continue
            
        doc_info = parse_document(file_path)
        chunks = chunk_document(doc_info, chunk_size=500, chunk_overlap=50)
        all_chunks.extend(chunks)

    if not all_chunks:
        return 0

    ids = [c["id"] for c in all_chunks]
    texts = [c["text"] for c in all_chunks]
    metadatas = [c["metadata"] for c in all_chunks]

    # Upsert into ChromaDB
    collection.upsert(
        ids=ids,
        documents=texts,
        metadatas=metadatas
    )

    return len(all_chunks)

def query_vector_store(query_text: str, top_k: int = 4) -> List[Dict]:
    """
    Retrieve top-k relevant chunks from ChromaDB for a query.
    """
    collection = get_chroma_collection()
    
    results = collection.query(
        query_texts=[query_text],
        n_results=min(top_k, max(1, collection.count()))
    )

    retrieved = []
    if results and "documents" in results and results["documents"]:
        docs = results["documents"][0]
        metas = results["metadatas"][0] if "metadatas" in results else [{}]*len(docs)
        distances = results["distances"][0] if "distances" in results and results["distances"] else [0.0]*len(docs)

        for doc, meta, dist in zip(docs, metas, distances):
            retrieved.append({
                "text": doc,
                "metadata": meta,
                "score": float(dist)
            })

    return retrieved
