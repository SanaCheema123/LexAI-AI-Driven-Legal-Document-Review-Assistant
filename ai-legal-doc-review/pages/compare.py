"""frontend/pages/compare.py — Professional comparison page"""
import streamlit as st
from frontend.utils.api_client import api, APIError

SIG_CONFIG = {
    "High":   {"icon": "🔴", "color": "#e74c3c", "bg": "rgba(231,76,60,0.08)",  "border": "rgba(231,76,60,0.25)"},
    "Medium": {"icon": "🟡", "color": "#f39c12", "bg": "rgba(243,156,18,0.08)", "border": "rgba(243,156,18,0.25)"},
    "Low":    {"icon": "🟢", "color": "#2ecc71", "bg": "rgba(46,204,113,0.08)", "border": "rgba(46,204,113,0.25)"},
}


def render():
    st.markdown("""
    <div class="page-header">
        <span class="page-icon">🔍</span>
        <h1>Compare Documents</h1>
        <p class="page-subtitle">AI-powered side-by-side comparison with similarity scoring</p>
    </div>
    """, unsafe_allow_html=True)

    try:
        data = api.list_documents()
        docs = data.get("documents", [])
    except Exception as e:
        st.error(f"❌ Cannot load documents: {e}")
        return

    if len(docs) < 2:
        st.markdown("""
        <div style="padding:2rem;text-align:center;background:rgba(201,168,76,0.04);border:1px dashed rgba(201,168,76,0.2);border-radius:12px;">
            <div style="font-size:2.5rem;margin-bottom:0.8rem">🔍</div>
            <div style="color:#c9a84c;font-weight:600;margin-bottom:0.4rem">Need at least 2 documents</div>
            <div style="color:#8892a4;font-size:0.85rem">Upload a second document to use comparison</div>
        </div>
        """, unsafe_allow_html=True)
        return

    doc_options = {d["filename"]: d["doc_id"] for d in docs}

    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div style="font-size:0.75rem;text-transform:uppercase;letter-spacing:1px;color:#4a9eff;margin-bottom:0.4rem">📄 Document A</div>', unsafe_allow_html=True)
        doc_a_name = st.selectbox("Doc A", list(doc_options.keys()), key="cmp_a", label_visibility="collapsed")
    with col2:
        remaining = [k for k in doc_options if k != doc_a_name]
        st.markdown('<div style="font-size:0.75rem;text-transform:uppercase;letter-spacing:1px;color:#c9a84c;margin-bottom:0.4rem">📄 Document B</div>', unsafe_allow_html=True)
        doc_b_name = st.selectbox("Doc B", remaining, key="cmp_b", label_visibility="collapsed")

    doc_id_a = doc_options[doc_a_name]
    doc_id_b = doc_options[doc_b_name]

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("🤖  Compare Documents", type="primary", use_container_width=True):
        with st.spinner("🔍 Comparing documents with AI analysis..."):
            try:
                result = api.compare_documents(doc_id_a, doc_id_b)
                cmp = result.get("comparison", {})

                score = cmp.get("similarity_score", 0)
                score_color = "#2ecc71" if score >= 70 else "#f39c12" if score >= 40 else "#e74c3c"

                st.markdown(f"""
                <div class="lex-card" style="border-color:rgba(201,168,76,0.3);margin-bottom:1.5rem;">
                    <div style="display:flex;align-items:center;gap:2rem;flex-wrap:wrap;">
                        <div style="text-align:center;">
                            <div style="font-family:'Playfair Display',serif;font-size:3rem;color:{score_color};line-height:1">{score}</div>
                            <div style="font-size:0.72rem;text-transform:uppercase;letter-spacing:1.5px;color:#8892a4">Similarity Score</div>
                        </div>
                        <div style="flex:1;min-width:200px;">
                            <div style="font-size:0.72rem;text-transform:uppercase;letter-spacing:1.5px;color:#8892a4;margin-bottom:0.5rem">Summary</div>
                            <div style="color:#e8eaf0;font-size:0.93rem;line-height:1.7">{cmp.get('summary','—')}</div>
                        </div>
                    </div>
                    <div style="margin-top:1rem;padding:0.8rem 1rem;background:rgba(201,168,76,0.06);border-radius:8px;font-size:0.87rem;">
                        💡 <strong style="color:#c9a84c">Recommendation:</strong>
                        <span style="color:#e8eaf0"> {cmp.get('recommendation','—')}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                # ── Clause coverage ───────────────────────────────────────
                c1, c2, c3 = st.columns(3)
                with c1:
                    only_a = cmp.get("clauses_only_in_a", [])
                    st.markdown(f'<div style="font-size:0.75rem;text-transform:uppercase;letter-spacing:1px;color:#4a9eff;margin-bottom:0.6rem">Only in {doc_a_name[:20]}</div>', unsafe_allow_html=True)
                    for cl in only_a:
                        st.markdown(f'<div style="padding:0.35rem 0.7rem;background:rgba(74,158,255,0.07);border-radius:5px;margin-bottom:0.3rem;font-size:0.82rem;color:#8892a4">• {cl}</div>', unsafe_allow_html=True)
                with c2:
                    shared = cmp.get("shared_clauses", [])
                    st.markdown('<div style="font-size:0.75rem;text-transform:uppercase;letter-spacing:1px;color:#2ecc71;margin-bottom:0.6rem">Shared Clauses</div>', unsafe_allow_html=True)
                    for cl in shared:
                        st.markdown(f'<div style="padding:0.35rem 0.7rem;background:rgba(46,204,113,0.07);border-radius:5px;margin-bottom:0.3rem;font-size:0.82rem;color:#8892a4">✓ {cl}</div>', unsafe_allow_html=True)
                with c3:
                    only_b = cmp.get("clauses_only_in_b", [])
                    st.markdown(f'<div style="font-size:0.75rem;text-transform:uppercase;letter-spacing:1px;color:#c9a84c;margin-bottom:0.6rem">Only in {doc_b_name[:20]}</div>', unsafe_allow_html=True)
                    for cl in only_b:
                        st.markdown(f'<div style="padding:0.35rem 0.7rem;background:rgba(201,168,76,0.07);border-radius:5px;margin-bottom:0.3rem;font-size:0.82rem;color:#8892a4">• {cl}</div>', unsafe_allow_html=True)

                # ── Key differences ───────────────────────────────────────
                differences = cmp.get("key_differences", [])
                if differences:
                    st.markdown(f'<div class="section-title">⚡ Key Differences ({len(differences)})</div>', unsafe_allow_html=True)
                    for d in differences:
                        sig = d.get("significance", "Low")
                        cfg = SIG_CONFIG.get(sig, SIG_CONFIG["Low"])
                        with st.expander(f"{cfg['icon']}  [{sig}]  {d.get('category','')}"):
                            c1, c2 = st.columns(2)
                            with c1:
                                st.markdown(f'<div style="font-size:0.72rem;text-transform:uppercase;letter-spacing:1px;color:#4a9eff;margin-bottom:0.4rem">📄 {doc_a_name[:25]}</div><div style="color:#e8eaf0;font-size:0.87rem;line-height:1.6">{d.get("doc_a","—")}</div>', unsafe_allow_html=True)
                            with c2:
                                st.markdown(f'<div style="font-size:0.72rem;text-transform:uppercase;letter-spacing:1px;color:#c9a84c;margin-bottom:0.4rem">📄 {doc_b_name[:25]}</div><div style="color:#e8eaf0;font-size:0.87rem;line-height:1.6">{d.get("doc_b","—")}</div>', unsafe_allow_html=True)
                            if d.get("notes"):
                                st.markdown(f'<div style="margin-top:0.7rem;padding:0.6rem 0.9rem;background:{cfg["bg"]};border:1px solid {cfg["border"]};border-radius:6px;font-size:0.83rem;color:#e8eaf0">💡 {d["notes"]}</div>', unsafe_allow_html=True)

            except APIError as e:
                st.error(f"❌ Error: {e.message}")
            except Exception as e:
                st.error(f"❌ Unexpected error: {e}")
