"""frontend/pages/home.py — Landing / dashboard page"""
import streamlit as st
from frontend.utils.api_client import api, APIError


def render():
    st.markdown('<div class="main-header">⚖️ AI Legal Document Review Assistant</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Upload, analyse, and extract insights from legal documents using AI</div>', unsafe_allow_html=True)

    # API status
    col1, col2, col3 = st.columns(3)
    with col1:
        try:
            health = api.health()
            st.success(f"✅ API Online — LLM: {health.get('llm_provider', 'N/A').upper()}")
        except Exception:
            st.error("❌ API Offline — Start the Flask server")

    # Document stats
    with col2:
        try:
            docs = api.list_documents()
            count = docs.get("count", 0)
            st.metric("Documents Indexed", count)
        except Exception:
            st.metric("Documents Indexed", "—")

    with col3:
        st.metric("AI Features", "6 Analysis Tools")

    st.markdown("---")

    # Feature cards
    st.subheader("What you can do")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.info("**📋 Summarise**\nGet a structured executive summary with parties, dates, and key obligations.")
        st.info("**⚠️ Risk Analysis**\nIdentify risks, red flags, and missing clauses with severity scores.")
    with c2:
        st.info("**❓ Q&A**\nAsk natural language questions about any uploaded document.")
        st.info("**📌 Clause Extraction**\nExtract and classify all legal clauses with negotiation notes.")
    with c3:
        st.info("**📅 Obligations**\nList all party obligations, deadlines, and breach consequences.")
        st.info("**🔍 Compare**\nSide-by-side comparison of two legal documents.")

    st.markdown("---")
    st.subheader("Quick Start")
    st.markdown("""
1. **Upload** your legal document (PDF, DOCX, TXT, XLSX, or PPTX)
2. **Select an analysis** from the sidebar
3. **Review** the AI-generated insights
4. **Ask follow-up questions** using the Q&A feature

> ⚠️ This tool is for informational purposes only. Always consult a qualified legal professional.
""")
