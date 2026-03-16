"""frontend/pages/upload.py — Document upload page"""
import streamlit as st
from frontend.utils.api_client import api, APIError


def render():
    st.header("📤 Upload Legal Document")
    st.caption("Supported formats: PDF, DOCX, TXT, XLSX, PPTX — Max 50 MB")

    uploaded_file = st.file_uploader(
        "Choose a document",
        type=["pdf", "docx", "txt", "xlsx", "pptx"],
        help="Upload a legal document for AI analysis",
    )

    if uploaded_file:
        st.markdown(f"**Selected:** `{uploaded_file.name}` ({uploaded_file.size / 1024:.1f} KB)")

        if st.button("⬆️ Upload & Index Document", type="primary"):
            with st.spinner("Uploading and indexing… this may take a moment."):
                try:
                    result = api.upload_document(uploaded_file, uploaded_file.name)
                    doc = result.get("document", {})
                    st.success(f"✅ Document uploaded successfully!")

                    col1, col2, col3, col4 = st.columns(4)
                    col1.metric("Pages", doc.get("page_count", "—"))
                    col2.metric("Words", f"{doc.get('word_count', 0):,}")
                    col3.metric("Chunks Indexed", doc.get("chunk_count", "—"))
                    col4.metric("Status", doc.get("status", "—").capitalize())

                    st.info(f"**Document ID:** `{doc.get('doc_id')}`\n\nUse the sidebar to start analysing this document.")

                    # Store in session for quick access
                    st.session_state["last_doc_id"] = doc.get("doc_id")
                    st.session_state["last_doc_name"] = doc.get("filename")

                except APIError as e:
                    st.error(f"Upload failed: {e.message}")
                except Exception as e:
                    st.error(f"Unexpected error: {e}")
