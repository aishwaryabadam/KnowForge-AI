"""
Predictive Maintenance & Root Cause Analysis (RCA) Engine
Provides RUL (Remaining Useful Life) estimates, sensor telemetry curves, and Fishbone cause-effect diagrams.
"""
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from typing import Dict, List

def get_asset_apm_metrics(asset_tag: str = "Pump P-101") -> Dict:
    """
    Get APM Predictive Health metrics for a specified equipment tag.
    """
    data = {
        "Pump P-101": {
            "health_score": 92.4,
            "rul_days": 184,
            "failure_prob": 7.6,
            "status": "HEALTHY / MONITORED",
            "primary_indicator": "SKF Bearing Temp: 74°C (Limit 80°C)",
            "last_maintenance": "12-Jan-2026 (Burgmann M7N Seal Replacement)",
            "vibration_rms": 1.2,
            "vibration_limit": 4.5
        },
        "Compressor C-202": {
            "health_score": 68.1,
            "rul_days": 14,
            "failure_prob": 31.9,
            "status": "ACTION REQUIRED",
            "primary_indicator": "Lube Oil Copper: 42 ppm (Limit 30 ppm)",
            "last_maintenance": "22-Jan-2026 (NDT Inspection)",
            "vibration_rms": 3.8,
            "vibration_limit": 4.5
        },
        "Valve V-303": {
            "health_score": 98.0,
            "rul_days": 320,
            "failure_prob": 2.0,
            "status": "OPTIMAL / COMPLIANT",
            "primary_indicator": "ESD Stroke Time: 2.1s (Limit <3.0s)",
            "last_maintenance": "05-Feb-2026 (Hydro-test & Stroke Calibration)",
            "vibration_rms": 0.4,
            "vibration_limit": 3.0
        },
        "Heat Exchanger E-104": {
            "health_score": 85.5,
            "rul_days": 120,
            "failure_prob": 14.5,
            "status": "STABLE",
            "primary_indicator": "Tube Plugging: 3.2% (Limit 10%)",
            "last_maintenance": "10-Feb-2026 (12 Tubes Plugged Post ECT)",
            "vibration_rms": 0.9,
            "vibration_limit": 4.0
        },
        "Vessel V-401": {
            "health_score": 94.0,
            "rul_days": 240,
            "failure_prob": 6.0,
            "status": "SAFETY MONITORED",
            "primary_indicator": "Shell Wall Thinning: 0% (Ultrasonic OK)",
            "last_maintenance": "10-Jan-2026 (Internal Cleaning under SOP-SAF-042)",
            "vibration_rms": 0.1,
            "vibration_limit": 1.0
        }
    }
    return data.get(asset_tag, data["Pump P-101"])

def generate_telemetry_chart(asset_tag: str = "Pump P-101"):
    """
    Generate Plotly dark-themed sensor telemetry trend chart.
    """
    days = pd.date_range(end=pd.Timestamp.now(), periods=30, freq='D')
    
    if asset_tag == "Compressor C-202":
        # Copper particulate rise
        val1 = np.linspace(18, 42, 30) + np.random.normal(0, 1.2, 30)
        threshold = 30.0
        unit = "ppm (Copper)"
        title = "Compressor C-202: Crankcase Lube Oil Copper Particulate Trend"
    elif asset_tag == "Pump P-101":
        # Vibration drop post overhaul
        val1 = np.concatenate([np.linspace(4.2, 4.8, 12), np.linspace(1.2, 1.3, 18)]) + np.random.normal(0, 0.1, 30)
        threshold = 4.5
        unit = "mm/s RMS (Vibration)"
        title = "Pump P-101: Post-Overhaul Vibration Level Stability"
    elif asset_tag == "Heat Exchanger E-104":
        val1 = np.linspace(0.4, 0.85, 30) + np.random.normal(0, 0.02, 30)
        threshold = 0.6
        unit = "bar (Diff. Pressure)"
        title = "Heat Exchanger E-104: Intercooler Differential Pressure Foul Curve"
    else:
        val1 = np.random.normal(2.1, 0.1, 30)
        threshold = 3.0
        unit = "seconds (Closure Time)"
        title = f"{asset_tag}: Operational Performance Index"

    df = pd.DataFrame({"Date": days, "Value": val1, "Threshold": threshold})

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df["Date"], y=df["Value"], mode='lines+markers', name='Telemetry Value', line=dict(color='#38BDF8', width=3)))
    fig.add_trace(go.Scatter(x=df["Date"], y=df["Threshold"], mode='lines', name='Regulatory Limit', line=dict(color='#EF4444', width=2, dash='dash')))

    fig.update_layout(
        title=dict(text=title, font=dict(color="#F8FAFC", size=14, family="Inter")),
        paper_bgcolor="#0F172A",
        plot_bgcolor="#0F172A",
        xaxis=dict(gridcolor="#1E293B", tickfont=dict(color="#94A3B8")),
        yaxis=dict(gridcolor="#1E293B", tickfont=dict(color="#94A3B8"), title=unit),
        legend=dict(font=dict(color="#F8FAFC")),
        margin=dict(l=40, r=40, t=50, b=40),
        height=320
    )
    return fig

