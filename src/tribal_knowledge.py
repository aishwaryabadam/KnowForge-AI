"""
Tribal Knowledge Capture Engine (Knowledge Cliff Solution)
Captures unwritten expert tips, extracts entities, and auto-indexes into Chroma DB & Knowledge Graph.
"""
import os
import json
import datetime
from typing import Dict, List
from src.chunker import extract_equipment_tags
from src.vector_store import get_chroma_collection
from src.entity_extractor import extract_entities_from_text

TRIBAL_KNOWLEDGE_FILE = "data/raw/TRIBAL_KNOWLEDGE_CAPTURE.json"

def get_all_tribal_records() -> List[Dict]:
    """Retrieve all stored tribal knowledge records."""
    if os.path.exists(TRIBAL_KNOWLEDGE_FILE):
        try:
            with open(TRIBAL_KNOWLEDGE_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []
    return _get_default_tribal_records()

def _get_default_tribal_records() -> List[Dict]:
    """Default seed tribal knowledge records from senior engineers."""
    return [
        {
            "id": "TK-2026-001",
            "date": "2026-02-18",
            "expert_name": "Chief Eng. R. K. Sharma (Retiring 35 yrs service)",
            "equipment_tag": "Pump P-101",
            "category": "Unwritten SOP Trick",
            "insight": "During high-humidity monsoon season, drive-end bearing temp on Pump P-101 spikes to 74C due to atmospheric moisture in oil sump. Do NOT tighten gland packing immediately—first drain 200ml oil from bottom valve to clear condensate before adding fresh ISO VG 68 lubricant.",
            "extracted_entities": ["Pump P-101", "SKF Bearings", "ISO VG 68 Oil", "Eng. R. K. Sharma"],
            "indexed_chunks": 1
        },
        {
            "id": "TK-2026-002",
            "date": "2026-02-19",
            "expert_name": "Senior NDT Specialist Suresh Verma",
            "equipment_tag": "Compressor C-202",
            "category": "Diagnostic Heuristic",
            "insight": "When Compressor C-202 shows 2X RPM harmonic vibration, check intercooler differential pressure first. High DP (>0.8 bar) causes back-pressure oscillation that mimics wrist pin bushing wear. Cleaning Heat Exchanger E-104 intercooler tubes clears 80% of vibration false alarms.",
            "extracted_entities": ["Compressor C-202", "Heat Exchanger E-104", "Suresh Verma"],
            "indexed_chunks": 1
        }
    ]

def submit_tribal_knowledge(expert_name: str, equipment_tag: str, category: str, insight_text: str) -> Dict:
    """
    Submit new tacit knowledge entry, auto-extract entities, update Chroma DB vector index,
    and persist record.
    """
    records = get_all_tribal_records()
    new_id = f"TK-2026-{len(records)+1:03d}"
    today_str = datetime.date.today().strftime("%Y-%m-%d")

    # Extract entities & tags
    tags = extract_equipment_tags(insight_text)
    if equipment_tag not in tags:
        tags.append(equipment_tag)

    extracted = extract_entities_from_text(insight_text, doc_name=f"Tribal Note {new_id}")
    entities_list = extracted.get("equipment_tags", []) + extracted.get("personnel", []) + extracted.get("sub_components", [])

    new_record = {
        "id": new_id,
        "date": today_str,
        "expert_name": expert_name,
        "equipment_tag": equipment_tag,
        "category": category,
        "insight": insight_text,
        "extracted_entities": list(set(entities_list)),
        "indexed_chunks": 1
    }

    records.insert(0, new_record)

    os.makedirs(os.path.dirname(TRIBAL_KNOWLEDGE_FILE), exist_ok=True)
    with open(TRIBAL_KNOWLEDGE_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2)

    # Auto-index into ChromaDB Vector Store
    try:
        collection = get_chroma_collection()
        chunk_text = f"TRIBAL KNOWLEDGE INSIGHT [{new_id}] from {expert_name} ({category}):\nAsset Tag: {equipment_tag}\nInsight: {insight_text}"
        
        collection.upsert(
            ids=[f"tribal_chunk_{new_id}"],
            documents=[chunk_text],
            metadatas=[{
                "source": f"TRIBAL_KNOWLEDGE_{new_id}.txt",
                "doc_type": "Tribal Knowledge Note",
                "chunk_index": 0,
                "equipment_tags": ", ".join(tags)
            }]
        )
    except Exception as e:
        print(f"Chroma DB indexing error for tribal note: {e}")

    return new_record
