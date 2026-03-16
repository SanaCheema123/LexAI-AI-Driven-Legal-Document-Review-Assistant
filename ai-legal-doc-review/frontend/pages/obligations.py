"""frontend/pages/obligations.py — Obligations extraction page"""
import streamlit as st
import pandas as pd
from frontend.utils.api_client import api, APIError
from frontend.components.doc_selector import doc_selector


def render():
    st.header("📅 Obligations Tracker")
    doc_id, doc_name = doc_selector()
    if not doc_id:
        return

    if st.button("📋 Extract Obligations", type="primary"):
        with st.spinner("Identifying obligations and deadlines…"):
            try:
                result = api.extract_obligations(doc_id)
                data = result.get("obligations", {})
                obligations = data.get("obligations", [])

                c1, c2 = st.columns(2)
                c1.metric("Total Obligations", data.get("total_count", len(obligations)))
                c2.metric("High Priority", data.get("high_priority_count", 0))

                st.markdown("---")

                if not obligations:
                    st.info("No obligations found.")
                    return

                # Table view
                rows = []
                for o in obligations:
                    rows.append({
                        "ID": o.get("id", ""),
                        "Party": o.get("party", ""),
                        "Obligation": o.get("obligation", "")[:80] + "…",
                        "Deadline": o.get("deadline", "N/A"),
                        "Section": o.get("clause_reference", "—"),
                    })

                df = pd.DataFrame(rows)
                st.dataframe(df, use_container_width=True)

                st.markdown("---")
                st.subheader("Detailed Obligations")

                # Filter by party
                parties = list({o.get("party", "Unknown") for o in obligations})
                selected_party = st.selectbox("Filter by party", ["All"] + sorted(parties))

                for o in obligations:
                    if selected_party != "All" and o.get("party") != selected_party:
                        continue
                    with st.expander(f"{o.get('id')} | {o.get('party', '—')} — {o.get('obligation', '')[:60]}…"):
                        st.markdown(f"**Full Obligation:** {o.get('obligation', '—')}")
                        st.markdown(f"**Deadline:** {o.get('deadline', 'N/A')}")
                        if o.get("condition"):
                            st.markdown(f"**Condition:** {o.get('condition')}")
                        if o.get("consequence_of_breach"):
                            st.warning(f"**Breach Consequence:** {o.get('consequence_of_breach')}")
                        st.caption(f"Section: {o.get('clause_reference', 'N/A')}")

            except APIError as e:
                st.error(f"Error: {e.message}")
            except Exception as e:
                st.error(f"Unexpected error: {e}")
