"""
Morning Briefing -- Pre-Market CEO Dashboard
=============================================
The MONEY division's daily startup screen.
Auto-populated checklist, market context, and GO/NO-GO gate.
"""

import streamlit as st
import datetime


def render_morning_briefing(phases):
    now = datetime.datetime.now()

    st.markdown(
        f"""
        <div style="
            background: linear-gradient(135deg, #1a1a0e 0%, #2c2a10 50%, #1a1a2e 100%);
            border-radius: 16px;
            padding: 24px 32px;
            margin-bottom: 20px;
            border-left: 4px solid #f1c40f;
        ">
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <div>
                    <div style="font-size:0.75em; color:#f1c40f; text-transform:uppercase; letter-spacing:2px;">
                        💰 MONEY DIVISION -- Pre-Market
                    </div>
                    <div style="font-size:1.6em; font-weight:800; color:#ecf0f1; margin-top:4px;">
                        🌅 Morning Briefing
                    </div>
                    <div style="font-size:0.8em; color:#bdc3c7; margin-top:4px;">
                        {now.strftime('%A, %B %d, %Y')} | Market opens at 09:15 IST
                    </div>
                </div>
                <div style="text-align:right;">
                    <div style="font-size:2em; font-weight:700; color:#f1c40f;">
                        {now.strftime('%H:%M')}
                    </div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Morning Invocation ──────────────────────────────────────────────────
    with st.expander("🙏 Morning Invocation -- Sacred Ritual", expanded=True):
        st.markdown(
            """
            <div style="
                background:#16213e; border-radius:8px; padding:16px;
                border-left:3px solid #f1c40f; font-style:italic; color:#bdc3c7;
            ">
                <p><strong style="color:#f1c40f;">Hanuman Principle:</strong>
                "Like Hanuman surrendered completely to Rama, surrender completely
                to the system. No questions. No doubts. Just service."</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        mantras = [
            ("PROCESS of FINANCE", "I compound wealth through patience, not through haste.", "#3498db"),
            ("Believe in the Journey", "I am here now. This trade. This moment. Nothing else.", "#2ecc71"),
            ("ITHACA", "I serve the system with integrity. The system serves me with edge.", "#9b59b6"),
            ("Don't Get Mad, Get Even", "This loss is data. I will extract the lesson and get better.", "#e67e22"),
            ("Fortune Favors the Brave", "I have the courage to execute because I have the discipline to prepare.", "#e74c3c"),
        ]

        for principle, mantra, color in mantras:
            st.markdown(
                f"""
                <div style="display:flex; align-items:center; gap:12px; padding:6px 0;">
                    <span style="color:{color}; font-weight:600; font-size:0.8em; min-width:180px;">
                        {principle}
                    </span>
                    <span style="color:#bdc3c7; font-size:0.8em; font-style:italic;">
                        "{mantra}"
                    </span>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # ── Sacred Checklist ────────────────────────────────────────────────────
    st.markdown(
        '<div class="section-header"><h3>✅ Pre-Market Sacred Checklist</h3></div>',
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**MONEY Division (Risk Management)**")
        checks_money = [
            "Morning invocation complete",
            "Review overnight global markets",
            "Check sector rotation (Phase 6)",
            "Set risk limits for the day",
            "Review open positions",
            "Set stop losses for all positions",
            "Calculate position size (Kelly criterion, Phase 10)",
        ]
        money_status = {}
        for check in checks_money:
            money_status[check] = st.checkbox(check, key=f"money_{check}")

    with col2:
        st.markdown("**Signal Pipeline Check**")
        checks_signal = [
            "Phase 0: Data fetched (1-min, 5-min, daily)",
            "Phase 1: Technical indicators calculated (197)",
            "Phase 2: ML predictions generated",
            "Phase 3: Pattern recognition complete",
            "Phase 4: Consolidated signal ready",
            "Phase 6: Sector context updated",
            "Dexter: Overnight research brief reviewed",
        ]
        signal_status = {}
        for check in checks_signal:
            signal_status[check] = st.checkbox(check, key=f"signal_{check}")

    # ── GO / NO-GO Gate ─────────────────────────────────────────────────────
    total_checks = len(money_status) + len(signal_status)
    completed = sum(money_status.values()) + sum(signal_status.values())
    pct = completed / total_checks * 100 if total_checks > 0 else 0

    if pct >= 80:
        gate_status, gate_color, gate_icon = "GO", "#2ecc71", "🟢"
    elif pct >= 60:
        gate_status, gate_color, gate_icon = "CAUTIOUS GO", "#f1c40f", "🟡"
    else:
        gate_status, gate_color, gate_icon = "NO-GO", "#e74c3c", "🔴"

    st.markdown(
        f"""
        <div style="
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            border: 2px solid {gate_color};
            border-radius: 12px;
            padding: 20px;
            text-align: center;
            margin-top: 16px;
        ">
            <div style="font-size:0.75em; color:#7f8c8d; text-transform:uppercase;">
                Pre-Market Gate
            </div>
            <div style="font-size:2em; font-weight:800; color:{gate_color}; margin:8px 0;">
                {gate_icon} {gate_status}
            </div>
            <div style="font-size:0.85em; color:#bdc3c7;">
                {completed}/{total_checks} checks complete ({pct:.0f}%)
            </div>
            <div style="margin-top:12px; background:#2c3e50; border-radius:4px; height:8px; overflow:hidden;">
                <div style="width:{pct}%; height:100%; background:{gate_color}; border-radius:4px;"></div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── 4 Legs of Confidence ────────────────────────────────────────────────
    st.markdown(
        '<div class="section-header"><h3>🦵 4 Legs of Confidence -- Pre-Trade Check</h3></div>',
        unsafe_allow_html=True,
    )

    legs = st.columns(4)
    leg_data = [
        ("Leg 1: Math", "Phase 1 Technical", "📐", "#3498db"),
        ("Leg 2: Economic", "Phase 6 Sector", "💹", "#2ecc71"),
        ("Leg 3: Logical", "Phase 3+4 Pattern", "🧩", "#e67e22"),
        ("Leg 4: Statistical", "Phase 2 ML", "📊", "#9b59b6"),
    ]

    leg_confirms = 0
    for i, (name, source, icon, color) in enumerate(leg_data):
        with legs[i]:
            confirmed = st.checkbox(f"{icon} {name}", key=f"leg_{i}")
            if confirmed:
                leg_confirms += 1
            st.markdown(
                f"""
                <div style="font-size:0.7em; color:#7f8c8d; margin-top:-8px;">
                    Source: {source}
                </div>
                """,
                unsafe_allow_html=True,
            )

    trade_eligible = leg_confirms >= 3
    st.markdown(
        f"""
        <div style="text-align:center; padding:12px; font-size:0.9em;">
            <span style="color:{'#2ecc71' if trade_eligible else '#e74c3c'}; font-weight:700;">
                {leg_confirms}/4 legs confirming {'-- TRADE ELIGIBLE ✅' if trade_eligible else '-- NEED 3+ LEGS ❌'}
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )
