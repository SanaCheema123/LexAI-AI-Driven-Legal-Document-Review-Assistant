"""frontend/pages/documents.py — Document library page"""
import streamlit as st
import pandas as pd
from frontend.utils.api_client import api, APIError


def render():
    st.header("📁 My Documents")

    try:
        data = api.list_documents()
        docs = data.get("documents", [])
    except APIError as e:
        st.error(f"Could not load documents: {e.message}")
        return
    except Exception as e:
        st.error(f"API unavailable: {e}")
        return

    if not docs:
        st.info("No documents uploaded yet. Go to **Upload Document** to get started.")
        return

    st.metric("Total Documents", len(docs))
    st.markdown("---")

    for doc in docs:
        with st.expander(f"📄 {doc['filename']} — {doc['extension'].upper()}", expanded=False):
            c1, c2, c3, c4 = st.columns(4)
            c1.metric("Pages", doc.get("page_count", "—"))
            c2.metric("Words", f"{doc.get('word_count', 0):,}")
            c3.metric("Chunks", doc.get("chunk_count", "—"))
            c4.metric("Uploaded", doc.get("uploaded_at", "—")[:10])

            st.caption(f"**ID:** `{doc['doc_id']}`")
            if doc.get("text_preview"):
                st.text_area("Preview", doc["text_preview"], height=100, disabled=True)

            col_a, col_b = st.columns([1, 5])
            with col_a:
                if st.button("🗑️ Delete", key=f"del_{doc['doc_id']}"):
                    try:
                        api.delete_document(doc["doc_id"])
                        st.success("Deleted!")
                        st.rerun()
                    except APIError as e:
                        st.error(e.message)
            with col_b:
                if st.button("✅ Select for Analysis", key=f"sel_{doc['doc_id']}"):
                    st.session_state["last_doc_id"] = doc["doc_id"]
                    st.session_state["last_doc_name"] = doc["filename"]
                    st.success(f"Selected: {doc['filename']} — use the sidebar to analyse")
