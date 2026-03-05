"""
Board Meeting -- CEO Weekly/Monthly Strategic Review
=====================================================
The CEO's periodic board meeting dashboard.
Business health, P&L summary, growth assessment, and strategic decisions.
"""

import streamlit as st
import datetime


def render_board_meeting(phases):
    now = datetime.datetime.now()

    st.markdown(
        f"""
        <div style="
            background: linear-gradient(135deg, #0f3460 0%, #16213e 50%, #1a1a2e 100%);
            border-radius: 16px;
            padding: 24px 32px;
            margin-bottom: 20px;
            border: 1px solid #3498db33;
        ">
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <div>
                    <div style="font-size:0.75em; color:#3498db; text-transform:uppercase; letter-spacing:2px;">
                        🏢 CEO Board Meeting
                    </div>
                    <div style="font-size:1.6em; font-weight:800; color:#ecf0f1; margin-top:4px;">
                        📋 Strategic Review
                    </div>
                    <div style="font-size:0.8em; color:#bdc3c7; margin-top:4px;">
                        The CEO and the board are the same person.
                    </div>
                </div>
                <div style="text-align:right;">
                    <div style="font-size:0.85em; color:#7f8c8d;">
                        Week {now.isocalendar()[1]} | {now.strftime('%B %Y')}
                    </div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    review_type = st.radio(
        "Review Period",
        ["Weekly Review", "Monthly Review", "Quarterly Review"],
        horizontal=True,
    )

    # ── MMM Integrated Score ────────────────────────────────────────────────
    st.markdown(
        '<div class="section-header"><h3>📊 Business Health Overview</h3></div>',
        unsafe_allow_html=True,
    )

    from components.scoring_widgets import render_integrated_score, render_business_health
    values_avg = sum(st.session_state["values_scores"].values()) / 7
    render_integrated_score(
        values_avg,
        st.session_state["courage_score"],
        st.session_state["business_score"],
    )

    st.markdown("")

    # ── Phase 20: 10-Step Business Evaluation ───────────────────────────────
    st.markdown(
        '<div class="section-header"><h3>🏢 Phase 20: 10-Step Business Evaluation</h3></div>',
        unsafe_allow_html=True,
    )

    render_business_health(
        st.session_state["business_score"],
        st.session_state["business_steps"],
    )

    st.markdown("")

    # ── P&L Summary ─────────────────────────────────────────────────────────
    st.markdown(
        '<div class="section-header"><h3>💰 P&L Summary</h3></div>',
        unsafe_allow_html=True,
    )

    pcol1, pcol2, pcol3, pcol4 = st.columns(4)
    with pcol1:
        st.metric("Trading P&L", "₹0", "0%")
    with pcol2:
        st.metric("YouTube Revenue", "₹0", "Pre-launch")
    with pcol3:
        st.metric("Platform Costs", "-₹0/mo", "")
    with pcol4:
        st.metric("Net Income", "₹0", "0%")

    # ── Growth Roadmap Position ─────────────────────────────────────────────
    st.markdown(
        '<div class="section-header"><h3>🗺️ Growth Roadmap Position</h3></div>',
        unsafe_allow_html=True,
    )

    roadmap_phases = [
        ("Paper Trading", "Mo 1-2", "Discipline", 40, "#e74c3c"),
        ("Small Capital", "Mo 3-4", "Patience", 50, "#e67e22"),
        ("Initial Scaling", "Mo 5-6", "Confidence", 60, "#f1c40f"),
        ("Consolidation", "Mo 7-9", "Courage", 70, "#2ecc71"),
        ("Optimization", "Mo 10-12", "Consistency", 80, "#3498db"),
        ("Diversification", "Year 2+", "ALL", 90, "#9b59b6"),
    ]

    current_phase_idx = st.selectbox(
        "Current Growth Phase",
        range(len(roadmap_phases)),
        format_func=lambda i: f"{roadmap_phases[i][0]} ({roadmap_phases[i][1]})",
    )

    cols = st.columns(6)
    for i, (name, period, trait, target, color) in enumerate(roadmap_phases):
        with cols[i]:
            is_current = i == current_phase_idx
            border = f"2px solid {color}" if is_current else "1px solid #2c3e50"
            opacity = "1" if i <= current_phase_idx else "0.4"
            st.markdown(
                f"""
                <div style="
                    background:#16213e;
                    border:{border};
                    border-radius:8px;
                    padding:12px;
                    text-align:center;
                    opacity:{opacity};
                ">
                    <div style="font-size:0.65em; color:{color}; font-weight:600;">{period}</div>
                    <div style="font-size:0.75em; color:#ecf0f1; font-weight:700; margin-top:4px;">{name}</div>
                    <div style="font-size:0.6em; color:#7f8c8d; margin-top:4px;">Build: {trait}</div>
                    <div style="font-size:0.6em; color:#7f8c8d;">Target: {target}+</div>
                    {'<div style="font-size:0.7em; color:' + color + '; margin-top:4px;">◆ CURRENT</div>' if is_current else ''}
                </div>
                """,
                unsafe_allow_html=True,
            )

    # ── Strategic Agenda ────────────────────────────────────────────────────
    st.markdown(
        '<div class="section-header"><h3>📋 Board Agenda Items</h3></div>',
        unsafe_allow_html=True,
    )

    agenda = st.text_area(
        "Board Agenda",
        height=120,
        placeholder="1. Review weekly P&L and win rate\n2. Courage Builder trend analysis\n3. Platform ROI assessment\n4. Content P/E review (Phase 23)\n5. Growth phase readiness check",
    )

    decisions = st.text_area(
        "Board Decisions",
        height=100,
        placeholder="Document key decisions from this review...",
    )

    action_items = st.text_area(
        "Action Items for Next Period",
        height=100,
        placeholder="1. Increase position size if Courage Score > 70 for 5 consecutive days\n2. Launch first YouTube video\n3. ...",
    )
