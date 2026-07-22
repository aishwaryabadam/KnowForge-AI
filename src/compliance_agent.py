"""
Agentic Compliance Checker
Compares regulatory standard excerpts and SOPs against mock QMS quality records to produce a structured gap report.
"""
import json
import os
from typing import Dict, List, Optional
from src.llm_service import generate_llm_response

COMPLIANCE_AGENT_SYSTEM_PROMPT = """You are an Agentic Safety & Operational Compliance Auditor for an industrial plant.
Your objective is to compare plant Quality Management System (QMS) records against regulatory standards (OISD-105 & Factories Act).

For each QMS record, evaluate:
1. Status: COMPLIANT, NON_COMPLIANT, or PARTIAL_GAP
2. Severity: CRITICAL, HIGH, MEDIUM, or LOW
3. Specific findings detailing the exact clause violation or compliance proof
4. Concrete corrective action recommendation

Return a valid JSON array of objects with keys:
"record_id", "equipment_tag", "regulation", "status", "severity", "findings", "corrective_action"
"""

def run_compliance_audit(api_key: Optional[str] = None, provider: str = "anthropic") -> List[Dict]:
    """
    Run Agentic Compliance Audit comparing OISD regulations against QMS records.
    """
    reg_path = "data/regulations/OISD_105_REGULATORY_EXCERPT.txt"
    qms_path = "data/qms/mock_qms_records.json"

    reg_text = ""
    if os.path.exists(reg_path):
        with open(reg_path, "r", encoding="utf-8") as f:
            reg_text = f.read()

    qms_records = []
    if os.path.exists(qms_path):
        with open(qms_path, "r", encoding="utf-8") as f:
            qms_records = json.load(f)

    if api_key or os.getenv("ANTHROPIC_API_KEY") or os.getenv("OPENAI_API_KEY"):
        prompt = f"Regulatory Standards Text:\n{reg_text}\n\nQMS Inspection Records:\n{json.dumps(qms_records, indent=2)}\n\nPlease generate the compliance gap report array."
        raw_response = generate_llm_response(prompt, system_prompt=COMPLIANCE_AGENT_SYSTEM_PROMPT, api_key=api_key, provider=provider)
        try:
            cleaned = raw_response.strip()
            if "```json" in cleaned:
                cleaned = cleaned.split("```json")[1].split("```")[0].strip()
            elif "```" in cleaned:
                cleaned = cleaned.split("```")[1].split("```")[0].strip()
            res = json.loads(cleaned)
            for r in res:
                r["simulated_tag"] = "SIMULATED DATA — designed to integrate with SAP QM / ETQ / Qualio in production"
            return res
        except Exception as e:
            print(f"Compliance LLM response parsing error: {e}. Using rule fallback.")

    # High-precision rule-based fallback
    return _rule_based_compliance_eval(qms_records)

def _rule_based_compliance_eval(qms_records: List[Dict]) -> List[Dict]:
    """Fallback compliance gap evaluator."""
    gap_report = []
    for rec in qms_records:
        rec_id = rec.get("record_id", "NC-UNKNOWN")
        eq = rec.get("equipment_tag", "General Asset")
        title = rec.get("title", "")
        desc = rec.get("description", "")
        sev = rec.get("severity", "MEDIUM")
        status = rec.get("status", "OPEN")
        audit_ref = rec.get("audit_ref", "OISD-105")

        if "Exceeded" in title or "Exceeds" in title or "Interval" in title:
            comp_status = "NON_COMPLIANT"
            corr = "Issue safety stand-down, mandate automated timer alert for safety attendant Suresh Verma."
        elif "Missing" in title or "Omission" in title:
            comp_status = "PARTIAL_GAP"
            corr = "Attach signed LOTO flange isolation certificate and Level 2 NDT sign-off to SAP QM portal."
        elif "Compliant" in title or "CLOSED" in status:
            comp_status = "COMPLIANT"
            corr = "Routine inspection schedule maintained."
        else:
            comp_status = "NON_COMPLIANT" if sev in ["HIGH", "CRITICAL"] else "PARTIAL_GAP"
            corr = "Schedule emergency maintenance & lube oil flush within 14 days."

        gap_report.append({
            "record_id": rec_id,
            "equipment_tag": eq,
            "regulation": f"Audit Ref: {audit_ref} | {title}",
            "status": comp_status,
            "severity": sev,
            "findings": desc,
            "corrective_action": corr,
            "simulated_tag": "SIMULATED DATA — designed to integrate with SAP QM / ETQ / Qualio in production"
        })
    return gap_report
