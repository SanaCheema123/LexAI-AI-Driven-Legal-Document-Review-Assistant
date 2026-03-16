"""frontend/pages/risks.py — Risk analysis page"""
import streamlit as st
import plotly.express as px
import pandas as pd
from frontend.utils.api_client import api, APIError
from frontend.components.doc_selector import doc_selector

SEVERITY_COLORS = {
    "Critical": "#dc3545",
    "High": "#fd7e14",
    "Medium": "#ffc107",
    "Low": "#28a745",
}


def render():
    st.header("⚠️ Risk Analysis")
    doc_id, doc_name = doc_selector()
    if not doc_id:
        return

    if st.button("🔍 Analyse Risks", type="primary"):
        with st.spinner("Scanning for risks and red flags…"):
            try:
                result = api.analyse_risks(doc_id)
                ra = result.get("risk_analysis", {})

                # Overview
                col1, col2, col3 = st.columns(3)
                risk_level = ra.get("overall_risk_level", "—")
                risk_score = ra.get("risk_score", 0)
                risks = ra.get("risks", [])

                col1.metric("Overall Risk Level", risk_level)
                col2.metric("Risk Score", f"{risk_score}/100")
                col3.metric("Issues Found", len(risks))

                st.info(ra.get("summary", ""))

                # Missing clauses
                missing = ra.get("missing_clauses", [])
                if missing:
                    st.warning(f"**Missing Clauses:** {', '.join(missing)}")

                st.markdown("---")

                # Chart
                if risks:
                    df = pd.DataFrame([{"Severity": r["severity"], "Category": r["category"]} for r in risks])
                    sev_counts = df["Severity"].value_counts().reset_index()
                    sev_counts.columns = ["Severity", "Count"]
                    fig = px.bar(sev_counts, x="Severity", y="Count", color="Severity",
                                 color_discrete_map=SEVERITY_COLORS, title="Risks by Severity")
                    st.plotly_chart(fig, use_container_width=True)

                # Detailed risks
                st.subheader("Detailed Risk Findings")
                for r in risks:
                    sev = r.get("severity", "Low")
                    color = SEVERITY_COLORS.get(sev, "#6c757d")
                    with st.expander(f"[{sev}] {r.get('title', 'Risk')} — {r.get('category', '')}"):
                        st.markdown(f"**Description:** {r.get('description', '—')}")
                        st.markdown(f"**Clause Reference:** `{r.get('clause_reference', 'N/A')}`")
                        st.markdown(f"**Recommendation:** {r.get('recommendation', '—')}")

            except APIError as e:
                st.error(f"Error: {e.message}")
            except Exception as e:
                st.error(f"Unexpected error: {e}")
