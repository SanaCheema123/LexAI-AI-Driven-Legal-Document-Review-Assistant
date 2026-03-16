"""frontend/pages/summarise.py — Document summary page"""
import streamlit as st
from frontend.utils.api_client import api, APIError
from frontend.components.doc_selector import doc_selector


def render():
    st.header("📋 Document Summary")
    doc_id, doc_name = doc_selector()
    if not doc_id:
        return

    if st.button("🤖 Generate Summary", type="primary"):
        with st.spinner("Analysing document…"):
            try:
                result = api.summarise(doc_id)
                s = result.get("summary", {})

                st.subheader("Executive Summary")
                st.info(s.get("executive_summary", "—"))

                c1, c2 = st.columns(2)
                with c1:
                    st.markdown("**Document Type**")
                    st.write(s.get("document_type", "—"))
                    st.markdown("**Governing Law**")
                    st.write(s.get("governing_law", "—"))
                    st.markdown("**Term / Duration**")
                    st.write(s.get("term_duration", "—"))

                with c2:
                    st.markdown("**Parties Involved**")
                    for p in s.get("parties_involved", []):
                        st.write(f"• {p}")
                    st.markdown("**Key Dates**")
                    for d in s.get("key_dates", []):
                        st.write(f"• {d.get('label')}: {d.get('date')}")

                st.markdown("---")
                c3, c4 = st.columns(2)
                with c3:
                    st.markdown("**Key Obligations**")
                    for o in s.get("key_obligations", []):
                        st.write(f"• {o}")
                with c4:
                    st.markdown("**Key Rights**")
                    for r in s.get("key_rights", []):
                        st.write(f"• {r}")

            except APIError as e:
                st.error(f"Error: {e.message}")
            except Exception as e:
                st.error(f"Unexpected error: {e}")
