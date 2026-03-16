"""frontend/pages/clauses.py — Clause extraction page"""
import streamlit as st
import pandas as pd
from frontend.utils.api_client import api, APIError
from frontend.components.doc_selector import doc_selector


def render():
    st.header("📌 Clause Extractor")
    doc_id, doc_name = doc_selector()
    if not doc_id:
        return

    if st.button("🔎 Extract Clauses", type="primary"):
        with st.spinner("Extracting and classifying clauses…"):
            try:
                result = api.extract_clauses(doc_id)
                data = result.get("clauses", {})
                clauses = data.get("clauses", [])

                col1, col2 = st.columns(2)
                col1.metric("Clauses Found", data.get("clause_count", len(clauses)))
                missing = data.get("missing_standard_clauses", [])
                col2.metric("Missing Standard Clauses", len(missing))

                if missing:
                    st.warning(f"**Missing:** {', '.join(missing)}")

                st.markdown("---")

                # Filter by type
                types = list({c.get("type", "Other") for c in clauses})
                types.sort()
                selected_types = st.multiselect("Filter by clause type", types, default=types)

                for c in clauses:
                    if c.get("type") not in selected_types:
                        continue
                    is_standard = c.get("is_standard", True)
                    badge = "✅ Standard" if is_standard else "⚠️ Non-Standard"
                    with st.expander(f"{c.get('id', '')} | {c.get('type', '')} — {c.get('title', '')} {badge}"):
                        st.markdown(f"**Clause Text:**\n> {c.get('text', '—')}")
                        st.markdown(f"**Significance:** {c.get('significance', '—')}")
                        if not is_standard and c.get("negotiation_notes"):
                            st.warning(f"**Negotiation Note:** {c['negotiation_notes']}")
                        st.caption(f"Page Reference: {c.get('page_reference', 'N/A')}")

            except APIError as e:
                st.error(f"Error: {e.message}")
            except Exception as e:
                st.error(f"Unexpected error: {e}")
