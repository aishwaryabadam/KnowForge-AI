# System Architecture: AI for Industrial Knowledge Intelligence (PS8)
## Unified Asset & Operations Brain

This document matches Section 3 of the **ET AI Hackathon 2026 Project Plan (PS8)**.

---

## 1. High-Level ASCII Architecture Diagram

```
┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                       DOCUMENT SOURCES                                           │
│  • PDF Technical SOPs & Overhaul Logs   • CSV Daily Plant Maintenance Logs                       │
│  • Scanned Field Reports (Image PNG)    • OISD & Factories Act Regulatory Standards              │
│  • P&ID Schematic Diagrams (.PNG)       • Simulated QMS Dataset (JSON / SQLite)                  │
└──────────────────┬─────────────────────────────────┬─────────────────────────────────────────────┘
                   │                                 │
                   ▼                                 ▼
┌───────────────────────────────────────┐  ┌───────────────────────────────────────────────────────┐
│           INGESTION LAYER             │  │                 SIMULATED QMS LAYER                   │
│  • pdfplumber / pypdf Parser          │  │  [Stand-in for Enterprise SAP QM / ETQ / Qualio]      │
│  • pandas CSV Log Converter           │  │  • 10 Simulated Inspection Records (NC-2026-001..010) │
│  • pytesseract / PIL OCR Reader       │  │  • Non-conformance Severities & Audit References      │
└──────────────────┬────────────────────┘  └─────────────────────────┬─────────────────────────────┘
                   │                                                 │
                   ▼                                                 │
┌───────────────────────────────────────┐                            │
│           PROCESSING LAYER            │                            │
│  • Recursive Text Chunker (~500 chars)│                            │
│  • Metadata & Equipment Tag Extractor │                            │
│  • LLM Structured Entity Extractor    │                            │
└──────────┬─────────────────┬──────────┘                            │
           │                 │                                       │
           ▼                 ▼                                       │
┌────────────────────┐ ┌────────────────────┐                        │
│    STORAGE LAYER   │ │   KNOWLEDGE GRAPH  │                        │
│  • ChromaDB Vector │ │  • NetworkX Node-  │                        │
│    Database        │ │    Link Graph      │                        │
│  • Embedded Chunks │ │  • Equipment Tags, │                        │
│    with Metadata   │ │    SOPs, Personnel │                        │
└──────────┬─────────┘ └─────────┬──────────┘                        │
           │                     │                                   │
           ▼                     ▼                                   ▼
┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                       INTELLIGENCE LAYER                                         │
│  (a) RAG Retrieval & Citation Synthesizer (Claude API / OpenAI API / Smart Fallback)             │
│  (b) NetworkX Graph Query & PyVis Interactive Topology Visualizer                                │
│  (c) Agentic Safety & Regulatory Compliance Auditor                                              │
│  (d) P&ID Symbol Localization & Computer Vision Bounding Box Engine                              │
└──────────────────────────────────────────────────┬───────────────────────────────────────────────┘
                                                   │
                                                   ▼
┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   INTERFACE LAYER (STREAMLIT UI)                                 │
│  • Chat Panel (Operational Q&A with Expandable Source Citations)                                  │
│  • Knowledge Graph Panel (Interactive Node Explorer & Asset Filter)                              │
│  • Compliance Gap Report Panel (Severity Matrix, Audit Findings & Corrective Actions)            │
│  • Ingested Assets & Multi-modal OCR / P&ID Viewer                                               │
└──────────────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Component Pipeline Details

1. **Document Ingestion Layer**:
   - Accepts multi-format inputs: PDF maintenance reports, CSV logs, photographed handwritten field inspection notes, and regulatory guidelines.
   - Converts unstructured pixel/binary data into clean UTF-8 text strings with format metadata.

2. **Chunking & Storage Layer**:
   - Text is split using recursive character chunking (~500 tokens, 50 token overlap).
   - Each chunk is tagged with its equipment reference (`Pump P-101`, `Compressor C-202`, `Valve V-303`, `Heat Exchanger E-104`, `Vessel V-401`).
   - Indexed into persistent ChromaDB vector store.

3. **Knowledge Graph Layer**:
   - Entities (Equipment, Personnel, Dates, Regulations, Sub-components) are extracted per document.
   - Built as a NetworkX graph structure connecting documents to assets, technicians, and regulatory clauses.

4. **Agentic Compliance Layer**:
   - Reads regulatory mandates (OISD-105 & Factories Act) alongside QMS inspection records.
   - Produces structured gap evaluations (Compliant, Non-Compliant, Partial Gap) with severity levels and corrective action plans.

5. **User Interface Layer**:
   - Built in Streamlit with modern industrial dark aesthetics.
   - Provides transparent source citations for all AI-generated operational answers.
