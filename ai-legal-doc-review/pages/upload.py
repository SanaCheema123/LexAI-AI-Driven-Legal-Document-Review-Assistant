"""frontend/pages/upload.py — Professional upload page"""
import streamlit as st
from frontend.utils.api_client import api, APIError


def render():
    st.markdown("""
    <div class="page-header">
        <span class="page-icon">📤</span>
        <h1>Upload Document</h1>
        <p class="page-subtitle">Upload a legal document to begin AI-powered analysis</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="lex-card" style="margin-bottom:1.5rem;">
        <div style="display:flex;gap:2rem;flex-wrap:wrap;">
            <div style="display:flex;align-items:center;gap:0.5rem;">
                <span style="color:#c9a84c;font-size:1.2rem">📄</span>
                <span style="color:#8892a4;font-size:0.85rem">PDF Documents</span>
            </div>
            <div style="display:flex;align-items:center;gap:0.5rem;">
                <span style="color:#c9a84c;font-size:1.2rem">📝</span>
                <span style="color:#8892a4;font-size:0.85rem">Word Files (DOCX)</span>
            </div>
            <div style="display:flex;align-items:center;gap:0.5rem;">
                <span style="color:#c9a84c;font-size:1.2rem">📃</span>
                <span style="color:#8892a4;font-size:0.85rem">Plain Text (TXT)</span>
            </div>
            <div style="display:flex;align-items:center;gap:0.5rem;">
                <span style="color:#c9a84c;font-size:1.2rem">📊</span>
                <span style="color:#8892a4;font-size:0.85rem">Spreadsheets (XLSX)</span>
            </div>
            <div style="display:flex;align-items:center;gap:0.5rem;">
                <span style="color:#c9a84c;font-size:1.2rem">📎</span>
                <span style="color:#8892a4;font-size:0.85rem">Presentations (PPTX)</span>
            </div>
            <div style="display:flex;align-items:center;gap:0.5rem;">
                <span style="color:#8892a4;font-size:1.2rem">⚖️</span>
                <span style="color:#8892a4;font-size:0.85rem">Max 50 MB</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "DROP YOUR LEGAL DOCUMENT HERE",
        type=["pdf", "docx", "txt", "xlsx", "pptx"],
        help="Supports PDF, DOCX, TXT, XLSX, PPTX up to 50MB",
    )

    if uploaded_file:
        size_kb = uploaded_file.size / 1024
        size_str = f"{size_kb:.1f} KB" if size_kb < 1024 else f"{size_kb/1024:.2f} MB"
        st.markdown(f"""
        <div class="lex-card" style="border-color:rgba(201,168,76,0.3);">
            <div style="display:flex;align-items:center;gap:1rem;">
                <span style="font-size:2.5rem">📄</span>
                <div>
                    <div style="font-weight:600;color:#e8eaf0;font-size:1rem">{uploaded_file.name}</div>
                    <div style="color:#8892a4;font-size:0.83rem;margin-top:0.2rem">
                        {uploaded_file.type or 'document'} &nbsp;•&nbsp; {size_str}
                    </div>
                </div>
                <span style="margin-left:auto;color:#2ecc71;font-size:1.2rem">✅</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        if st.button("⬆️  Upload & Index Document", type="primary", use_container_width=True):
            with st.spinner("🔄 Processing document — parsing, chunking and indexing..."):
                try:
                    result = api.upload_document(uploaded_file, uploaded_file.name)
                    doc = result.get("document", {})

                    st.success("✅ Document successfully uploaded and indexed!")

                    st.markdown(f"""
                    <div class="metric-grid">
                        <div class="metric-card">
                            <span class="metric-value">{doc.get('page_count', '—')}</span>
                            <span class="metric-label">Pages</span>
                        </div>
                        <div class="metric-card">
                            <span class="metric-value">{doc.get('word_count', 0):,}</span>
                            <span class="metric-label">Words</span>
                        </div>
                        <div class="metric-card">
                            <span class="metric-value">{doc.get('chunk_count', '—')}</span>
                            <span class="metric-label">Chunks Indexed</span>
                        </div>
                        <div class="metric-card">
                            <span class="metric-value" style="color:#2ecc71;font-size:1rem">✅ Ready</span>
                            <span class="metric-label">Status</span>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

                    st.markdown(f"""
                    <div class="lex-card" style="border-color:rgba(46,204,113,0.2);background:rgba(46,204,113,0.04);">
                        <div style="font-size:0.78rem;color:#8892a4;margin-bottom:0.3rem;text-transform:uppercase;letter-spacing:1px;">Document ID</div>
                        <code style="font-size:0.85rem">{doc.get('doc_id')}</code>
                        <div style="margin-top:1rem;color:#8892a4;font-size:0.85rem">
                            👈 Select an analysis tool from the sidebar to get started
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

                    st.session_state["last_doc_id"] = doc.get("doc_id")
                    st.session_state["last_doc_name"] = doc.get("filename")

                except APIError as e:
                    st.error(f"❌ Upload failed: {e.message}")
                except Exception as e:
                    st.error(f"❌ Unexpected error: {e}")
