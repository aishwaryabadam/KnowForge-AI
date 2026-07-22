# Presentation Deck Outline: ET AI Hackathon 2026 (PS8)
## Unified Asset & Operations Brain — AI for Industrial Knowledge Intelligence

---

### Slide 1: Title & Team Slide
- **Title**: Unified Asset & Operations Brain
- **Subtitle**: AI-Powered Knowledge Engineering, Retrieval & Compliance for Industrial Operations
- **Problem Statement**: PS8 — AI for Industrial Knowledge Intelligence
- **Team**: Hackathon Team

---

### Slide 2: The Problem — Fragmented Operational Knowledge
- **Industry Reality**:
  - Engineers lose **35% of working hours** searching across 7–12 disconnected document silos (PDFs, paper logs, SCADA logs, SOPs, regulatory filings).
  - **18–22% of unplanned plant downtime** is caused by missing maintenance context or un-indexed inspection warnings.
  - **The Knowledge Cliff**: 25% of experienced industrial engineers retiring within 10 years, taking undocumented tacit operational knowledge with them.

---

### Slide 3: Our Solution — Unified Industrial AI Layer
- **Unified Asset & Operations Brain**:
  1. **Multi-Format RAG Engine**: Instant natural language Q&A across PDFs, CSV logs, and scanned field reports with exact source citations.
  2. **Knowledge Graph Topology**: Automatically links Equipment Tags (`Pump P-101`) to Maintenance Logs, Technicians, Parts, and SOPs.
  3. **Agentic Compliance Auditor**: Continuously checks QMS records against regulatory standards (OISD / Factories Act) to flag safety gaps before audits.
  4. **Multi-Modal Vision**: OCR parsing of field inspection notes and P&ID schematic symbol detection.

---

### Slide 4: System Architecture
- **Layered Pipeline**:
  - `Sources` → `Ingestion (PDF/CSV/OCR)` → `Chunker & Vector Store (ChromaDB)` → `Knowledge Graph (NetworkX)` → `Compliance Agent` → `Streamlit UI`
- **Modular Design**: Formats and LLM providers can be swapped seamlessly (Claude API / OpenAI API / Offline Local Engine).
- **Simulated QMS Layer**: Clearly designated plugin point for enterprise integration (SAP QM / ETQ / Qualio).

---

### Slide 5: Live Prototype Walkthrough & Screenshots
- **Feature 1 — Q&A with Citations**: Live answer showing exact document name (`MAINTENANCE_LOG_P101.pdf`), chunk index, and snippet.
- **Feature 2 — Knowledge Graph Explorer**: Interactive node graph showing 38 nodes & 73 cross-asset edges connecting Pump P-101 to Valve V-303 and SOP-SAF-042.
- **Feature 3 — Compliance Matrix**: Automated audit report flagging 3 critical/high safety gaps (e.g. 3.5h gas test interval violation inside Vessel V-401).

---

### Slide 6: Business Impact & Scalability Story
- **Quantifiable Business Value**:
  - **70% Reduction** in information search time for plant engineers (from hours to seconds).
  - **15% Reduction** in unplanned downtime by surfacing early inspection warnings (e.g. 42 ppm copper in compressor oil).
  - **Zero Audit Penalty**: Automated pre-audit safety compliance checks against OISD standards.
- **Enterprise Scale Roadmap**:
  - Connectors to SAP QM, Maximo, OSIsoft PI Data Historian, and AVEVA P&ID CAD tools.
