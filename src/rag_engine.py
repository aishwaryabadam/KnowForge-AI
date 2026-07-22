"""
RAG Q&A Engine with Strict Source Citation Enforcement
Retrieves vector contexts from ChromaDB and generates answers referencing source documents and snippets.
"""
from typing import Dict, List, Optional
from src.vector_store import query_vector_store
from src.llm_service import generate_llm_response

SYSTEM_PROMPT_RAG = """You are the AI Operational Brain for an industrial manufacturing plant.
Your job is to provide clear, technical, and precise answers to plant engineers and safety officers based ONLY on the provided context snippets.

CRITICAL INSTRUCTIONS:
1. Ground every claim directly in the provided context snippets.
2. At the end of key statements, cite the source document name (e.g., [Source: MAINTENANCE_LOG_P101.pdf]).
3. If the context does not contain sufficient detail, state clearly what is known and what requires further verification.
4. Keep the tone professional, concise, and safety-focused.
"""

def answer_industrial_query(query: str, api_key: Optional[str] = None, provider: str = "anthropic", top_k: int = 4) -> Dict:
    """
    End-to-end RAG pipeline: Query -> Retrieve Chunks -> Synthesize Answer + Citations.
    """
    # 1. Retrieve top relevant chunks from ChromaDB vector store
    retrieved_chunks = query_vector_store(query, top_k=top_k)

    if not retrieved_chunks:
        return {
            "query": query,
            "answer": "No relevant industrial documents or maintenance logs were found matching your query.",
            "citations": []
        }

    # 2. Format context for LLM prompt
    context_str = ""
    citations = []
    
    for idx, item in enumerate(retrieved_chunks):
        meta = item["metadata"]
        source = meta.get("source", "Unknown Document")
        doc_type = meta.get("doc_type", "Document")
        chunk_index = meta.get("chunk_index", 0)
        text_snippet = item["text"]
        score = item.get("score", 0.0)

        context_str += f"\n--- Source [{idx+1}]: {source} (Chunk #{chunk_index}, Format: {doc_type}) ---\n{text_snippet}\n"
        
        citations.append({
            "citation_id": idx + 1,
            "source": source,
            "doc_type": doc_type,
            "chunk_index": chunk_index,
            "snippet": text_snippet,
            "equipment_tags": meta.get("equipment_tags", "General"),
            "relevance_score": score
        })

    prompt = f"User Operational Query: {query}\n\nRetrieved Plant Contexts:\n{context_str}\n\nPlease synthesize a comprehensive answer with citations."

    # 3. Call LLM Service
    answer = generate_llm_response(prompt, system_prompt=SYSTEM_PROMPT_RAG, api_key=api_key, provider=provider)

    return {
        "query": query,
        "answer": answer,
        "citations": citations
    }
