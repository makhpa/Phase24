"""
Phase Cards -- Visual cards for each of the 23 phases.
Renders a grid of phase status cards with icons, metrics, and pillar mapping.
"""

import streamlit as st
from typing import Optional


CATEGORY_COLORS = {
    "data": "#3498db",
    "signals": "#e74c3c",
    "analysis": "#2ecc71",
    "psychology": "#9b59b6",
    "infrastructure": "#f39c12",
    "knowledge": "#1abc9c",
    "business": "#e67e22",
    "platforms": "#34495e",
    "revenue": "#c0392b",
}

PILLAR_COLORS = {
    "MONEY": "#f1c40f",
    "MAKING": "#2ecc71",
    "MONK": "#9b59b6",
    "ALL": "#3498db",
}

STATUS_INDICATORS = {
    "active": ("🟢", "#2ecc71"),
    "building": ("🟡", "#f1c40f"),
    "planned": ("⚪", "#95a5a6"),
    "paused": ("🔴", "#e74c3c"),
}


def render_phase_card(phase: dict, compact: bool = False):
    """Render a single phase card."""
    cat_color = CATEGORY_COLORS.get(phase["category"], "#95a5a6")
    pillar_color = PILLAR_COLORS.get(phase["pillar"], "#3498db")
    status_icon, status_color = STATUS_INDICATORS.get(
        phase["status"], ("⚪", "#95a5a6")
    )

    if compact:
        st.markdown(
            f"""
            <div style="
                background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
                border-left: 4px solid {cat_color};
                border-radius: 8px;
                padding: 12px 14px;
                margin-bottom: 8px;
                transition: transform 0.2s;
            ">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <span style="font-size:1.3em;">{phase['icon']}</span>
                    <span style="font-size:0.7em; color:{status_color};">{status_icon}</span>
                </div>
                <div style="font-size:0.85em; font-weight:700; color:#ecf0f1; margin-top:6px;">
                    P{phase['number']}
                </div>
                <div style="font-size:0.7em; color:#bdc3c7; margin-top:2px;">
                    {phase['title']}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f"""
            <div style="
                background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
                border-left: 4px solid {cat_color};
                border-radius: 10px;
                padding: 16px 18px;
                margin-bottom: 10px;
                box-shadow: 0 4px 15px rgba(0,0,0,0.3);
            ">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <span style="font-size:1.6em;">{phase['icon']}</span>
                    <span style="
                        background:{pillar_color}22;
                        color:{pillar_color};
                        padding:2px 8px;
                        border-radius:12px;
                        font-size:0.65em;
                        font-weight:600;
                    ">{phase['pillar']}</span>
                </div>
                <div style="font-size:1em; font-weight:700; color:#ecf0f1; margin-top:10px;">
                    Phase {phase['number']}: {phase['title']}
                </div>
                <div style="font-size:0.75em; color:#bdc3c7; margin-top:4px;">
                    {phase['subtitle']}
                </div>
                <div style="
                    margin-top:10px;
                    padding-top:8px;
                    border-top:1px solid #2c3e5033;
                    display:flex;
                    justify-content:space-between;
                    align-items:center;
                ">
                    <span style="font-size:0.65em; color:#7f8c8d;">
                        {phase['courage_leg']}
                    </span>
                    <span style="font-size:0.65em; color:{status_color};">
                        {status_icon} {phase['status'].upper()}
                    </span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_phase_grid(
    phases: list,
    columns: int = 4,
    compact: bool = False,
    filter_pillar: Optional[str] = None,
    filter_category: Optional[str] = None,
):
    """Render phases in a responsive grid layout."""
    filtered = phases
    if filter_pillar and filter_pillar != "ALL":
        filtered = [
            p for p in filtered if p["pillar"] == filter_pillar or p["pillar"] == "ALL"
        ]
    if filter_category:
        filtered = [p for p in filtered if p["category"] == filter_category]

    cols = st.columns(columns)
    for i, phase in enumerate(filtered):
        with cols[i % columns]:
            render_phase_card(phase, compact=compact)


def render_phase_overview_strip(phases: list):
    """Render a compact horizontal strip of all phases."""
    cols = st.columns(12)
    for i, phase in enumerate(phases):
        with cols[i % 12]:
            status_icon, status_color = STATUS_INDICATORS.get(
                phase["status"], ("⚪", "#95a5a6")
            )
            st.markdown(
                f"""
                <div style="text-align:center; padding:4px;">
                    <div style="font-size:1.2em;">{phase['icon']}</div>
                    <div style="font-size:0.6em; color:#bdc3c7; font-weight:600;">P{phase['number']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