def generate_fishbone_diagram(asset_tag: str = "Compressor C-202"):
    """
    Generate Fishbone / Root Cause Analysis diagram using Plotly.
    """
    if asset_tag == "Compressor C-202":
        effect = "Elevated Copper in Lube Oil (42 ppm)"
        causes = {
            "Mechanical Wear": ["Wrist Pin Bushing Degradation", "Crosshead Clearance Drift"],
            "Operational Stress": ["Intercooler DP High (0.85 bar)", "Continuous High Load"],
            "Maintenance Gap": ["Oil Flush Delayed Past 14 Days", "Filter Bypass Minor Leak"],
            "Environment": ["High Ambient Temperature (41°C)", "Process Gas Condensate Carryover"]
        }
    else:
        effect = f"Vibration Spike Spike on {asset_tag}"
        causes = {
            "Mechanical Wear": ["SKF Bearing Cavitation Pitting", "Mechanical Seal Face Friction"],
            "Alignment": ["Driver Motor Angular Misalignment", "Coupling Wear"],
            "Operational Stress": ["Suction Cavitation at Sump", "Throttled Discharge Valve"],
            "Procedure": ["Flange Isolation Sheet Omission", "Gas Test Interval Slip"]
        }

    fig = go.Figure()

    # Spine line
    fig.add_trace(go.Scatter(x=[0, 10], y=[0, 0], mode='lines', line=dict(color='#38BDF8', width=4), showlegend=False))

    # Effect Box
    fig.add_trace(go.Scatter(
        x=[10], y=[0], mode='markers+text',
        marker=dict(size=40, color='#EF4444', symbol='square'),
        text=[effect], textposition="middle right",
        textfont=dict(color='#FFFFFF', size=12, family="Inter"),
        showlegend=False
    ))

    # Add Category Ribs
    rib_positions = [(2, 2), (2, -2), (6, 2), (6, -2)]
    for (cat_name, sub_causes), (rx, ry) in zip(causes.items(), rib_positions):
        # Rib line
        fig.add_trace(go.Scatter(x=[rx, rx+1.5], y=[0, ry], mode='lines+text', line=dict(color='#818CF8', width=2), showlegend=False))
        # Category label
        fig.add_trace(go.Scatter(
            x=[rx+1.5], y=[ry*1.15], mode='text',
            text=[f"<b>{cat_name}</b>"], textfont=dict(color='#38BDF8', size=11), showlegend=False
        ))
        # Sub-causes
        for idx, sc in enumerate(sub_causes):
            sub_y = ry * (0.6 - idx*0.3)
            fig.add_trace(go.Scatter(
                x=[rx + 0.8], y=[sub_y], mode='text',
                text=[f"• {sc}"], textfont=dict(color='#CBD5E1', size=9), showlegend=False
            ))

    fig.update_layout(
        title=dict(text=f"ROOT CAUSE ANALYSIS (RCA) FISHBONE — {asset_tag}", font=dict(color="#F8FAFC", size=14, family="Inter")),
        paper_bgcolor="#0F172A",
        plot_bgcolor="#0F172A",
        xaxis=dict(visible=False, range=[-0.5, 16]),
        yaxis=dict(visible=False, range=[-3.5, 3.5]),
        margin=dict(l=20, r=20, t=50, b=20),
        height=340
    )
    return fig
