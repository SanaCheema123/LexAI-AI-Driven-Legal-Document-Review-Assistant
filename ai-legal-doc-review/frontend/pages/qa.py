"""frontend/pages/qa.py — Q&A page"""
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
]


def render():
    st.header("❓ Document Q&A")
    doc_id, doc_name = doc_selector()
    if not doc_id:
        return

    st.markdown("Ask any question about the document and get an AI-powered answer.")

    # Example questions
    with st.expander("💡 Example Questions"):
        for q in EXAMPLE_QUESTIONS:
            if st.button(q, key=f"ex_{q[:20]}"):
                st.session_state["qa_question"] = q

    # Question input
    question = st.text_area(
        "Your Question",
        value=st.session_state.get("qa_question", ""),
        placeholder="e.g. What are the payment terms?",
        height=80,
    )

    if st.button("🤖 Ask AI", type="primary") and question.strip():
        with st.spinner("Finding answer…"):
            try:
                result = api.ask_question(doc_id, question.strip())
                ans = result.get("answer", {})

                confidence = ans.get("confidence", "—")
                conf_color = {"High": "🟢", "Medium": "🟡", "Low": "🔴"}.get(confidence, "⚪")

                st.subheader("Answer")
                st.success(ans.get("answer", "No answer returned"))

                col1, col2 = st.columns(2)
                col1.markdown(f"**Confidence:** {conf_color} {confidence}")

                if ans.get("caveats"):
                    st.warning(f"⚠️ **Caveats:** {ans['caveats']}")

                if ans.get("source_references"):
                    with st.expander("📎 Source References"):
                        for ref in ans["source_references"]:
                            st.markdown(f"> {ref}")

                if ans.get("related_topics"):
                    st.markdown("**Related Topics:** " + " · ".join(ans["related_topics"]))

            except APIError as e:
                st.error(f"Error: {e.message}")
            except Exception as e:
                st.error(f"Unexpected error: {e}")
