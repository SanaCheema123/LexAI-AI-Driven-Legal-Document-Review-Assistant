"""
frontend/components/doc_selector.py
Reusable document selector widget used across analysis pages.
"""
import streamlit as st
from typing import Tuple, Optional
from frontend.utils.api_client import api, APIError


def doc_selector() -> Tuple[Optional[str], Optional[str]]:
    """
    Renders a document picker in the sidebar context.
    Returns (doc_id, doc_name) or (None, None) if nothing selected.
    """
    try:
        data = api.list_documents()
        docs = data.get("documents", [])
    except Exception as e:
        st.error(f"Cannot load documents: {e}")
        return None, None

    if not docs:
        st.warning("No documents uploaded. Go to **Upload Document** first.")
        return None, None

    doc_map = {d["filename"]: d["doc_id"] for d in docs}

    # Pre-select last uploaded doc if available
    default_name = st.session_state.get("last_doc_name")
    default_index = 0
    if default_name and default_name in doc_map:
        default_index = list(doc_map.keys()).index(default_name)

    selected_name = st.selectbox(
        "Select Document",
        options=list(doc_map.keys()),
        index=default_index,
        help="Choose the document to analyse",
    )
    doc_id = doc_map[selected_name]

    # Show quick stats
    doc_meta = next((d for d in docs if d["doc_id"] == doc_id), {})
    c1, c2, c3 = st.columns(3)
    c1.caption(f"📄 {doc_meta.get('extension', '').upper()}")
    c2.caption(f"📝 {doc_meta.get('word_count', 0):,} words")
    c3.caption(f"📦 {doc_meta.get('chunk_count', 0)} chunks")

    st.markdown("---")
    return doc_id, selected_name
