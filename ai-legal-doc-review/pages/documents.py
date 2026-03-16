"""frontend/pages/documents.py — Professional document library"""
import streamlit as st
from frontend.utils.api_client import api, APIError


def render():
    st.markdown("""
    <div class="page-header">
        <span class="page-icon">📁</span>
        <h1>My Documents</h1>
        <p class="page-subtitle">Manage your uploaded legal documents</p>
    </div>
    """, unsafe_allow_html=True)

    try:
        data = api.list_documents()
        docs = data.get("documents", [])
    except APIError as e:
        st.error(f"❌ Could not load documents: {e.message}")
        return
    except Exception as e:
        st.error(f"❌ API unavailable: {e}")
        return

    if not docs:
        st.markdown("""
        <div style="padding:3rem;text-align:center;background:rgba(201,168,76,0.04);border:1px dashed rgba(201,168,76,0.2);border-radius:12px;margin-top:1rem;">
            <div style="font-size:3rem;margin-bottom:1rem">📂</div>
            <div style="color:#c9a84c;font-weight:600;font-size:1.1rem;margin-bottom:0.5rem">No documents uploaded yet</div>
            <div style="color:#8892a4;font-size:0.9rem">Go to <strong>Upload Document</strong> to get started</div>
        </div>
        """, unsafe_allow_html=True)
        return

    st.markdown(f"""
    <div class="metric-grid" style="grid-template-columns:repeat(3,1fr);margin-bottom:1.5rem;">
        <div class="metric-card">
            <span class="metric-value">{len(docs)}</span>
            <span class="metric-label">Total Documents</span>
        </div>
        <div class="metric-card">
            <span class="metric-value">{sum(d.get('word_count',0) for d in docs):,}</span>
            <span class="metric-label">Total Words</span>
        </div>
        <div class="metric-card">
            <span class="metric-value">{sum(d.get('chunk_count',0) for d in docs):,}</span>
            <span class="metric-label">Total Chunks</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    for doc in docs:
        ext = doc.get("extension","").upper().lstrip(".")
        with st.expander(f"📄  {doc['filename']}  —  {ext}", expanded=False):
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Pages", doc.get("page_count", "—"))
            col2.metric("Words", f"{doc.get('word_count',0):,}")
            col3.metric("Chunks", doc.get("chunk_count", "—"))
            col4.metric("Uploaded", doc.get("uploaded_at","")[:10])

            st.markdown(f'<div style="margin:0.5rem 0;font-size:0.78rem;color:#8892a4">🔑 ID: <code>{doc["doc_id"]}</code></div>', unsafe_allow_html=True)

            if doc.get("text_preview"):
                st.text_area("Preview", doc["text_preview"], height=90, disabled=True)

            col_a, col_b, _ = st.columns([1, 1.5, 3])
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
                    st.success(f"Selected: {doc['filename']}")
