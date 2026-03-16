"""frontend/pages/clauses.py — Professional clause extractor"""
import streamlit as st
from frontend.utils.api_client import api, APIError
from frontend.components.doc_selector import doc_selector


def render():
    st.markdown("""
    <div class="page-header">
        <span class="page-icon">📌</span>
        <h1>Clause Extractor</h1>
        <p class="page-subtitle">Identify and classify all legal clauses with negotiation insights</p>
    </div>
    """, unsafe_allow_html=True)

    doc_id, doc_name = doc_selector()
    if not doc_id:
        return

    if st.button("🔎  Extract Clauses", type="primary", use_container_width=True):
        with st.spinner("📌 Identifying and classifying clauses..."):
            try:
                result = api.extract_clauses(doc_id)
                data = result.get("clauses", {})
                clauses = data.get("clauses", [])
                missing = data.get("missing_standard_clauses", [])

                st.markdown(f"""
                <div class="metric-grid" style="grid-template-columns:repeat(3,1fr);">
                    <div class="metric-card">
                        <span class="metric-value">{data.get('clause_count', len(clauses))}</span>
                        <span class="metric-label">Clauses Found</span>
                    </div>
                    <div class="metric-card">
                        <span class="metric-value" style="color:#2ecc71">{sum(1 for c in clauses if c.get('is_standard', True))}</span>
                        <span class="metric-label">Standard Clauses</span>
                    </div>
                    <div class="metric-card">
                        <span class="metric-value" style="color:#f39c12">{sum(1 for c in clauses if not c.get('is_standard', True))}</span>
                        <span class="metric-label">Non-Standard</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                if missing:
                    missing_html = " &nbsp;•&nbsp; ".join(f"<code>{m}</code>" for m in missing)
                    st.markdown(f"""
                    <div style="padding:0.8rem 1.2rem;background:rgba(243,156,18,0.07);border:1px solid rgba(243,156,18,0.2);border-radius:8px;margin:1rem 0;font-size:0.85rem;">
                        ⚠️ <strong style="color:#f39c12">Missing Standard Clauses:</strong>
                        <span style="color:#8892a4;margin-left:0.5rem">{missing_html}</span>
                    </div>
                    """, unsafe_allow_html=True)

                if not clauses:
                    st.info("No clauses found.")
                    return

                # ── Filter ────────────────────────────────────────────────
                types = sorted({c.get("type", "Other") for c in clauses})
                selected_types = st.multiselect("Filter by type", types, default=types)

                st.markdown(f'<div class="section-title">📌 Extracted Clauses</div>', unsafe_allow_html=True)

                for c in clauses:
                    if c.get("type") not in selected_types:
                        continue

                    is_standard = c.get("is_standard", True)
                    badge_color = "#2ecc71" if is_standard else "#f39c12"
                    badge_bg = "rgba(46,204,113,0.1)" if is_standard else "rgba(243,156,18,0.1)"
                    badge_text = "✅ Standard" if is_standard else "⚠️ Non-Standard"

                    with st.expander(f"📌  {c.get('id','')}  |  {c.get('type','')}  —  {c.get('title','')}"):
                        st.markdown(f"""
                        <div style="margin-bottom:0.5rem;">
                            <span style="padding:0.2rem 0.7rem;background:{badge_bg};border:1px solid {badge_color}40;border-radius:20px;font-size:0.75rem;color:{badge_color}">{badge_text}</span>
                            <span style="margin-left:0.7rem;font-size:0.75rem;color:#8892a4">📍 {c.get('page_reference','N/A')}</span>
                        </div>
                        <div style="padding:0.8rem 1rem;background:rgba(255,255,255,0.03);border-left:3px solid rgba(201,168,76,0.4);border-radius:0 6px 6px 0;margin:0.7rem 0;font-size:0.87rem;color:#8892a4;font-style:italic;line-height:1.7;">
                            {c.get('text','—')}
                        </div>
                        <div style="font-size:0.85rem;color:#e8eaf0;margin-bottom:0.5rem">
                            <strong style="color:#8892a4">Significance:</strong> {c.get('significance','—')}
                        </div>
                        """, unsafe_allow_html=True)

                        if not is_standard and c.get("negotiation_notes"):
                            st.markdown(f"""
                            <div style="padding:0.7rem 1rem;background:rgba(243,156,18,0.08);border:1px solid rgba(243,156,18,0.25);border-radius:8px;font-size:0.85rem;">
                                💼 <strong style="color:#f39c12">Negotiation Note:</strong>
                                <span style="color:#e8eaf0"> {c['negotiation_notes']}</span>
                            </div>
                            """, unsafe_allow_html=True)

            except APIError as e:
                st.error(f"❌ Error: {e.message}")
            except Exception as e:
                st.error(f"❌ Unexpected error: {e}")
