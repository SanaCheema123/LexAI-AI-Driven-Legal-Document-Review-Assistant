"""frontend/pages/summarise.py — Professional summary page"""
import streamlit as st
from frontend.utils.api_client import api, APIError
from frontend.components.doc_selector import doc_selector


def render():
    st.markdown("""
    <div class="page-header">
        <span class="page-icon">📋</span>
        <h1>Document Summary</h1>
        <p class="page-subtitle">AI-generated executive summary with key parties, dates and obligations</p>
    </div>
    """, unsafe_allow_html=True)

    doc_id, doc_name = doc_selector()
    if not doc_id:
        return

    if st.button("🤖  Generate Summary", type="primary", use_container_width=True):
        with st.spinner("📖 Reading and summarising document..."):
            try:
                result = api.summarise(doc_id)
                s = result.get("summary", {})

                # ── Executive summary ─────────────────────────────────────
                st.markdown(f"""
                <div class="lex-card" style="border-color:rgba(201,168,76,0.3);background:linear-gradient(135deg,rgba(201,168,76,0.06),rgba(201,168,76,0.02));">
                    <div style="font-size:0.75rem;text-transform:uppercase;letter-spacing:2px;color:#c9a84c;margin-bottom:0.7rem">⭐ Executive Summary</div>
                    <div style="color:#e8eaf0;font-size:1rem;line-height:1.8;font-family:'Playfair Display',serif">{s.get('executive_summary','—')}</div>
                </div>
                """, unsafe_allow_html=True)

                # ── Doc metadata ──────────────────────────────────────────
                st.markdown(f"""
                <div class="metric-grid">
                    <div class="metric-card">
                        <span style="font-size:1.3rem">📜</span>
                        <span class="metric-label" style="display:block;margin-top:0.3rem">Document Type</span>
                        <span style="color:#e8eaf0;font-size:0.9rem;font-weight:500">{s.get('document_type','—')}</span>
                    </div>
                    <div class="metric-card">
                        <span style="font-size:1.3rem">⚖️</span>
                        <span class="metric-label" style="display:block;margin-top:0.3rem">Governing Law</span>
                        <span style="color:#e8eaf0;font-size:0.9rem;font-weight:500">{s.get('governing_law','—')}</span>
                    </div>
                    <div class="metric-card">
                        <span style="font-size:1.3rem">📅</span>
                        <span class="metric-label" style="display:block;margin-top:0.3rem">Term Duration</span>
                        <span style="color:#e8eaf0;font-size:0.9rem;font-weight:500">{s.get('term_duration','—')}</span>
                    </div>
                    <div class="metric-card">
                        <span style="font-size:1.3rem">👥</span>
                        <span class="metric-label" style="display:block;margin-top:0.3rem">Parties</span>
                        <span style="color:#e8eaf0;font-size:0.9rem;font-weight:500">{len(s.get('parties_involved',[]))}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                col1, col2, col3 = st.columns(3)

                with col1:
                    parties = s.get("parties_involved", [])
                    st.markdown("""<div style="font-size:0.75rem;text-transform:uppercase;letter-spacing:1.5px;color:#8892a4;margin-bottom:0.7rem;margin-top:1rem">👥 Parties Involved</div>""", unsafe_allow_html=True)
                    for p in parties:
                        st.markdown(f"""<div style="padding:0.5rem 0.8rem;background:rgba(201,168,76,0.06);border:1px solid rgba(201,168,76,0.15);border-radius:6px;margin-bottom:0.4rem;font-size:0.87rem;color:#e8eaf0">🏢 {p}</div>""", unsafe_allow_html=True)

                with col2:
                    dates = s.get("key_dates", [])
                    st.markdown("""<div style="font-size:0.75rem;text-transform:uppercase;letter-spacing:1.5px;color:#8892a4;margin-bottom:0.7rem;margin-top:1rem">📅 Key Dates</div>""", unsafe_allow_html=True)
                    for d in dates:
                        st.markdown(f"""<div style="padding:0.5rem 0.8rem;background:rgba(74,158,255,0.06);border:1px solid rgba(74,158,255,0.15);border-radius:6px;margin-bottom:0.4rem;font-size:0.87rem;color:#e8eaf0"><span style="color:#4a9eff">{d.get('label','')}</span><br><span style="color:#8892a4;font-size:0.8rem">{d.get('date','')}</span></div>""", unsafe_allow_html=True)

                with col3:
                    st.markdown("""<div style="font-size:0.75rem;text-transform:uppercase;letter-spacing:1.5px;color:#8892a4;margin-bottom:0.7rem;margin-top:1rem">⚡ Key Obligations</div>""", unsafe_allow_html=True)
                    for o in s.get("key_obligations", []):
                        st.markdown(f"""<div style="padding:0.5rem 0.8rem;background:rgba(46,204,113,0.05);border:1px solid rgba(46,204,113,0.15);border-radius:6px;margin-bottom:0.4rem;font-size:0.83rem;color:#e8eaf0">• {o}</div>""", unsafe_allow_html=True)

                # ── Key rights ────────────────────────────────────────────
                rights = s.get("key_rights", [])
                if rights:
                    st.markdown("""<div style="font-size:0.75rem;text-transform:uppercase;letter-spacing:1.5px;color:#8892a4;margin:1.2rem 0 0.7rem">🛡️ Key Rights</div>""", unsafe_allow_html=True)
                    cols = st.columns(2)
                    for i, r in enumerate(rights):
                        with cols[i % 2]:
                            st.markdown(f"""<div style="padding:0.5rem 0.8rem;background:rgba(155,89,182,0.06);border:1px solid rgba(155,89,182,0.15);border-radius:6px;margin-bottom:0.4rem;font-size:0.83rem;color:#e8eaf0">🔹 {r}</div>""", unsafe_allow_html=True)

            except APIError as e:
                st.error(f"❌ Error: {e.message}")
            except Exception as e:
                st.error(f"❌ Unexpected error: {e}")
