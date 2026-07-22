"""
Synthetic Data Generator for ET Hackathon PS8
Generates realistic industrial documents (PDFs, CSV, OCR PNG image, Mock QMS JSON, Regulatory Text)
with cross-linked equipment tags and operational scenarios.
"""
import os
import json
import pandas as pd
from PIL import Image, ImageDraw

def ensure_dirs():
    os.makedirs("data/raw", exist_ok=True)
    os.makedirs("data/qms", exist_ok=True)
    os.makedirs("data/regulations", exist_ok=True)

def generate_pdf_text_files():
    """Generate text and PDF format industrial documents."""
    docs = {
        "SOP_CONFINED_SPACE_ENTRY.pdf": """STANDARD OPERATING PROCEDURE: CONFINED SPACE ENTRY
Doc Ref: SOP-SAF-042 | Revision: 4.1 | Date: 10-Jan-2026
Applies to: Vessel V-401, Storage Tanks, Pump P-101 Sump, Heat Exchanger E-104 Shells

1. PURPOSE & SCOPE
This procedure specifies safety controls for personnel entering confined spaces across plant facilities. High risk equipment includes Vessel V-401 and Heat Exchanger E-104 shell interiors.

2. MANDATORY CONTROLS & PERMITS
2.1 Confined Space Entry Permit (Form SAF-01) must be authorized by Safety Lead Rajesh Kumar prior to entry. Maximum permit duration is 8 hours.
2.2 Atmospheric Gas Testing: Must test Oxygen levels (19.5% to 23.5%), Flammable Vapors (< 5% LEL), and H2S (< 10 ppm). Testing must be conducted before entry and repeated every 2 hours.
2.3 Isolation & LOTO: Positive physical isolation via blind flange installation is required for all inlet lines connected to Pump P-101 and Compressor C-202.

3. STANDBY DUTIES & EMERGENCY
3.1 A dedicated Standby Attendant (e.g., Tech Suresh Verma) must remain outside the access manhole continuously.
3.2 Continuous forced air mechanical ventilation (minimum 20 air changes/hr) must be active during human occupancy.

Approved by: Safety Manager Rajesh Kumar
Equipment References: Vessel V-401, Pump P-101, Compressor C-202, Heat Exchanger E-104""",

        "MAINTENANCE_LOG_P101.pdf": """EQUIPMENT MAINTENANCE OVERHAUL REPORT
Doc Ref: LOG-MAINT-2026-089 | Plant Section: Utilities & Transfer
Equipment Tag: Pump P-101 (Centrifugal Water Transfer Pump)
Date of Maintenance: 12-Jan-2026 | Lead Engineer: Priya Sharma

EXECUTIVE SUMMARY:
Major 4-year scheduled overhaul completed for Centrifugal Pump P-101. Unit shut down following observed vibration spike (4.8 mm/s RMS).

WORK PERFORMED:
1. Mechanical Seal Replacement: Removed worn cartridge seal and installed new Burgmann M7N mechanical seal.
2. Impeller Inspection: Dynamic balancing performed on stainless steel impeller. Minor cavitation pitting dressed.
3. Bearing Assembly: Replaced drive-end and non-drive-end SKF 6314 deep groove ball bearings. Lubricated with Mobilith SHC 220 grease.
4. Alignment & Coupling: Laser shaft alignment performed with driver motor. Angular misalignment corrected to 0.03 mm.
5. Post-Maintenance Run Test: Vibration levels measured at 1.2 mm/s RMS (compliant with ISO 10816 Class II limits). Discharge pressure stable at 14.5 bar.

Technicians: Amit Patel, Suresh Verma
Sign-off: Lead Engineer Priya Sharma
Associated Equipment: Pump P-101, Valve V-303""",

        "INSPECTION_REPORT_C202.pdf": """QUARTERLY VIBRATION & NDT HEALTH REPORT
Doc Ref: NDT-REP-2026-114 | Section: Gas Compression Unit
Equipment Tag: Compressor C-202 (Reciprocating Process Gas Compressor)
Inspection Date: 22-Jan-2026 | Inspector: NDT Lead Suresh Verma

OBSERVATIONS & DIAGNOSTICS:
1. Vibration Analysis: FFT Spectrum analysis shows 2X RPM harmonic peak on Cylinder 2. Indicates potential piston rod alignment drift or crosshead clearance wear.
2. Lube Oil Analysis: Oil sample taken from crankcase sump. Lab spectrographic analysis reveals Copper concentration at 42 ppm (Threshold: 30 ppm), indicating wear on wrist pin bushings.
3. Intercooler Differential Pressure: Measured at 0.85 bar (Design limit: 0.6 bar), indicating fouling on gas-side tubes connected to Heat Exchanger E-104.

RECOMMENDATIONS & CORRECTIVE ACTIONS:
- Schedule emergency lube oil drain, flush, and filter replacement within 14 days.
- Inspect wrist pin bushings during upcoming shutdown.
- Cross-reference with maintenance log of Valve V-303 and Heat Exchanger E-104 intercooler bypass.

Inspector: Suresh Verma
Approved by: Plant Asset Manager Rajesh Kumar""",

        "VALVE_V303_MAINTENANCE_CHECKLIST.pdf": """EMERGENCY SHUTDOWN VALVE (ESD) TEST REPORT
Doc Ref: ESD-TEST-2026-04 | Unit: Feed Gas Line
Equipment Tag: Valve V-303 (12-inch Ball ESD Valve)
Test Date: 05-Feb-2026 | Control Systems Engineer: Ananya Das

TEST METHODOLOGY & RESULTS:
1. Full-Stroke Closure Time Test: Initiated ESD signal from DCS console. Valve V-303 closed from 100% open to 0% in 2.1 seconds (Acceptance Criteria: < 3.0 seconds).
2. Seat Leakage Hydrostatic Test: Pressurized upstream line to 40 bar with Nitrogen. Zero bubble leakage recorded over 15-minute hold period (ANSI Class VI compliant).
3. Solenoid Actuator SOV-303: Coil resistance verified at 145 Ohms. Quick exhaust valve function verified normal.
4. Limit Switch Calibration: Position feedback Open/Closed signals validated at DCS graphics screen.

Interlocks Tested: Solenoid trip interlocked with High-High Pressure Switch on Compressor C-202 and Pump P-101 emergency shutdown loop.

Tested by: Ananya Das
Equipment References: Valve V-303, Compressor C-202, Pump P-101""",

        "HEAT_EXCHANGER_E104_LOG.pdf": """SHELL & TUBE HEAT EXCHANGER OVERHAUL & TUBE PLUGGING REPORT
Doc Ref: HEX-LOG-2026-302 | Plant Section: Pre-Heater Train
Equipment Tag: Heat Exchanger E-104
Service: Crude Pre-heater / Process Condensate
Date: 10-Feb-2026 | Turnaround Supervisor: Vikram Singh

SCOPE OF WORK:
1. Bundle Extraction & High-Pressure Jetting: Shell cover removed. Tube bundle extracted and cleaned using 1000 bar hydro-jetting. Heavy hydrocarbon scaling removed.
2. Eddy Current Testing (ECT): NDT inspection performed on 450 titanium tubes. Identified 12 tubes with localized wall thinning exceeding 45% nominal thickness.
3. Tube Plugging: 12 compromised tubes plugged using brass tapered plugs according to ASME Sec VIII Div 1 standards. Total plugged tubes now stand at 3.2% (Allowable limit: 10%).
4. Shell & Tube Side Hydro-Test: Shell side hydro-tested at 18 bar, tube side at 25 bar for 4 hours. No pressure drop recorded.

Connected Lines: Inflow line from Pump P-101, vent bypass through Valve V-303.
Supervisor: Vikram Singh
Sign-off: Lead Engineer Priya Sharma"""
    }

    try:
        from fpdf import FPDF
        class PDF(FPDF):
            def header(self):
                self.set_font('Helvetica', 'B', 10)
                self.cell(0, 5, 'INDUSTRIAL KNOWLEDGE INTELLIGENCE - ASSET DOCUMENT', align='C')
                self.ln(5)

        for fname, text in docs.items():
            txt_fname = fname.replace(".pdf", ".txt")
            with open(os.path.join("data/raw", txt_fname), "w", encoding="utf-8") as f:
                f.write(text)
            
            pdf = PDF()
            pdf.add_page()
            pdf.set_font("Helvetica", size=9)
            epw = pdf.epw
            for line in text.split("\n"):
                if line.strip():
                    pdf.multi_cell(epw, 5, line.encode('latin-1', 'replace').decode('latin-1'))
                else:
                    pdf.ln(3)
            pdf.output(os.path.join("data/raw", fname))
        print("PDF files generated cleanly!")
    except Exception as e:
        print(f"PDF generation fallback to text: {e}")
        for fname, text in docs.items():
            txt_fname = fname.replace(".pdf", ".txt")
            with open(os.path.join("data/raw", txt_fname), "w", encoding="utf-8") as f:
                f.write(text)

def generate_csv_maintenance_log():
    """Generate daily plant maintenance log spreadsheet (.csv)."""
    data = [
        {"Log_ID": "LOG-1001", "Date": "2026-01-02", "Equipment_Tag": "Pump P-101", "Category": "Routine", "Description": "Lube oil top-up and gland packing inspection. Temperature normal.", "Technician": "Amit Patel", "Status": "Completed"},
        {"Log_ID": "LOG-1002", "Date": "2026-01-05", "Equipment_Tag": "Compressor C-202", "Category": "Inspection", "Description": "Suction filter differential pressure check. Cleaned filter element.", "Technician": "Suresh Verma", "Status": "Completed"},
        {"Log_ID": "LOG-1003", "Date": "2026-01-10", "Equipment_Tag": "Vessel V-401", "Category": "Safety Permit", "Description": "Confined space entry permit Form SAF-01 issued for vessel cleaning.", "Technician": "Rajesh Kumar", "Status": "Closed"},
        {"Log_ID": "LOG-1004", "Date": "2026-01-12", "Equipment_Tag": "Pump P-101", "Category": "Overhaul", "Description": "Replaced mechanical seal Burgmann M7N and SKF bearings.", "Technician": "Amit Patel", "Status": "Completed"},
        {"Log_ID": "LOG-1005", "Date": "2026-01-15", "Equipment_Tag": "Valve V-303", "Category": "Calibration", "Description": "Limit switch position feedback check on DCS. Stroke time verified.", "Technician": "Ananya Das", "Status": "Completed"},
        {"Log_ID": "LOG-1006", "Date": "2026-01-20", "Equipment_Tag": "Heat Exchanger E-104", "Category": "Inspection", "Description": "Shell side temperature differential recorded at 35C.", "Technician": "Vikram Singh", "Status": "Completed"},
        {"Log_ID": "LOG-1007", "Date": "2026-01-22", "Equipment_Tag": "Compressor C-202", "Category": "NDT Diagnostic", "Description": "Lube oil sample copper content elevated (42 ppm). Follow-up required.", "Technician": "Suresh Verma", "Status": "Action Required"},
        {"Log_ID": "LOG-1008", "Date": "2026-01-28", "Equipment_Tag": "Pump P-101", "Category": "Vibration", "Description": "Vibration check post-alignment: 1.2 mm/s RMS (Compliant).", "Technician": "Priya Sharma", "Status": "Completed"},
        {"Log_ID": "LOG-1009", "Date": "2026-02-02", "Equipment_Tag": "Vessel V-401", "Category": "Inspection", "Description": "Internal wall thickness ultrasonic inspection. No pitting detected.", "Technician": "Suresh Verma", "Status": "Completed"},
        {"Log_ID": "LOG-1010", "Date": "2026-02-05", "Equipment_Tag": "Valve V-303", "Category": "ESD Testing", "Description": "Full stroke testing. Solenoid SOV-303 coil resistance 145 Ohms.", "Technician": "Ananya Das", "Status": "Completed"},
        {"Log_ID": "LOG-1011", "Date": "2026-02-10", "Equipment_Tag": "Heat Exchanger E-104", "Category": "Turnaround", "Description": "12 tubes plugged following Eddy Current Testing. Hydro-test passed.", "Technician": "Vikram Singh", "Status": "Completed"},
        {"Log_ID": "LOG-1012", "Date": "2026-02-15", "Equipment_Tag": "Pump P-101", "Category": "Field Inspection", "Description": "Field notes: Slight oil weeping at drive end bearing. Refilled ISO VG 68 oil.", "Technician": "R. Sharma", "Status": "Monitored"}
    ]
    df = pd.DataFrame(data)
    df.to_csv("data/raw/DAILY_PLANT_MAINTENANCE.csv", index=False)

def generate_scanned_image_for_ocr():
    """Generate a realistic synthetic image containing field inspection text for OCR testing."""
    img = Image.new('RGB', (800, 500), color=(245, 245, 240))
    d = ImageDraw.Draw(img)
    
    lines = [
        "FIELD INSPECTION REPORT - EMERGENCY CHECKS",
        "===========================================",
        "Date: 15-Feb-2026  | Time: 14:30 HRS",
        "Plant Area: Hydrocarbon Transfer Station",
        "Equipment Tag: Pump P-101 (Water Transfer Pump)",
        "",
        "FIELD OBSERVATIONS:",
        "- Minor lube oil weeping observed at drive-end bearing housing.",
        "- Bearing housing surface temp recorded at 74 deg C (Max threshold 80C).",
        "- Suction pressure 3.2 bar, discharge pressure 14.2 bar.",
        "- No anomalous noise or high vibration detected.",
        "",
        "CORRECTIVE ACTION TAKEN:",
        "- Refilled 500ml ISO VG 68 synthetic lube oil.",
        "- Recommended gland packing tightening during next planned shutdown.",
        "",
        "Inspector Sign: Field Tech R. Sharma",
        "Verified by: Lead Eng. Priya Sharma"
    ]
    
    y = 30
    for line in lines:
        d.text((40, y), line, fill=(20, 25, 35))
        y += 22
        
    img.save("data/raw/SCANNED_FIELD_INSPECTION_P101.png")

def generate_regulatory_excerpts():
    """Generate regulatory standards excerpt text file."""
    content = """OISD STANDARD 105 & FACTORIES ACT SAFETY COMPLIANCE AUDIT PROVISIONS
Document ID: REG-OISD-105-2026 | Regulatory Source: Oil Industry Safety Directorate (India) & Factories Act 1948

SECTION 1: CONFINED SPACE & VESSEL ENTRY MANDATES
1.1 Permit Validity & Renewal: No worker shall enter any confined space (including Vessel V-401 or Heat Exchanger E-104 interior) without a valid Confined Space Entry Permit (Form SAF-01). Maximum permit duration shall not exceed 8 hours.
1.2 Mandatory Gas Testing Frequency: Gas testing for Oxygen (19.5% - 23.5%), Flammable Gas (< 5% LEL), and Toxic H2S (< 10 ppm) MUST be conducted immediately prior to entry and re-tested at intervals NOT EXCEEDING 2 HOURS. Failure to log gas tests every 2 hours constitutes a CRITICAL SAFETY NON-CONFORMANCE.
1.3 Standby Attendant Sign-Off: A dedicated trained standby attendant must be posted at the entrance continuously and log entry/exit timestamps for every person entering Vessel V-401.

SECTION 2: ROTATING EQUIPMENT & MECHANICAL SEAL INTEGRITY
2.1 Mechanical Seal Maintenance Logging: All hydrocarbon pumps (e.g. Pump P-101) operating above 10 bar design pressure must have complete overhaul logs archiving seal replacement details (e.g. Burgmann M7N), alignment readings, and gas testing isolation verification.
2.2 Oil Contamination Limits: Rotating gas compressors (e.g. Compressor C-202) must undergo quarterly oil spectrographic analysis. Copper particulate concentration exceeding 30 ppm requires immediate non-conformance logging (NC) and mandatory oil flush within 14 days.

SECTION 3: EMERGENCY SHUTDOWN VALVES (ESD)
3.1 ESD Stroke Testing: Emergency shutdown valves (e.g. Valve V-303) must be full-stroke tested quarterly. Response time exceeding 3.0 seconds requires immediate valve actuator refurbishment and re-testing within 48 hours."""

    with open("data/regulations/OISD_105_REGULATORY_EXCERPT.txt", "w", encoding="utf-8") as f:
        f.write(content)

