# ET AI Hackathon 2026 — Problem Statement 8 (PS8)
# AI for Industrial Knowledge Intelligence: Unified Asset & Operations Brain

Working prototype for PS8 — an AI layer that ingests heterogeneous industrial documents (PDFs, CSV logs, scanned OCR notes), enables RAG Q&A with exact source citations, constructs an operational Knowledge Graph, and runs an Agentic Compliance Checker against simulated QMS records.

---

## 🚀 Quick Start Guide

### 1. Prerequisites
- Python 3.10+
- Dependencies installed via `requirements.txt`

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Generate Synthetic Data & Build Index (Optional - Done Automatically)
```bash
python src/sample_data_generator.py
```

### 4. Launch Streamlit Prototype UI
```bash
streamlit run app.py
```

---

## 📂 Project Structure

```
ET_Project/
├── app.py                           # Master Streamlit 4-Panel Web Application
├── requirements.txt                 # Project dependencies
├── README.md                        # Documentation
├── data/
│   ├── raw/                         # Synthetic PDFs, CSV, OCR PNG, P&ID Diagram
│   ├── qms/                         # Mock QMS Inspection Records (JSON)
│   ├── regulations/                 # OISD & Factories Act Excerpts
│   ├── knowledge_graph.png          # High-Res Static Knowledge Graph Image
│   ├── knowledge_graph.html         # Interactive PyVis HTML Graph Topology
│   └── pid_detection_result.png    # P&ID Symbol Bounding Box Detection
├── src/
│   ├── sample_data_generator.py     # Data Generator Script
│   ├── parsers.py                   # PDF, CSV, OCR, TXT Parsers
│   ├── chunker.py                   # Text Chunker with Equipment Tagging
│   ├── vector_store.py              # ChromaDB Persistent Vector Store Manager
│   ├── llm_service.py               # Claude / OpenAI / Offline Synthesis Engine
│   ├── rag_engine.py                # RAG Q&A Engine with Source Citations
│   ├── entity_extractor.py         # LLM & Heuristic Structured Entity Extractor
│   ├── knowledge_graph.py           # NetworkX Topology Builder & Visualizer
│   ├── compliance_agent.py          # Agentic Regulatory Audit Evaluator
│   └── pid_detector.py              # P&ID Computer Vision Symbol Detector Trial
└── deliverables/
    ├── architecture_diagram.md      # Section 3 Architecture & ASCII Flow
    ├── presentation_deck_outline.md # Pitch Deck Outline
    └── demo_script.md              # Live Demo Script & 4 Test Questions
```

---

## 🏆 Key Features Demonstrated

1. **Multi-Format RAG Q&A**: Ingests PDFs, CSV logs, scanned notes, and regulatory guidelines with strict source citations.
2. **Knowledge Graph Explorer**: NetworkX topology linking Equipment Tags (`Pump P-101`, `Compressor C-202`, etc.), Documents, Personnel, and Standards.
3. **Agentic Compliance Auditor**: Automated safety gap report comparing OISD regulations against simulated QMS records (clearly labelled as SAP QM / ETQ / Qualio stand-ins).
4. **Multi-Modal Vision & P&ID Trial**: OCR text extraction and P&ID schematic symbol bounding box detection.
