"""
Phase Explorer -- Deep Dive Into Any Phase
==========================================
Explore individual phases, their connections, and status.
"""

import streamlit as st


def render_phase_explorer(phases):
    st.markdown(
        """
        <div style="
            background: linear-gradient(135deg, #0f3460 0%, #16213e 50%, #1a1a2e 100%);
            border-radius: 16px;
            padding: 24px 32px;
            margin-bottom: 20px;
            border: 1px solid #1a2a4a;
        ">
            <div style="font-size:0.75em; color:#3498db; text-transform:uppercase; letter-spacing:2px;">
                System Explorer
            </div>
            <div style="font-size:1.6em; font-weight:800; color:#ecf0f1; margin-top:4px;">
                🔍 Phase Explorer
            </div>
            <div style="font-size:0.8em; color:#bdc3c7; margin-top:4px;">
                Deep dive into any of the 24 phases. Inspect connections, status, and metrics.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Phase Selection ─────────────────────────────────────────────────────
    selected_idx = st.selectbox(
        "Select Phase",
        range(len(phases)),
        format_func=lambda i: f"Phase {phases[i]['number']}: {phases[i]['title']} {phases[i]['icon']}",
    )

    phase = phases[selected_idx]

    from components.phase_cards import CATEGORY_COLORS, PILLAR_COLORS
    cat_color = CATEGORY_COLORS.get(phase["category"], "#95a5a6")
    pillar_color = PILLAR_COLORS.get(phase["pillar"], "#3498db")

    # ── Phase Detail Card ───────────────────────────────────────────────────
    st.markdown(
        f"""
        <div style="
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            border-left: 4px solid {cat_color};
            border-radius: 12px;
            padding: 24px;
            margin-bottom: 16px;
        ">
            <div style="display:flex; justify-content:space-between; align-items:flex-start;">
                <div>
                    <div style="font-size:2.5em;">{phase['icon']}</div>
                    <div style="font-size:1.5em; font-weight:800; color:#ecf0f1; margin-top:8px;">
                        Phase {phase['number']}: {phase['title']}
                    </div>
                    <div style="font-size:0.9em; color:#bdc3c7; margin-top:4px;">
                        {phase['subtitle']}
                    </div>
                    <div style="font-size:0.85em; color:#7f8c8d; margin-top:12px; line-height:1.5;">
                        {phase['description']}
                    </div>
                </div>
                <div style="text-align:right;">
                    <div style="
                        background:{pillar_color}22;
                        color:{pillar_color};
                        padding:4px 12px;
                        border-radius:16px;
                        font-size:0.8em;
                        font-weight:600;
                    ">{phase['pillar']}</div>
                    <div style="
                        background:{cat_color}22;
                        color:{cat_color};
                        padding:4px 12px;
                        border-radius:16px;
                        font-size:0.75em;
                        font-weight:600;
                        margin-top:8px;
                    ">{phase['category'].upper()}</div>
                </div>
            </div>
            <div style="
                margin-top:16px;
                padding-top:12px;
                border-top:1px solid #2c3e5044;
                display:flex;
                gap:32px;
            ">
                <div>
                    <div style="font-size:0.65em; color:#7f8c8d; text-transform:uppercase;">Key Metric</div>
                    <div style="font-size:0.85em; color:#ecf0f1; font-weight:600; margin-top:2px;">
                        {phase['key_metric']}
                    </div>
                </div>
                <div>
                    <div style="font-size:0.65em; color:#7f8c8d; text-transform:uppercase;">Courage Leg</div>
                    <div style="font-size:0.85em; color:#ecf0f1; font-weight:600; margin-top:2px;">
                        {phase['courage_leg']}
                    </div>
                </div>
                <div>
                    <div style="font-size:0.65em; color:#7f8c8d; text-transform:uppercase;">Status</div>
                    <div style="font-size:0.85em; color:#2ecc71; font-weight:600; margin-top:2px;">
                        🟢 {phase['status'].upper()}
                    </div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Category Overview ───────────────────────────────────────────────────
    st.markdown(
        '<div class="section-header"><h3>📂 Phases by Category</h3></div>',
        unsafe_allow_html=True,
    )

    categories = {}
    for p in phases:
        cat = p["category"]
        if cat not in categories:
            categories[cat] = []
        categories[cat].append(p)

    for cat, cat_phases in categories.items():
        color = CATEGORY_COLORS.get(cat, "#95a5a6")
        phase_list = " → ".join(f"P{p['number']}" for p in cat_phases)
        st.markdown(
            f"""
            <div style="
                display:flex;
                align-items:center;
                gap:12px;
                padding:8px 12px;
                background:#16213e;
                border-radius:6px;
                margin-bottom:4px;
                border-left:3px solid {color};
            ">
                <span style="font-size:0.8em; font-weight:600; color:{color}; min-width:140px;">
                    {cat.upper()}
                </span>
                <span style="font-size:0.75em; color:#bdc3c7;">
                    {phase_list}
                </span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # ── Full Phase Grid ─────────────────────────────────────────────────────
    st.markdown(
        '<div class="section-header"><h3>🗺️ All Phases Grid</h3></div>',
        unsafe_allow_html=True,
    )

    from components.phase_cards import render_phase_grid
    render_phase_grid(phases, columns=6)
