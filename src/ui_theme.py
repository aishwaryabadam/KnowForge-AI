"""
Enterprise Industrial AI Theme & UI Components
Provides Siemens MindSphere / GE Digital APM / Honeywell Forge aesthetic styling and layout helper functions.
"""
import streamlit as st

ENTERPRISE_CSS = """
<style>
    /* Siemens MindSphere / GE APM Dark Deep Space Theme */
    .stApp {
        background-color: #080C14 !important;
        color: #E2E8F0 !important;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
    }
    
    /* Top Header Bar */
    .enterprise-header {
        background: linear-gradient(135deg, #0F172A 0%, #1E293B 50%, #0F172A 100%);
        border: 1px solid #334155;
        border-radius: 12px;
        padding: 20px 24px;
        margin-bottom: 20px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
    }
    .header-logo-text {
        font-size: 24px;
        font-weight: 900;
        letter-spacing: -0.5px;
        background: linear-gradient(90deg, #38BDF8 0%, #818CF8 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .header-badge {
        background: #1E3A8A;
        color: #93C5FD;
        padding: 4px 12px;
        border-radius: 16px;
        font-size: 11px;
        font-weight: 700;
        border: 1px solid #3B82F6;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    /* Glassmorphic Cards */
    .glass-card {
        background: rgba(15, 23, 42, 0.75);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid #1E293B;
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 16px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
    }
    
    /* KPI Card Component */
    .kpi-card {
        background: #0F172A;
        border: 1px solid #1E293B;
        border-radius: 10px;
        padding: 16px;
        text-align: center;
        transition: transform 0.2s ease, border-color 0.2s ease;
    }
    .kpi-card:hover {
        border-color: #38BDF8;
        transform: translateY(-2px);
    }
    .kpi-val {
        font-size: 28px;
        font-weight: 800;
        color: #38BDF8;
        margin-top: 4px;
    }
    .kpi-title {
        font-size: 11px;
        color: #94A3B8;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        font-weight: 600;
    }
    .kpi-sub {
        font-size: 11px;
        color: #10B981;
        margin-top: 4px;
        font-weight: 600;
    }
    
    /* Agent Pipeline Step Badges */
    .agent-pipeline-container {
        display: flex;
        align-items: center;
        gap: 8px;
        background: #0B1120;
        border: 1px solid #1E293B;
        padding: 12px 16px;
        border-radius: 10px;
        margin-bottom: 16px;
        overflow-x: auto;
    }
    .agent-step {
        background: #1E293B;
        color: #94A3B8;
        padding: 6px 12px;
        border-radius: 6px;
        font-size: 11px;
        font-weight: 700;
        border: 1px solid #334155;
        white-space: nowrap;
    }
    .agent-step.active {
        background: #0284C7;
        color: #FFFFFF;
        border-color: #38BDF8;
        box-shadow: 0 0 10px rgba(56, 189, 248, 0.4);
    }
    .agent-arrow {
        color: #64748B;
        font-size: 12px;
    }
    
    /* Real-Time Live Ticker */
    .alert-ticker {
        background: #1E1B4B;
        border: 1px solid #4338CA;
        border-radius: 8px;
        padding: 10px 16px;
        color: #C7D2FE;
        font-size: 12.5px;
        margin-bottom: 20px;
        display: flex;
        align-items: center;
        gap: 12px;
    }
    
    /* Status Badges */
    .badge-critical { background: #7F1D1D; color: #FEE2E2; padding: 4px 10px; border-radius: 6px; font-size: 11px; font-weight: 800; border: 1px solid #EF4444; }
    .badge-high { background: #7C2D12; color: #FFEDD5; padding: 4px 10px; border-radius: 6px; font-size: 11px; font-weight: 800; border: 1px solid #F97316; }
    .badge-medium { background: #713F12; color: #FEF9C3; padding: 4px 10px; border-radius: 6px; font-size: 11px; font-weight: 800; border: 1px solid #EAB308; }
    .badge-low { background: #14532D; color: #DCFCE7; padding: 4px 10px; border-radius: 6px; font-size: 11px; font-weight: 800; border: 1px solid #22C55E; }
    .badge-pass { background: #064E3B; color: #D1FAE5; padding: 4px 10px; border-radius: 6px; font-size: 11px; font-weight: 800; border: 1px solid #10B981; }

    /* Custom Streamlit Tabs Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #0F172A;
        padding: 6px;
        border-radius: 10px;
        border: 1px solid #1E293B;
    }
    .stTabs [data-baseweb="tab"] {
        height: 42px;
        white-space: pre;
        border-radius: 8px;
        color: #94A3B8;
        font-size: 13px;
        font-weight: 600;
    }
    .stTabs [aria-selected="true"] {
        background-color: #1E293B !important;
        color: #38BDF8 !important;
        border: 1px solid #38BDF8 !important;
    }
</style>
"""

def inject_enterprise_css():
    """Inject Siemens / GE APM theme stylesheet."""
    st.markdown(ENTERPRISE_CSS, unsafe_allow_html=True)

def render_kpi_card(title: str, value: str, subtext: str = "", delta_color: str = "#10B981"):
    """Render a high-density industrial KPI card."""
    return f"""
    <div class="kpi-card">
        <div class="kpi-title">{title}</div>
        <div class="kpi-val">{value}</div>
        <div class="kpi-sub" style="color: {delta_color};">{subtext}</div>
    </div>
    """

def render_agent_pipeline(active_step: int = 6):
    """Render multi-agent execution pipeline trace."""
    steps = [
        "1. Planner Agent",
        "2. Vector Retriever",
        "3. Graph Reasoner",
        "4. Compliance Auditor",
        "5. Predictive RCA Agent",
        "6. Decision & Action Agent"
    ]
    html = '<div class="agent-pipeline-container">'
    for idx, s in enumerate(steps):
        is_act = "active" if (idx + 1) <= active_step else ""
        html += f'<div class="agent-step {is_act}">{s}</div>'
        if idx < len(steps) - 1:
            html += '<div class="agent-arrow">➔</div>'
    html += '</div>'
    return html

def render_alert_ticker(text: str = "LIVE TELEMETRY STREAM: Pump P-101 vibration stable (1.2 mm/s) | Compressor C-202 Copper Particulate Warning (42 ppm) | Vessel V-401 Safety Permit Valid"):
    """Render simulated real-time alert ticker."""
    return f"""
    <div class="alert-ticker">
        <span style="background: #4338CA; color: #FFFFFF; padding: 2px 8px; border-radius: 4px; font-weight: bold; font-size: 10px;">LIVE EVENT STREAM</span>
        <span>{text}</span>
    </div>
    """
