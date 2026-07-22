# Live Demo Script & Test Questions: ET AI Hackathon 2026 (PS8)
## Unified Asset & Operations Brain

Use this script during live judge evaluation of the Streamlit application.

---

## 1. Live Test Questions & Expected Answers

### Question 1 (Technical Maintenance History):
> **Prompt**: *"What mechanical seal was installed on Pump P-101 and what was the post-overhaul vibration reading?"*
- **What to Show**:
  - Click ask in the chat panel.
  - Highlight the expandable **Source Citations** accordion.
  - Show Citation #1 pointing to `MAINTENANCE_LOG_P101.pdf` (Chunk #0).
  - Point out specific values: **Burgmann M7N mechanical seal** and **1.2 mm/s RMS vibration level** (compliant with ISO 10816).

---

### Question 2 (Safety & Confined Space SOP):
> **Prompt**: *"What are the mandatory gas testing frequency rules for confined space entry in Vessel V-401?"*
- **What to Show**:
  - Show Citation referencing `SOP_CONFINED_SPACE_ENTRY.pdf` and `OISD_105_REGULATORY_EXCERPT.txt`.
  - Highlight rule: Mandatory gas testing for O2 (19.5% - 23.5%), Flammable gas (<5% LEL), and H2S (<10 ppm) **prior to entry and repeated every 2 hours**.
  - Highlight requirement for Standby Attendant Suresh Verma.

---

### Question 3 (Equipment Diagnostic Warning):
> **Prompt**: *"What is the lube oil copper contamination level on Compressor C-202 and what action is required?"*
- **What to Show**:
  - Show Citation from `INSPECTION_REPORT_C202.pdf` (Chunk #0).
  - Point out finding: **Copper concentration at 42 ppm** (exceeding 30 ppm limit).
  - Recommended Action: **Schedule emergency lube oil drain, flush, and filter replacement within 14 days**.

---

### Question 4 (Multi-Modal OCR Ingestion):
> **Prompt**: *"What was observed during the field inspection of Pump P-101 on 15-Feb-2026?"*
- **What to Show**:
  - Show Citation referencing `SCANNED_FIELD_INSPECTION_P101.png` (Scanned Image OCR).
  - Point out finding: **Minor lube oil weeping at drive-end bearing, temp elevated at 74°C**.
  - Switch to **Tab 4 (Ingested Assets & Multi-modal OCR)** to show the actual scanned image side-by-side with extracted OCR text!

---

## 2. What to Highlight on the Knowledge Graph Panel (Tab 2)

1. **Node Topology**:
   - Point to **38 Nodes** and **73 Edges** connecting equipment to documents and personnel.
2. **Cross-Asset Connections**:
   - Select **Pump P-101** or **Compressor C-202** in the focus asset dropdown.
   - Show how `Pump P-101` links to technician `Amit Patel`, engineer `Priya Sharma`, overhaul log `LOG-MAINT-2026-089`, and `Valve V-303`.
3. **Interactive PyVis Visual**:
   - Toggle to **Interactive PyVis Graph** view to drag nodes and explore relationships live!

---

## 3. What to Highlight on the Compliance Panel (Tab 3)

1. **Simulated QMS Notice Banner**:
   - Emphasize to judges that the QMS dataset (~10 records) is simulated as a stand-in designed to plug directly into enterprise platforms like **SAP QM**, **ETQ Reliance**, or **Qualio** in production.
2. **Audit Severity Matrix**:
   - Filter by **Severity: CRITICAL**.
   - Show record **NC-2026-001** (Vessel V-401): Gas testing interval reached 3.5 hours (violating mandatory 2-hour OISD rule).
   - Point out specific **Findings** and automated **Corrective Action** recommendations!