def generate_mock_qms_json():
    """Generate ~10 mock QMS inspection and non-conformance records."""
    records = [
        {
            "record_id": "NC-2026-001",
            "date": "2026-01-11",
            "equipment_tag": "Vessel V-401",
            "category": "Confined Space Safety",
            "title": "Gas Testing Log Interval Exceeded During Vessel Cleaning",
            "description": "During cleaning inside Vessel V-401 on 10-Jan-2026 under SOP-SAF-042, gas testing interval between 2nd and 3rd test was 3.5 hours (Mandatory max interval: 2.0 hours).",
            "severity": "CRITICAL",
            "status": "OPEN",
            "audit_ref": "OISD-105 Sec 1.2",
            "assigned_to": "Rajesh Kumar",
            "simulated_tag": "SIMULATED DATA (SAP QM STAND-IN)"
        },
        {
            "record_id": "NC-2026-002",
            "date": "2026-01-13",
            "equipment_tag": "Pump P-101",
            "category": "Maintenance Documentation",
            "title": "Overhaul Log Missing Gas Testing Isolation Sign-Off",
            "description": "Major overhaul report LOG-MAINT-2026-089 for Pump P-101 archived without positive flange isolation sign-off sheet attached.",
            "severity": "MEDIUM",
            "status": "IN_REVIEW",
            "audit_ref": "OISD-105 Sec 2.1",
            "assigned_to": "Priya Sharma",
            "simulated_tag": "SIMULATED DATA (ETQ RELIABILITY STAND-IN)"
        },
        {
            "record_id": "NC-2026-003",
            "date": "2026-01-23",
            "equipment_tag": "Compressor C-202",
            "category": "Equipment Health",
            "title": "Crankcase Lube Oil Copper Particulate Exceeds Regulatory Threshold",
            "description": "Lab oil analysis NDT-REP-2026-114 recorded Copper concentration of 42 ppm against maximum permissible threshold of 30 ppm.",
            "severity": "HIGH",
            "status": "ACTION_REQUIRED",
            "audit_ref": "OISD-105 Sec 2.2",
            "assigned_to": "Suresh Verma",
            "simulated_tag": "SIMULATED DATA (QUALIO QMS STAND-IN)"
        },
        {
            "record_id": "NC-2026-004",
            "date": "2026-02-06",
            "equipment_tag": "Valve V-303",
            "category": "ESD Safety",
            "title": "ESD Stroke Test Fully Compliant",
            "description": "Full stroke testing response time 2.1s meets OISD limit (<3.0s). Zero hydrostatic leakage recorded.",
            "severity": "LOW",
            "status": "CLOSED",
            "audit_ref": "OISD-105 Sec 3.1",
            "assigned_to": "Ananya Das",
            "simulated_tag": "SIMULATED DATA (SAP QM STAND-IN)"
        },
        {
            "record_id": "NC-2026-005",
            "date": "2026-02-11",
            "equipment_tag": "Heat Exchanger E-104",
            "category": "Turnaround QA",
            "title": "Tube Plugging Report Missing Level 2 NDT Inspector Counter-Signature",
            "description": "Report HEX-LOG-2026-302 shows 12 tubes plugged post Eddy Current Test but lacks final NDT Level 2 supervisor counter-signature.",
            "severity": "MEDIUM",
            "status": "OPEN",
            "audit_ref": "Factories Act Sec 38",
            "assigned_to": "Vikram Singh",
            "simulated_tag": "SIMULATED DATA (SAP QM STAND-IN)"
        },
        {
            "record_id": "NC-2026-006",
            "date": "2026-02-12",
            "equipment_tag": "Vessel V-401",
            "category": "Safety Sign-Off",
            "title": "Standby Attendant Log Entry Sign-Off Omission",
            "description": "Attendant entry/exit log for vessel maintenance on 10-Feb-2026 missing safety lead exit timestamp validation.",
            "severity": "HIGH",
            "status": "OPEN",
            "audit_ref": "OISD-105 Sec 1.3",
            "assigned_to": "Rajesh Kumar",
            "simulated_tag": "SIMULATED DATA (ETQ STAND-IN)"
        },
        {
            "record_id": "NC-2026-007",
            "date": "2026-02-16",
            "equipment_tag": "Pump P-101",
            "category": "Field Inspection",
            "title": "Bearing Temperature Elevation Logged Without Secondary Vibration Check",
            "description": "Field report recorded bearing temp at 74C; recommended secondary vibration survey was delayed past 24-hour window.",
            "severity": "MEDIUM",
            "status": "IN_REVIEW",
            "audit_ref": "OISD-105 Sec 2.1",
            "assigned_to": "Priya Sharma",
            "simulated_tag": "SIMULATED DATA (QUALIO QMS STAND-IN)"
        },
        {
            "record_id": "NC-2026-008",
            "date": "2026-02-18",
            "equipment_tag": "Compressor C-202",
            "category": "Intercooler Operations",
            "title": "Intercooler Differential Pressure Exceeding Design Limit",
            "description": "Differential pressure across intercooler recorded at 0.85 bar vs design limit 0.6 bar. Cleaning job pending scheduling.",
            "severity": "HIGH",
            "status": "ACTION_REQUIRED",
            "audit_ref": "OISD-105 Sec 2.2",
            "assigned_to": "Suresh Verma",
            "simulated_tag": "SIMULATED DATA (SAP QM STAND-IN)"
        },
        {
            "record_id": "NC-2026-009",
            "date": "2026-02-19",
            "equipment_tag": "Valve V-303",
            "category": "Instrumentation QA",
            "title": "Solenoid SOV-303 Resistance Check Compliant",
            "description": "Coil resistance verified at 145 Ohms. All interlocks validated with DCS console.",
            "severity": "LOW",
            "status": "CLOSED",
            "audit_ref": "OISD-105 Sec 3.1",
            "assigned_to": "Ananya Das",
            "simulated_tag": "SIMULATED DATA (SAP QM STAND-IN)"
        },
        {
            "record_id": "NC-2026-010",
            "date": "2026-02-20",
            "equipment_tag": "Heat Exchanger E-104",
            "category": "Hydro-Test QA",
            "title": "Hydrostatic Test Chart Pressure Curve Compliant",
            "description": "4-hour hydro-test chart verified zero pressure drop across shell and tube sides.",
            "severity": "LOW",
            "status": "CLOSED",
            "audit_ref": "Factories Act Sec 38",
            "assigned_to": "Vikram Singh",
            "simulated_tag": "SIMULATED DATA (QUALIO QMS STAND-IN)"
        }
    ]

    with open("data/qms/mock_qms_records.json", "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2)

def main():
    print("Generating synthetic datasets for PS8...")
    ensure_dirs()
    generate_pdf_text_files()
    generate_csv_maintenance_log()
    generate_scanned_image_for_ocr()
    generate_regulatory_excerpts()
    generate_mock_qms_json()
    print("All synthetic sample data generated successfully in data/!")

if __name__ == "__main__":
    main()
