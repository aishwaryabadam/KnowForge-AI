"""
Text Chunker with Overlap and Equipment Tag Extraction
Splits large text into overlapping ~500 token/character segments for ChromaDB vector indexing.
"""
import re
from typing import List, Dict

KNOWN_EQUIPMENT_TAGS = ["Pump P-101", "Compressor C-202", "Valve V-303", "Heat Exchanger E-104", "Vessel V-401"]

def extract_equipment_tags(text: str) -> List[str]:
    """Find known equipment tags mentioned in the chunk text."""
    found = []
    for tag in KNOWN_EQUIPMENT_TAGS:
        if tag.lower() in text.lower():
            found.append(tag)
        else:
            # Check short tag like P-101, C-202
            short_tag = tag.split()[-1]
            if re.search(r'\b' + re.escape(short_tag) + r'\b', text, re.IGNORECASE):
                found.append(tag)
    return list(set(found))

def chunk_document(doc_info: dict, chunk_size: int = 500, chunk_overlap: int = 50) -> List[Dict]:
    """
    Split a parsed document into metadata-enriched text chunks.
    """
    content = doc_info["content"]
    file_name = doc_info["file_name"]
    doc_type = doc_info["doc_type"]
    
    if not content.strip():
        return []

    # If it's a CSV with log records, split by log record line
    if file_name.endswith(".csv"):
        lines = [line.strip() for line in content.split("\n") if line.strip()]
        chunks = []
        for idx, line in enumerate(lines):
            tags = extract_equipment_tags(line)
            chunks.append({
                "id": f"{file_name}_chunk_{idx}",
                "text": line,
                "metadata": {
                    "source": file_name,
                    "doc_type": doc_type,
                    "chunk_index": idx,
                    "equipment_tags": ", ".join(tags) if tags else "General"
                }
            })
        return chunks

    # Recursive character chunking for prose documents
    paragraphs = content.split("\n\n")
    chunks = []
    current_chunk = ""
    chunk_idx = 0

    for para in paragraphs:
        para = para.strip()
        if not para:
            continue

        if len(current_chunk) + len(para) <= chunk_size:
            current_chunk += para + "\n\n"
        else:
            if current_chunk.strip():
                tags = extract_equipment_tags(current_chunk)
                chunks.append({
                    "id": f"{file_name}_chunk_{chunk_idx}",
                    "text": current_chunk.strip(),
                    "metadata": {
                        "source": file_name,
                        "doc_type": doc_type,
                        "chunk_index": chunk_idx,
                        "equipment_tags": ", ".join(tags) if tags else "General"
                    }
                })
                chunk_idx += 1
                # Overlap: keep tail end of previous chunk
                overlap_text = current_chunk[-chunk_overlap:] if len(current_chunk) > chunk_overlap else ""
                current_chunk = overlap_text + para + "\n\n"
            else:
                current_chunk = para + "\n\n"

    if current_chunk.strip():
        tags = extract_equipment_tags(current_chunk)
        chunks.append({
            "id": f"{file_name}_chunk_{chunk_idx}",
            "text": current_chunk.strip(),
            "metadata": {
                "source": file_name,
                "doc_type": doc_type,
                "chunk_index": chunk_idx,
                "equipment_tags": ", ".join(tags) if tags else "General"
            }
        })

    return chunks
