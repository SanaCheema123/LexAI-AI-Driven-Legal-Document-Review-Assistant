"""frontend/pages/compare.py — Document comparison page"""
import streamlit as st
from frontend.utils.api_client import api, APIError

SEVERITY_EMOJI = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}


def render():
    st.header("🔍 Compare Documents")
    st.caption("Select two documents to compare side-by-side using AI analysis")

    try:
        data = api.list_documents()
        docs = data.get("documents", [])
    except Exception as e:
        st.error(f"Cannot load documents: {e}")
        return

    if len(docs) < 2:
        st.warning("You need at least 2 documents uploaded to use this feature.")
        return

    doc_options = {d["filename"]: d["doc_id"] for d in docs}

    col1, col2 = st.columns(2)
    with col1:
        doc_a_name = st.selectbox("Document A", list(doc_options.keys()), key="cmp_a")
    with col2:
        remaining = [k for k in doc_options if k != doc_a_name]
        doc_b_name = st.selectbox("Document B", remaining, key="cmp_b")

    doc_id_a = doc_options[doc_a_name]
    doc_id_b = doc_options[doc_b_name]

    if st.button("🤖 Compare Documents", type="primary"):
        with st.spinner("Comparing documents…"):
            try:
                result = api.compare_documents(doc_id_a, doc_id_b)
                cmp = result.get("comparison", {})

                st.subheader("Comparison Summary")
                st.info(cmp.get("summary", "—"))

                col1, col2 = st.columns(2)
                col1.metric("Similarity Score", f"{cmp.get('similarity_score', 0)}/100")

                st.markdown(f"**Recommendation:** {cmp.get('recommendation', '—')}")

                st.markdown("---")

                # Key differences table
                differences = cmp.get("key_differences", [])
                if differences:
                    st.subheader(f"Key Differences ({len(differences)})")
                    for d in differences:
                        sig = d.get("significance", "Low")
                        with st.expander(f"{SEVERITY_EMOJI.get(sig, '⚪')} [{sig}] {d.get('category', '')}"):
                            c1, c2 = st.columns(2)
                            with c1:
                                st.markdown(f"**{doc_a_name}**\n\n{d.get('doc_a', '—')}")
                            with c2:
                                st.markdown(f"**{doc_b_name}**\n\n{d.get('doc_b', '—')}")
                            if d.get("notes"):
                                st.info(d["notes"])

                # Unique clauses
                c1, c2, c3 = st.columns(3)
                with c1:
                    st.markdown(f"**Only in {doc_a_name}**")
                    for cl in cmp.get("clauses_only_in_a", []):
                        st.write(f"• {cl}")
                with c2:
                    st.markdown(f"**Only in {doc_b_name}**")
                    for cl in cmp.get("clauses_only_in_b", []):
                        st.write(f"• {cl}")
                with c3:
                    st.markdown("**Shared Clauses**")
                    for cl in cmp.get("shared_clauses", []):
                        st.write(f"• {cl}")

            except APIError as e:
                st.error(f"Error: {e.message}")
            except Exception as e:
                st.error(f"Unexpected error: {e}")
