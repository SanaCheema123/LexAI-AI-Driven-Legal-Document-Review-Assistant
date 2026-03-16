"""frontend/components/doc_selector.py — Professional document picker"""
import streamlit as st
from typing import Tuple, Optional
from frontend.utils.api_client import api, APIError


def doc_selector() -> Tuple[Optional[str], Optional[str]]:
    try:
        data = api.list_documents()
        docs = data.get("documents", [])
    except Exception as e:
        st.error(f"❌ Cannot load documents: {e}")
        return None, None

    if not docs:
        st.markdown("""
        <div style="padding:2rem;text-align:center;background:rgba(201,168,76,0.05);border:1px dashed rgba(201,168,76,0.2);border-radius:12px;">
            <div style="font-size:2.5rem;margin-bottom:0.8rem">📂</div>
            <div style="color:#c9a84c;font-weight:600;margin-bottom:0.4rem">No documents yet</div>
            <div style="color:#8892a4;font-size:0.85rem">Go to <strong>Upload Document</strong> to add your first legal document</div>
        </div>
        """, unsafe_allow_html=True)
        return None, None

    doc_map = {d["filename"]: d["doc_id"] for d in docs}

    default_name = st.session_state.get("last_doc_name")
    default_index = 0
    if default_name and default_name in doc_map:
        default_index = list(doc_map.keys()).index(default_name)

    selected_name = st.selectbox(
        "SELECT DOCUMENT",
        options=list(doc_map.keys()),
        index=default_index,
    )
    doc_id = doc_map[selected_name]
    doc_meta = next((d for d in docs if d["doc_id"] == doc_id), {})

    ext = doc_meta.get("extension", "").upper().lstrip(".")
    words = doc_meta.get("word_count", 0)
    chunks = doc_meta.get("chunk_count", 0)
    uploaded = doc_meta.get("uploaded_at", "")[:10]

    st.markdown(f"""
    <div style="display:flex;gap:1.5rem;padding:0.7rem 1rem;background:rgba(201,168,76,0.05);border:1px solid rgba(201,168,76,0.15);border-radius:8px;margin-bottom:1rem;flex-wrap:wrap;">
        <span style="font-size:0.78rem;color:#8892a4">📄 <strong style="color:#c9a84c">{ext}</strong></span>
        <span style="font-size:0.78rem;color:#8892a4">📝 <strong style="color:#e8eaf0">{words:,}</strong> words</span>
        <span style="font-size:0.78rem;color:#8892a4">🧩 <strong style="color:#e8eaf0">{chunks}</strong> chunks</span>
        <span style="font-size:0.78rem;color:#8892a4">📅 <strong style="color:#e8eaf0">{uploaded}</strong></span>
    </div>
    <hr style="margin:0.5rem 0 1.2rem"/>
    """, unsafe_allow_html=True)

    return doc_id, selected_name
