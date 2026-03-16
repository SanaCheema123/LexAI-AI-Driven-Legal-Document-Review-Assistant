"""frontend/pages/obligations.py — Professional obligations tracker"""
import streamlit as st
import pandas as pd
from frontend.utils.api_client import api, APIError
from frontend.components.doc_selector import doc_selector


def render():
    st.markdown("""
    <div class="page-header">
        <span class="page-icon">📅</span>
        <h1>Obligations Tracker</h1>
        <p class="page-subtitle">Extract all obligations, duties and deadlines from the document</p>
    </div>
    """, unsafe_allow_html=True)

    doc_id, doc_name = doc_selector()
    if not doc_id:
        return

    if st.button("📋  Extract Obligations", type="primary", use_container_width=True):
        with st.spinner("📅 Identifying obligations and deadlines..."):
            try:
                result = api.extract_obligations(doc_id)
                data = result.get("obligations", {})
                obligations = data.get("obligations", [])

                st.markdown(f"""
                <div class="metric-grid" style="grid-template-columns:repeat(3,1fr);">
                    <div class="metric-card">
                        <span class="metric-value">{data.get('total_count', len(obligations))}</span>
                        <span class="metric-label">Total Obligations</span>
                    </div>
                    <div class="metric-card">
                        <span class="metric-value" style="color:#e74c3c">{data.get('high_priority_count',0)}</span>
                        <span class="metric-label">High Priority</span>
                    </div>
                    <div class="metric-card">
                        <span class="metric-value">{len(set(o.get('party','') for o in obligations))}</span>
                        <span class="metric-label">Parties</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                if not obligations:
                    st.info("No obligations found.")
                    return

                # ── Table ─────────────────────────────────────────────────
                st.markdown('<div class="section-title">📊 Overview Table</div>', unsafe_allow_html=True)
                rows = [{"ID": o.get("id",""), "Party": o.get("party",""), "Obligation": o.get("obligation","")[:70]+"…" if len(o.get("obligation",""))>70 else o.get("obligation",""), "Deadline": o.get("deadline","N/A"), "Section": o.get("clause_reference","—")} for o in obligations]
                st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

                # ── Detail ────────────────────────────────────────────────
                st.markdown('<div class="section-title">🔍 Detailed Obligations</div>', unsafe_allow_html=True)

                parties = ["All"] + sorted({o.get("party","Unknown") for o in obligations})
                selected_party = st.selectbox("Filter by Party", parties)

                for o in obligations:
                    if selected_party != "All" and o.get("party") != selected_party:
                        continue
                    with st.expander(f"📋  {o.get('id','')}  |  {o.get('party','—')}  —  {o.get('obligation','')[:55]}…"):
                        st.markdown(f"""
                        <div style="color:#e8eaf0;margin-bottom:0.8rem;line-height:1.7">{o.get('obligation','—')}</div>
                        <div style="display:grid;grid-template-columns:1fr 1fr;gap:0.8rem;">
                            <div style="padding:0.6rem 0.9rem;background:rgba(74,158,255,0.06);border:1px solid rgba(74,158,255,0.15);border-radius:6px;font-size:0.83rem;">
                                <div style="color:#4a9eff;font-size:0.72rem;text-transform:uppercase;letter-spacing:1px;margin-bottom:0.2rem">Deadline</div>
                                <div style="color:#e8eaf0">{o.get('deadline','N/A')}</div>
                            </div>
                            <div style="padding:0.6rem 0.9rem;background:rgba(201,168,76,0.06);border:1px solid rgba(201,168,76,0.15);border-radius:6px;font-size:0.83rem;">
                                <div style="color:#c9a84c;font-size:0.72rem;text-transform:uppercase;letter-spacing:1px;margin-bottom:0.2rem">Section</div>
                                <div style="color:#e8eaf0">{o.get('clause_reference','N/A')}</div>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
                        if o.get("condition"):
                            st.markdown(f'<div style="margin-top:0.6rem;font-size:0.83rem;color:#8892a4">⚡ <strong>Condition:</strong> {o["condition"]}</div>', unsafe_allow_html=True)
                        if o.get("consequence_of_breach"):
                            st.markdown(f"""
                            <div style="margin-top:0.6rem;padding:0.6rem 0.9rem;background:rgba(231,76,60,0.07);border:1px solid rgba(231,76,60,0.2);border-radius:6px;font-size:0.83rem;">
                                ⚠️ <strong style="color:#e74c3c">Breach Consequence:</strong>
                                <span style="color:#e8eaf0"> {o['consequence_of_breach']}</span>
                            </div>
                            """, unsafe_allow_html=True)

            except APIError as e:
                st.error(f"❌ Error: {e.message}")
            except Exception as e:
                st.error(f"❌ Unexpected error: {e}")
