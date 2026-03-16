"""frontend/pages/home.py — Professional landing dashboard"""
import streamlit as st
from frontend.utils.api_client import api, APIError


def render():
    st.markdown("""
    <div class="page-header">
        <span class="page-icon">🏛️</span>
        <h1>Legal Document Intelligence</h1>
        <p class="page-subtitle">AI-powered analysis, risk detection & clause extraction for legal professionals</p>
    </div>
    """, unsafe_allow_html=True)

    # ── Status bar ────────────────────────────────────────────────────────
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        try:
            health = api.health()
            st.markdown(f"""
            <div class="metric-card">
                <span style="font-size:1.5rem">🟢</span>
                <span class="metric-label" style="display:block;margin-top:0.4rem">API Status</span>
                <span class="metric-value" style="font-size:1.1rem;color:#2ecc71">Online</span>
            </div>
            """, unsafe_allow_html=True)
        except:
            st.markdown("""
            <div class="metric-card">
                <span style="font-size:1.5rem">🔴</span>
                <span class="metric-label" style="display:block;margin-top:0.4rem">API Status</span>
                <span class="metric-value" style="font-size:1.1rem;color:#e74c3c">Offline</span>
            </div>
            """, unsafe_allow_html=True)

    with col2:
        try:
            docs = api.list_documents()
            count = docs.get("count", 0)
        except:
            count = "—"
        st.markdown(f"""
        <div class="metric-card">
            <span style="font-size:1.5rem">📁</span>
            <span class="metric-label" style="display:block;margin-top:0.4rem">Documents</span>
            <span class="metric-value">{count}</span>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="metric-card">
            <span style="font-size:1.5rem">🤖</span>
            <span class="metric-label" style="display:block;margin-top:0.4rem">AI Engine</span>
            <span class="metric-value" style="font-size:1rem">OpenRouter</span>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown("""
        <div class="metric-card">
            <span style="font-size:1.5rem">⚡</span>
            <span class="metric-label" style="display:block;margin-top:0.4rem">AI Features</span>
            <span class="metric-value">6</span>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Feature grid ──────────────────────────────────────────────────────
    st.markdown('<div class="section-title">✨ What you can do</div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="feature-card">
            <span class="feature-icon">📋</span>
            <h4>Summarise</h4>
            <p>Extract structured executive summaries with parties, key dates, obligations and governing law.</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("""
        <div class="feature-card">
            <span class="feature-icon">⚠️</span>
            <h4>Risk Analysis</h4>
            <p>Identify risks, red flags, unfavourable clauses and missing protections with severity scores.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="feature-card">
            <span class="feature-icon">❓</span>
            <h4>Q&A</h4>
            <p>Ask natural language questions and get precise answers grounded in document context.</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("""
        <div class="feature-card">
            <span class="feature-icon">📌</span>
            <h4>Clause Extractor</h4>
            <p>Identify, classify and review all legal clauses with negotiation notes and standard benchmarks.</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="feature-card">
            <span class="feature-icon">📅</span>
            <h4>Obligations</h4>
            <p>Track all party obligations, deadlines, conditions and consequences of breach in one place.</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("""
        <div class="feature-card">
            <span class="feature-icon">🔍</span>
            <h4>Compare Documents</h4>
            <p>Side-by-side AI comparison of two contracts with similarity scoring and key difference analysis.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Quick start ───────────────────────────────────────────────────────
    st.markdown('<div class="section-title">🚀 Quick Start</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="lex-card">
        <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:1rem;text-align:center;">
            <div>
                <div style="font-size:1.8rem;margin-bottom:0.5rem">1️⃣</div>
                <div style="color:#c9a84c;font-weight:600;font-size:0.9rem;margin-bottom:0.3rem">Upload</div>
                <div style="color:#8892a4;font-size:0.82rem">PDF, DOCX, TXT, XLSX or PPTX</div>
            </div>
            <div>
                <div style="font-size:1.8rem;margin-bottom:0.5rem">2️⃣</div>
                <div style="color:#c9a84c;font-weight:600;font-size:0.9rem;margin-bottom:0.3rem">Select Analysis</div>
                <div style="color:#8892a4;font-size:0.82rem">Choose from 6 AI tools</div>
            </div>
            <div>
                <div style="font-size:1.8rem;margin-bottom:0.5rem">3️⃣</div>
                <div style="color:#c9a84c;font-weight:600;font-size:0.9rem;margin-bottom:0.3rem">Review Insights</div>
                <div style="color:#8892a4;font-size:0.82rem">AI-generated legal analysis</div>
            </div>
            <div>
                <div style="font-size:1.8rem;margin-bottom:0.5rem">4️⃣</div>
                <div style="color:#c9a84c;font-weight:600;font-size:0.9rem;margin-bottom:0.3rem">Ask Questions</div>
                <div style="color:#8892a4;font-size:0.82rem">Natural language Q&A</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="margin-top:1.5rem;padding:1rem 1.5rem;background:rgba(74,158,255,0.06);border:1px solid rgba(74,158,255,0.2);border-radius:8px;font-size:0.83rem;color:#7ab8ff;">
        ⚖️ <strong>Disclaimer:</strong> LexAI is for informational purposes only. Always consult a qualified legal professional for binding legal advice.
    </div>
    """, unsafe_allow_html=True)
