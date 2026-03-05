"""
MMM Pillars -- Three-pillar visualization for MONEY, MAKING, MONK divisions.
"""

import streamlit as st


def render_pillar_card(name: str, phases: list, all_phases: list):
    """Render a single pillar card with its associated phases."""
    config = {
        "MONEY": {
            "icon": "💰",
            "title": "MONEY",
            "subtitle": "Discipline",
            "division": "Division 1: Risk Management",
            "window": "Pre-Market (08:45 - 09:15)",
            "color": "#f1c40f",
            "gradient": "linear-gradient(135deg, #1a1a0e 0%, #2c2a10 100%)",
            "role": "Capital preservation, GO/NO-GO gate, risk limits",
        },
        "MAKING": {
            "icon": "📈",
            "title": "MAKING",
            "subtitle": "Listening",
            "division": "Division 2: Trading Operations",
            "window": "During Market (09:15 - 15:30)",
            "color": "#2ecc71",
            "gradient": "linear-gradient(135deg, #0e1a12 0%, #102c18 100%)",
            "role": "Signal execution, presence, listening to price",
        },
        "MONK": {
            "icon": "🧘",
            "title": "MONK",
            "subtitle": "Analysis",
            "division": "Division 3: R&D",
            "window": "Post-Market (15:30 - 17:00)",
            "color": "#9b59b6",
            "gradient": "linear-gradient(135deg, #1a0e1a 0%, #2c102c 100%)",
            "role": "Journaling, analysis, learning, knowledge compounding",
        },
    }

    c = config[name]
    pillar_phases = [p for p in all_phases if p["pillar"] == name or p["pillar"] == "ALL"]
    phase_icons = " ".join(f"P{p['number']}" for p in pillar_phases)

    st.markdown(
        f"""
        <div style="
            background: {c['gradient']};
            border: 1px solid {c['color']}33;
            border-top: 3px solid {c['color']};
            border-radius: 12px;
            padding: 20px;
            min-height: 280px;
        ">
            <div style="text-align:center;">
                <div style="font-size:2em;">{c['icon']}</div>
                <div style="font-size:1.3em; font-weight:800; color:{c['color']}; margin-top:8px;">
                    {c['title']}
                </div>
                <div style="font-size:0.8em; color:#bdc3c7;">({c['subtitle']})</div>
            </div>

            <div style="margin-top:16px;">
                <div style="font-size:0.7em; color:#7f8c8d; text-transform:uppercase; letter-spacing:1px;">
                    {c['division']}
                </div>
                <div style="font-size:0.75em; color:#bdc3c7; margin-top:8px;">
                    {c['role']}
                </div>
            </div>

            <div style="
                margin-top:16px;
                padding-top:12px;
                border-top:1px solid {c['color']}22;
            ">
                <div style="font-size:0.65em; color:#7f8c8d;">WINDOW</div>
                <div style="font-size:0.75em; color:{c['color']}; font-weight:600; margin-top:2px;">
                    {c['window']}
                </div>
            </div>

            <div style="margin-top:12px;">
                <div style="font-size:0.65em; color:#7f8c8d;">PHASES</div>
                <div style="font-size:0.7em; color:#bdc3c7; margin-top:4px;">
                    {phase_icons}
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_three_pillars(phases: list):
    """Render all three MMM pillars side by side."""
    cols = st.columns(3)
    for i, name in enumerate(["MONEY", "MAKING", "MONK"]):
        with cols[i]:
            render_pillar_card(name, [], phases)


def render_pillar_status_bar():
    """Render a compact pillar status bar."""
    pillars = [
        ("💰", "MONEY", "Discipline", "#f1c40f"),
        ("📈", "MAKING", "Listening", "#2ecc71"),
        ("🧘", "MONK", "Analysis", "#9b59b6"),
    ]

    cols = st.columns(3)
    for i, (icon, name, sub, color) in enumerate(pillars):
        with cols[i]:
            st.markdown(
                f"""
                <div style="
                    background:#16213e;
                    border-top:3px solid {color};
                    border-radius:8px;
                    padding:12px;
                    text-align:center;
                ">
                    <span style="font-size:1.2em;">{icon}</span>
                    <span style="font-size:0.9em; font-weight:700; color:{color}; margin-left:6px;">
                        {name}
                    </span>
                    <span style="font-size:0.7em; color:#7f8c8d; margin-left:4px;">
                        {sub}
                    </span>
                </div>
                """,
                unsafe_allow_html=True,
            )
