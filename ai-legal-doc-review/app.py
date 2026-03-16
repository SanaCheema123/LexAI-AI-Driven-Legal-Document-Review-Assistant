"""
frontend/app.py — Professional Legal AI Assistant UI
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st

st.set_page_config(
    page_title="LexAI — Legal Document Intelligence",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&family=DM+Sans:wght@300;400;500;600&family=JetBrains+Mono:wght@400;500&display=swap');

:root {
    --bg-primary: #0a0c10;
    --bg-secondary: #0f1117;
    --bg-card: #13161e;
    --bg-card-hover: #181c27;
    --accent-gold: #c9a84c;
    --accent-gold-light: #e8c96d;
    --accent-gold-dim: rgba(201,168,76,0.15);
    --accent-blue: #4a9eff;
    --accent-blue-dim: rgba(74,158,255,0.12);
    --accent-green: #2ecc71;
    --accent-red: #e74c3c;
    --accent-orange: #f39c12;
    --text-primary: #e8eaf0;
    --text-secondary: #8892a4;
    --text-muted: #4a5568;
    --border: rgba(201,168,76,0.18);
    --border-subtle: rgba(255,255,255,0.06);
    --shadow: 0 8px 32px rgba(0,0,0,0.4);
    --shadow-gold: 0 0 30px rgba(201,168,76,0.12);
    --radius: 12px;
    --radius-sm: 8px;
}

/* ── Reset & Base ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif !important;
    background-color: var(--bg-primary) !important;
    color: var(--text-primary) !important;
}

.main .block-container {
    padding: 1.5rem 2rem 3rem 2rem !important;
    max-width: 1200px !important;
    background: var(--bg-primary) !important;
}

/* ── Animated background mesh ── */
.main::before {
    content: '';
    position: fixed;
    top: 0; left: 0; right: 0; bottom: 0;
    background:
        radial-gradient(ellipse 80% 50% at 20% 10%, rgba(201,168,76,0.04) 0%, transparent 60%),
        radial-gradient(ellipse 60% 40% at 80% 80%, rgba(74,158,255,0.03) 0%, transparent 60%),
        radial-gradient(ellipse 40% 60% at 50% 50%, rgba(201,168,76,0.02) 0%, transparent 70%);
    pointer-events: none;
    z-index: 0;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d0f15 0%, #0a0c10 100%) !important;
    border-right: 1px solid var(--border) !important;
    box-shadow: 4px 0 24px rgba(0,0,0,0.3) !important;
}

section[data-testid="stSidebar"] .block-container {
    padding: 0 !important;
}

/* ── Sidebar logo area ── */
.sidebar-logo {
    padding: 2rem 1.5rem 1.5rem;
    border-bottom: 1px solid var(--border);
    margin-bottom: 1rem;
    background: linear-gradient(135deg, rgba(201,168,76,0.08), transparent);
    animation: fadeInDown 0.6s ease;
}

.sidebar-logo .logo-icon {
    font-size: 2.5rem;
    display: block;
    margin-bottom: 0.5rem;
    animation: pulse-glow 3s ease-in-out infinite;
}

.sidebar-logo .logo-title {
    font-family: 'Playfair Display', serif !important;
    font-size: 1.4rem !important;
    font-weight: 700 !important;
    background: linear-gradient(135deg, var(--accent-gold), var(--accent-gold-light));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    letter-spacing: 0.5px;
    margin: 0 !important;
}

.sidebar-logo .logo-sub {
    font-size: 0.72rem !important;
    color: var(--text-muted) !important;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-top: 0.2rem;
}

/* ── Nav items ── */
div[data-testid="stRadio"] > div {
    gap: 0.2rem !important;
}

div[data-testid="stRadio"] label {
    background: transparent !important;
    border: 1px solid transparent !important;
    border-radius: var(--radius-sm) !important;
    padding: 0.65rem 1.2rem !important;
    margin: 0.1rem 0.8rem !important;
    cursor: pointer !important;
    transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1) !important;
    font-size: 0.88rem !important;
    color: var(--text-secondary) !important;
    display: flex !important;
    align-items: center !important;
    gap: 0.5rem !important;
}

div[data-testid="stRadio"] label:hover {
    background: var(--accent-gold-dim) !important;
    border-color: var(--border) !important;
    color: var(--text-primary) !important;
    transform: translateX(4px) !important;
}

div[data-testid="stRadio"] label[data-checked="true"],
div[data-testid="stRadio"] label:has(input:checked) {
    background: linear-gradient(135deg, rgba(201,168,76,0.18), rgba(201,168,76,0.08)) !important;
    border-color: rgba(201,168,76,0.4) !important;
    color: var(--accent-gold-light) !important;
    font-weight: 500 !important;
    box-shadow: 0 2px 12px rgba(201,168,76,0.1) !important;
}

div[data-testid="stRadio"] input { display: none !important; }

/* ── Page headers ── */
.page-header {
    padding: 2rem 0 1.5rem;
    border-bottom: 1px solid var(--border-subtle);
    margin-bottom: 2rem;
    animation: fadeInUp 0.5s ease;
}

.page-header .page-icon {
    font-size: 2.5rem;
    display: inline-block;
    animation: bounceIn 0.6s cubic-bezier(0.68,-0.55,0.265,1.55);
    margin-right: 0.5rem;
}

.page-header h1 {
    font-family: 'Playfair Display', serif !important;
    font-size: 2.2rem !important;
    font-weight: 700 !important;
    color: var(--text-primary) !important;
    margin: 0.3rem 0 0.5rem !important;
    line-height: 1.2 !important;
}

.page-header .page-subtitle {
    color: var(--text-secondary) !important;
    font-size: 0.95rem !important;
    margin: 0 !important;
}

/* ── Cards ── */
.lex-card {
    background: var(--bg-card);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius);
    padding: 1.5rem;
    margin: 1rem 0;
    transition: all 0.3s ease;
    animation: fadeInUp 0.5s ease;
    position: relative;
    overflow: hidden;
}

.lex-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, transparent, var(--accent-gold), transparent);
    opacity: 0;
    transition: opacity 0.3s ease;
}

.lex-card:hover {
    background: var(--bg-card-hover);
    border-color: var(--border);
    box-shadow: var(--shadow-gold);
    transform: translateY(-2px);
}

.lex-card:hover::before { opacity: 1; }

/* ── Metric cards ── */
.metric-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
    gap: 1rem;
    margin: 1.5rem 0;
    animation: fadeInUp 0.5s ease 0.1s both;
}

.metric-card {
    background: var(--bg-card);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius);
    padding: 1.2rem 1.5rem;
    text-align: center;
    transition: all 0.3s ease;
    position: relative;
    overflow: hidden;
}

.metric-card::after {
    content: '';
    position: absolute;
    bottom: 0; left: 0; right: 0;
    height: 3px;
    background: linear-gradient(90deg, var(--accent-gold), var(--accent-blue));
    transform: scaleX(0);
    transition: transform 0.3s ease;
}

.metric-card:hover::after { transform: scaleX(1); }
.metric-card:hover { transform: translateY(-3px); box-shadow: var(--shadow); }

.metric-card .metric-value {
    font-family: 'Playfair Display', serif;
    font-size: 2rem;
    font-weight: 700;
    color: var(--accent-gold-light);
    display: block;
}

.metric-card .metric-label {
    font-size: 0.78rem;
    color: var(--text-muted);
    text-transform: uppercase;
    letter-spacing: 1.5px;
    margin-top: 0.3rem;
}

/* ── Buttons ── */
.stButton > button {
    background: linear-gradient(135deg, var(--accent-gold), #b8912a) !important;
    color: #0a0c10 !important;
    border: none !important;
    border-radius: var(--radius-sm) !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.9rem !important;
    padding: 0.65rem 1.8rem !important;
    transition: all 0.25s cubic-bezier(0.4,0,0.2,1) !important;
    letter-spacing: 0.3px !important;
    box-shadow: 0 4px 15px rgba(201,168,76,0.3) !important;
    position: relative !important;
    overflow: hidden !important;
}

.stButton > button::before {
    content: '';
    position: absolute;
    top: 50%; left: 50%;
    width: 0; height: 0;
    background: rgba(255,255,255,0.2);
    border-radius: 50%;
    transform: translate(-50%, -50%);
    transition: width 0.4s ease, height 0.4s ease;
}

.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(201,168,76,0.45) !important;
    background: linear-gradient(135deg, var(--accent-gold-light), var(--accent-gold)) !important;
}

.stButton > button:hover::before { width: 300px; height: 300px; }
.stButton > button:active { transform: translateY(0) !important; }

/* ── Inputs ── */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea,
.stSelectbox > div > div > div {
    background: var(--bg-card) !important;
    border: 1px solid var(--border-subtle) !important;
    border-radius: var(--radius-sm) !important;
    color: var(--text-primary) !important;
    font-family: 'DM Sans', sans-serif !important;
    transition: all 0.2s ease !important;
}

.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: var(--accent-gold) !important;
    box-shadow: 0 0 0 3px rgba(201,168,76,0.12) !important;
}

/* ── File uploader ── */
.stFileUploader > div {
    background: var(--bg-card) !important;
    border: 2px dashed var(--border) !important;
    border-radius: var(--radius) !important;
    transition: all 0.3s ease !important;
}

.stFileUploader > div:hover {
    border-color: var(--accent-gold) !important;
    background: var(--accent-gold-dim) !important;
}

/* ── Alerts & messages ── */
.stSuccess > div {
    background: rgba(46,204,113,0.1) !important;
    border: 1px solid rgba(46,204,113,0.3) !important;
    border-radius: var(--radius-sm) !important;
    color: #2ecc71 !important;
    animation: slideInRight 0.4s ease !important;
}

.stError > div {
    background: rgba(231,76,60,0.1) !important;
    border: 1px solid rgba(231,76,60,0.3) !important;
    border-radius: var(--radius-sm) !important;
    color: #e74c3c !important;
}

.stWarning > div {
    background: rgba(243,156,18,0.1) !important;
    border: 1px solid rgba(243,156,18,0.3) !important;
    border-radius: var(--radius-sm) !important;
    color: #f39c12 !important;
}

.stInfo > div {
    background: rgba(74,158,255,0.08) !important;
    border: 1px solid rgba(74,158,255,0.2) !important;
    border-radius: var(--radius-sm) !important;
    color: #7ab8ff !important;
}

/* ── Expanders ── */
.streamlit-expanderHeader {
    background: var(--bg-card) !important;
    border: 1px solid var(--border-subtle) !important;
    border-radius: var(--radius-sm) !important;
    color: var(--text-primary) !important;
    font-family: 'DM Sans', sans-serif !important;
    transition: all 0.2s ease !important;
}

.streamlit-expanderHeader:hover {
    background: var(--bg-card-hover) !important;
    border-color: var(--border) !important;
    color: var(--accent-gold-light) !important;
}

.streamlit-expanderContent {
    background: var(--bg-card) !important;
    border: 1px solid var(--border-subtle) !important;
    border-top: none !important;
    border-radius: 0 0 var(--radius-sm) var(--radius-sm) !important;
}

/* ── Dataframe ── */
.stDataFrame {
    border: 1px solid var(--border-subtle) !important;
    border-radius: var(--radius) !important;
    overflow: hidden !important;
}

/* ── Metrics ── */
[data-testid="stMetric"] {
    background: var(--bg-card) !important;
    border: 1px solid var(--border-subtle) !important;
    border-radius: var(--radius) !important;
    padding: 1rem 1.2rem !important;
    transition: all 0.3s ease !important;
}

[data-testid="stMetric"]:hover {
    border-color: var(--border) !important;
    transform: translateY(-2px) !important;
}

[data-testid="stMetricLabel"] {
    color: var(--text-muted) !important;
    font-size: 0.78rem !important;
    text-transform: uppercase !important;
    letter-spacing: 1.5px !important;
}

[data-testid="stMetricValue"] {
    color: var(--accent-gold-light) !important;
    font-family: 'Playfair Display', serif !important;
    font-size: 1.8rem !important;
}

/* ── Dividers ── */
hr {
    border: none !important;
    border-top: 1px solid var(--border-subtle) !important;
    margin: 1.5rem 0 !important;
}

/* ── Spinner ── */
.stSpinner > div {
    border-color: var(--accent-gold) transparent transparent transparent !important;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: var(--bg-primary); }
::-webkit-scrollbar-thumb { background: var(--text-muted); border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: var(--accent-gold); }

/* ── Risk badges ── */
.risk-badge {
    display: inline-block;
    padding: 0.25rem 0.75rem;
    border-radius: 20px;
    font-size: 0.78rem;
    font-weight: 600;
    letter-spacing: 0.5px;
    text-transform: uppercase;
}
.risk-critical { background: rgba(231,76,60,0.15); color: #e74c3c; border: 1px solid rgba(231,76,60,0.3); }
.risk-high { background: rgba(230,126,34,0.15); color: #e67e22; border: 1px solid rgba(230,126,34,0.3); }
.risk-medium { background: rgba(243,156,18,0.15); color: #f39c12; border: 1px solid rgba(243,156,18,0.3); }
.risk-low { background: rgba(46,204,113,0.15); color: #2ecc71; border: 1px solid rgba(46,204,113,0.3); }

/* ── Animations ── */
@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes fadeInDown {
    from { opacity: 0; transform: translateY(-15px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes slideInRight {
    from { opacity: 0; transform: translateX(-15px); }
    to { opacity: 1; transform: translateX(0); }
}

@keyframes bounceIn {
    0% { transform: scale(0.3); opacity: 0; }
    50% { transform: scale(1.1); }
    70% { transform: scale(0.9); }
    100% { transform: scale(1); opacity: 1; }
}

@keyframes pulse-glow {
    0%, 100% { filter: drop-shadow(0 0 8px rgba(201,168,76,0.4)); }
    50% { filter: drop-shadow(0 0 20px rgba(201,168,76,0.8)); }
}

@keyframes shimmer {
    0% { background-position: -200% center; }
    100% { background-position: 200% center; }
}

@keyframes float {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-6px); }
}

/* ── Status indicator ── */
.status-dot {
    display: inline-block;
    width: 8px; height: 8px;
    border-radius: 50%;
    margin-right: 6px;
    animation: pulse-dot 2s ease-in-out infinite;
}
.status-online { background: var(--accent-green); box-shadow: 0 0 8px var(--accent-green); }
.status-offline { background: var(--accent-red); }

@keyframes pulse-dot {
    0%, 100% { opacity: 1; transform: scale(1); }
    50% { opacity: 0.6; transform: scale(0.85); }
}

/* ── Caption & labels ── */
.stCaption { color: var(--text-muted) !important; }

/* ── Selectbox label ── */
.stSelectbox label, .stTextArea label, .stTextInput label, .stFileUploader label {
    color: var(--text-secondary) !important;
    font-size: 0.85rem !important;
    font-weight: 500 !important;
    letter-spacing: 0.3px !important;
    text-transform: uppercase !important;
}

/* ── Progress bar ── */
.stProgress > div > div {
    background: linear-gradient(90deg, var(--accent-gold), var(--accent-blue)) !important;
    border-radius: 4px !important;
}

/* ── Code blocks ── */
code {
    background: var(--bg-card) !important;
    color: var(--accent-gold) !important;
    border: 1px solid var(--border-subtle) !important;
    border-radius: 4px !important;
    font-family: 'JetBrains Mono', monospace !important;
    padding: 0.15rem 0.4rem !important;
    font-size: 0.85em !important;
}

/* ── Sidebar footer ── */
.sidebar-footer {
    padding: 1rem 1.5rem;
    border-top: 1px solid var(--border);
    margin-top: auto;
    font-size: 0.72rem;
    color: var(--text-muted);
    letter-spacing: 0.5px;
}

/* ── Feature cards on home ── */
.feature-card {
    background: var(--bg-card);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius);
    padding: 1.5rem;
    height: 100%;
    transition: all 0.35s cubic-bezier(0.4,0,0.2,1);
    position: relative;
    overflow: hidden;
    cursor: default;
}

.feature-card .feature-icon {
    font-size: 2rem;
    display: block;
    margin-bottom: 0.8rem;
    transition: transform 0.3s ease;
}

.feature-card:hover .feature-icon { transform: scale(1.2) rotate(-5deg); }

.feature-card h4 {
    font-family: 'Playfair Display', serif !important;
    color: var(--accent-gold-light) !important;
    font-size: 1rem !important;
    margin: 0 0 0.5rem !important;
}

.feature-card p {
    color: var(--text-secondary) !important;
    font-size: 0.85rem !important;
    margin: 0 !important;
    line-height: 1.6 !important;
}

.feature-card:hover {
    background: var(--bg-card-hover);
    border-color: rgba(201,168,76,0.3);
    transform: translateY(-4px);
    box-shadow: 0 12px 30px rgba(0,0,0,0.3), 0 0 0 1px rgba(201,168,76,0.1);
}

/* ── Gold text ── */
.gold-text {
    background: linear-gradient(135deg, var(--accent-gold), var(--accent-gold-light));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

/* ── Section title ── */
.section-title {
    font-family: 'Playfair Display', serif !important;
    font-size: 1.2rem !important;
    color: var(--text-primary) !important;
    margin: 1.5rem 0 1rem !important;
    padding-bottom: 0.5rem !important;
    border-bottom: 1px solid var(--border-subtle) !important;
}

/* ── Hide Streamlit branding ── */
#MainMenu, footer, header { visibility: hidden !important; }
.stDeployButton { display: none !important; }
</style>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────

PAGES = {
    "🏛️  Home":              "pages.home",
    "📤  Upload Document":   "pages.upload",
    "📁  My Documents":      "pages.documents",
    "📋  Summarise":         "pages.summarise",
    "❓  Q&A":               "pages.qa",
    "⚠️  Risk Analysis":     "pages.risks",
    "📌  Clause Extractor":  "pages.clauses",
    "📅  Obligations":       "pages.obligations",
    "🔍  Compare Docs":      "pages.compare",
}

with st.sidebar:
    st.markdown("""
    <div class="sidebar-logo">
        <span class="logo-icon">⚖️</span>
        <div class="logo-title">LexAI</div>
        <div class="logo-sub">Legal Document Intelligence</div>
    </div>
    """, unsafe_allow_html=True)

    selected = st.radio("nav", list(PAGES.keys()), label_visibility="collapsed")

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div class="sidebar-footer">
        <div style="margin-bottom:4px;">⚡ Powered by OpenRouter AI</div>
        <div>🔒 ChromaDB Vector Search</div>
    </div>
    """, unsafe_allow_html=True)

# ── Page routing ──────────────────────────────────────────────────────────

import importlib

module_path = PAGES[selected]
try:
    page_module = importlib.import_module(module_path)
    page_module.render()
except Exception as e:
    st.error(f"Failed to load page: {e}")
    st.exception(e)
