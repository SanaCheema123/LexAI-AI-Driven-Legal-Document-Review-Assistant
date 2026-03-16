"""
frontend/app.py
Main Streamlit application — sidebar navigation router
"""
import sys
from pathlib import Path

# Ensure project root is on the path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st

st.set_page_config(
    page_title="AI Legal Document Review",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────

st.markdown("""
<style>
    .main-header {
        font-size: 2rem;
        font-weight: 700;
        color: #1e3a5f;
        margin-bottom: 0.2rem;
    }
    .sub-header {
        font-size: 1rem;
        color: #6c757d;
        margin-bottom: 1.5rem;
    }
    .risk-critical { color: #dc3545; font-weight: 700; }
    .risk-high     { color: #fd7e14; font-weight: 600; }
    .risk-medium   { color: #ffc107; font-weight: 600; }
    .risk-low      { color: #28a745; font-weight: 600; }
    .stButton > button { border-radius: 8px; }
    section[data-testid="stSidebar"] { background-color: #f8f9fa; }
</style>
""", unsafe_allow_html=True)

# ── Sidebar navigation ────────────────────────────────────────────────────

PAGES = {
    "🏠 Home":             "pages.home",
    "📤 Upload Document":  "pages.upload",
    "📁 My Documents":     "pages.documents",
    "📋 Summarise":        "pages.summarise",
    "❓ Q&A":              "pages.qa",
    "⚠️ Risk Analysis":    "pages.risks",
    "📌 Clause Extractor": "pages.clauses",
    "📅 Obligations":      "pages.obligations",
    "🔍 Compare Docs":     "pages.compare",
}

with st.sidebar:
    st.markdown("## ⚖️ Legal AI Assistant")
    st.markdown("---")
    selected = st.radio("Navigation", list(PAGES.keys()), label_visibility="collapsed")
    st.markdown("---")
    st.caption("Powered by Gemini / OpenAI + ChromaDB")

# ── Page routing ──────────────────────────────────────────────────────────

import importlib

module_path = PAGES[selected]
try:
    page_module = importlib.import_module(module_path)
    page_module.render()
except Exception as e:
    st.error(f"Failed to load page: {e}")
    st.exception(e)
