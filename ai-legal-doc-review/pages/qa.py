"""frontend/pages/qa.py — Professional Q&A page"""
import streamlit as st
from frontend.utils.api_client import api, APIError
from frontend.components.doc_selector import doc_selector

EXAMPLE_QUESTIONS = [
    "What are the payment terms?",
    "What are the termination conditions?",
    "Who is responsible for indemnification?",
    "What is the liability cap?",
    "What happens in case of breach?",
    "Is there a non-compete clause?",
    "What is the governing law?",
    "What are the confidentiality obligations?",
    "What is the notice period?",
    "Who owns the intellectual property?",
]


def render():
    st.markdown("""
    <div class="page-header">
        <span class="page-icon">❓</span>
        <h1>Document Q&A</h1>
        <p class="page-subtitle">Ask any question and get AI-powered answers grounded in the document</p>
    </div>
    """, unsafe_allow_html=True)

    doc_id, doc_name = doc_selector()
    if not doc_id:
        return

    # ── Example questions ─────────────────────────────────────────────────
    st.markdown('<div style="font-size:0.75rem;text-transform:uppercase;letter-spacing:1.5px;color:#8892a4;margin-bottom:0.7rem">💡 Quick Questions</div>', unsafe_allow_html=True)

    cols = st.columns(5)
    for i, q in enumerate(EXAMPLE_QUESTIONS):
        with cols[i % 5]:
            if st.button(q[:28] + "…" if len(q) > 28 else q, key=f"eq_{i}", use_container_width=True):
                st.session_state["qa_question"] = q

    st.markdown("<br>", unsafe_allow_html=True)

    question = st.text_area(
        "YOUR QUESTION",
        value=st.session_state.get("qa_question", ""),
        placeholder="e.g. What are the payment terms and late payment penalties?",
        height=90,
    )

    if st.button("🤖  Ask AI", type="primary", use_container_width=True) and question.strip():
        with st.spinner("🔍 Searching document and generating answer..."):
            try:
                result = api.ask_question(doc_id, question.strip())
                ans = result.get("answer", {})
                confidence = ans.get("confidence", "—")

                conf_config = {
                    "High":   {"color": "#2ecc71", "bg": "rgba(46,204,113,0.1)",  "border": "rgba(46,204,113,0.3)",  "icon": "🟢"},
                    "Medium": {"color": "#f39c12", "bg": "rgba(243,156,18,0.1)",  "border": "rgba(243,156,18,0.3)",  "icon": "🟡"},
                    "Low":    {"color": "#e74c3c", "bg": "rgba(231,76,60,0.1)",   "border": "rgba(231,76,60,0.3)",   "icon": "🔴"},
                }
                cfg = conf_config.get(confidence, conf_config["Medium"])

                st.markdown(f"""
                <div class="lex-card" style="border-color:rgba(201,168,76,0.3);margin-bottom:1rem;">
                    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:0.8rem;">
                        <div style="font-size:0.75rem;text-transform:uppercase;letter-spacing:1.5px;color:#c9a84c">💬 Answer</div>
                        <div style="padding:0.2rem 0.7rem;background:{cfg['bg']};border:1px solid {cfg['border']};border-radius:20px;font-size:0.75rem;color:{cfg['color']}">
                            {cfg['icon']} {confidence} Confidence
                        </div>
                    </div>
                    <div style="color:#e8eaf0;font-size:0.97rem;line-height:1.8">{ans.get('answer','—')}</div>
                </div>
                """, unsafe_allow_html=True)

                if ans.get("caveats"):
                    st.markdown(f"""
                    <div style="padding:0.8rem 1rem;background:rgba(243,156,18,0.07);border:1px solid rgba(243,156,18,0.2);border-radius:8px;margin-bottom:1rem;font-size:0.85rem;color:#f39c12;">
                        ⚠️ <strong>Caveat:</strong> <span style="color:#8892a4">{ans['caveats']}</span>
                    </div>
                    """, unsafe_allow_html=True)

                if ans.get("source_references"):
                    with st.expander("📎 Source References from Document"):
                        for ref in ans["source_references"]:
                            st.markdown(f"""
                            <div style="padding:0.6rem 1rem;background:rgba(74,158,255,0.06);border-left:3px solid #4a9eff;border-radius:0 6px 6px 0;margin-bottom:0.5rem;font-size:0.85rem;color:#8892a4;font-style:italic;">
                                "{ref}"
                            </div>
                            """, unsafe_allow_html=True)

                if ans.get("related_topics"):
                    st.markdown('<div style="font-size:0.75rem;text-transform:uppercase;letter-spacing:1px;color:#8892a4;margin-top:1rem;margin-bottom:0.5rem">🔗 Related Topics</div>', unsafe_allow_html=True)
                    topics_html = " ".join(f'<span style="display:inline-block;padding:0.25rem 0.7rem;background:rgba(201,168,76,0.1);border:1px solid rgba(201,168,76,0.2);border-radius:20px;font-size:0.78rem;color:#c9a84c;margin:0.2rem">{t}</span>' for t in ans["related_topics"])
                    st.markdown(topics_html, unsafe_allow_html=True)

            except APIError as e:
                st.error(f"❌ Error: {e.message}")
            except Exception as e:
                st.error(f"❌ Unexpected error: {e}")
