"""frontend/pages/risks.py — Professional risk analysis page"""
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from frontend.utils.api_client import api, APIError
from frontend.components.doc_selector import doc_selector

SEVERITY_CONFIG = {
    "Critical": {"color": "#e74c3c", "bg": "rgba(231,76,60,0.12)", "border": "rgba(231,76,60,0.35)", "icon": "🔴"},
    "High":     {"color": "#e67e22", "bg": "rgba(230,126,34,0.12)", "border": "rgba(230,126,34,0.35)", "icon": "🟠"},
    "Medium":   {"color": "#f39c12", "bg": "rgba(243,156,18,0.12)", "border": "rgba(243,156,18,0.35)", "icon": "🟡"},
    "Low":      {"color": "#2ecc71", "bg": "rgba(46,204,113,0.12)", "border": "rgba(46,204,113,0.35)", "icon": "🟢"},
}


def render():
    st.markdown("""
    <div class="page-header">
        <span class="page-icon">⚠️</span>
        <h1>Risk Analysis</h1>
        <p class="page-subtitle">AI-powered identification of legal risks, red flags and missing protections</p>
    </div>
    """, unsafe_allow_html=True)

    doc_id, doc_name = doc_selector()
    if not doc_id:
        return

    if st.button("🔍  Analyse Risks", type="primary", use_container_width=True):
        with st.spinner("🤖 Scanning document for risks and red flags..."):
            try:
                result = api.analyse_risks(doc_id)
                ra = result.get("risk_analysis", {})
                risks = ra.get("risks", [])
                risk_level = ra.get("overall_risk_level", "—")
                risk_score = ra.get("risk_score", 0)

                # ── Overview metrics ──────────────────────────────────────
                level_colors = {"Critical": "#e74c3c", "High": "#e67e22", "Medium": "#f39c12", "Low": "#2ecc71"}
                level_color = level_colors.get(risk_level, "#c9a84c")

                st.markdown(f"""
                <div class="metric-grid">
                    <div class="metric-card">
                        <span class="metric-value" style="color:{level_color}">{risk_level}</span>
                        <span class="metric-label">Overall Risk Level</span>
                    </div>
                    <div class="metric-card">
                        <span class="metric-value">{risk_score}/100</span>
                        <span class="metric-label">Risk Score</span>
                    </div>
                    <div class="metric-card">
                        <span class="metric-value">{len(risks)}</span>
                        <span class="metric-label">Issues Found</span>
                    </div>
                    <div class="metric-card">
                        <span class="metric-value">{len(ra.get('missing_clauses', []))}</span>
                        <span class="metric-label">Missing Clauses</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                # ── Summary ───────────────────────────────────────────────
                if ra.get("summary"):
                    st.markdown(f"""
                    <div class="lex-card" style="border-left:3px solid {level_color};">
                        <div style="font-size:0.78rem;text-transform:uppercase;letter-spacing:1.5px;color:#8892a4;margin-bottom:0.6rem">📊 Risk Assessment Summary</div>
                        <div style="color:#e8eaf0;line-height:1.7;font-size:0.93rem">{ra['summary']}</div>
                    </div>
                    """, unsafe_allow_html=True)

                # ── Missing clauses ───────────────────────────────────────
                missing = ra.get("missing_clauses", [])
                if missing:
                    missing_str = " &nbsp;•&nbsp; ".join(f"<code>{c}</code>" for c in missing)
                    st.markdown(f"""
                    <div style="padding:0.9rem 1.2rem;background:rgba(243,156,18,0.08);border:1px solid rgba(243,156,18,0.25);border-radius:8px;margin:1rem 0;font-size:0.85rem;">
                        ⚠️ <strong style="color:#f39c12">Missing Standard Clauses:</strong>
                        <span style="color:#8892a4;margin-left:0.5rem">{missing_str}</span>
                    </div>
                    """, unsafe_allow_html=True)

                # ── Charts ────────────────────────────────────────────────
                if risks:
                    col1, col2 = st.columns(2)

                    with col1:
                        sev_counts = pd.Series([r.get("severity","Low") for r in risks]).value_counts()
                        colors = [SEVERITY_CONFIG.get(s, {}).get("color", "#888") for s in sev_counts.index]
                        fig = go.Figure(data=[go.Bar(
                            x=list(sev_counts.index),
                            y=list(sev_counts.values),
                            marker_color=colors,
                            marker_line_width=0,
                        )])
                        fig.update_layout(
                            title="Risks by Severity",
                            paper_bgcolor="rgba(0,0,0,0)",
                            plot_bgcolor="rgba(0,0,0,0)",
                            font=dict(color="#8892a4", family="DM Sans"),
                            title_font=dict(color="#e8eaf0", size=14),
                            xaxis=dict(gridcolor="rgba(255,255,255,0.05)"),
                            yaxis=dict(gridcolor="rgba(255,255,255,0.05)"),
                            margin=dict(l=10, r=10, t=40, b=10),
                        )
                        st.plotly_chart(fig, use_container_width=True)

                    with col2:
                        cat_counts = pd.Series([r.get("category","Other") for r in risks]).value_counts().head(6)
                        fig2 = go.Figure(data=[go.Pie(
                            labels=list(cat_counts.index),
                            values=list(cat_counts.values),
                            hole=0.55,
                            marker_colors=["#c9a84c","#4a9eff","#e74c3c","#2ecc71","#e67e22","#9b59b6"],
                            textfont=dict(color="#e8eaf0"),
                        )])
                        fig2.update_layout(
                            title="Risks by Category",
                            paper_bgcolor="rgba(0,0,0,0)",
                            font=dict(color="#8892a4", family="DM Sans"),
                            title_font=dict(color="#e8eaf0", size=14),
                            legend=dict(font=dict(color="#8892a4")),
                            margin=dict(l=10, r=10, t=40, b=10),
                        )
                        st.plotly_chart(fig2, use_container_width=True)

                # ── Detailed risks ────────────────────────────────────────
                st.markdown(f'<div class="section-title">🔎 Detailed Findings ({len(risks)})</div>', unsafe_allow_html=True)

                for r in risks:
                    sev = r.get("severity", "Low")
                    cfg = SEVERITY_CONFIG.get(sev, SEVERITY_CONFIG["Low"])
                    with st.expander(f"{cfg['icon']}  [{sev}]  {r.get('title','Risk')}  —  {r.get('category','')}"):
                        st.markdown(f"""
                        <div style="padding:0.5rem 0;">
                            <div style="margin-bottom:0.8rem">
                                <span style="font-size:0.75rem;text-transform:uppercase;letter-spacing:1px;color:#8892a4">Description</span>
                                <div style="color:#e8eaf0;margin-top:0.3rem;line-height:1.6">{r.get('description','—')}</div>
                            </div>
                            <div style="margin-bottom:0.8rem">
                                <span style="font-size:0.75rem;text-transform:uppercase;letter-spacing:1px;color:#8892a4">Clause Reference</span>
                                <div style="margin-top:0.3rem"><code>{r.get('clause_reference','N/A')}</code></div>
                            </div>
                            <div style="padding:0.7rem 1rem;background:{cfg['bg']};border:1px solid {cfg['border']};border-radius:8px;">
                                <span style="font-size:0.75rem;text-transform:uppercase;letter-spacing:1px;color:{cfg['color']}">💡 Recommendation</span>
                                <div style="color:#e8eaf0;margin-top:0.3rem;font-size:0.9rem">{r.get('recommendation','—')}</div>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)

            except APIError as e:
                st.error(f"❌ Error: {e.message}")
            except Exception as e:
                st.error(f"❌ Unexpected error: {e}")
