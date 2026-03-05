"""
Post-Market Review -- MONK Division Dashboard
==============================================
The MONK division's analysis and journaling screen.
Daily values scoring, journal entry, and knowledge compounding.
"""

import streamlit as st
import datetime


def render_post_market(phases):
    now = datetime.datetime.now()

    st.markdown(
        f"""
        <div style="
            background: linear-gradient(135deg, #1a0e1a 0%, #2c102c 50%, #1a1a2e 100%);
            border-radius: 16px;
            padding: 24px 32px;
            margin-bottom: 20px;
            border-left: 4px solid #9b59b6;
        ">
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <div>
                    <div style="font-size:0.75em; color:#9b59b6; text-transform:uppercase; letter-spacing:2px;">
                        🧘 MONK DIVISION -- Post-Market
                    </div>
                    <div style="font-size:1.6em; font-weight:800; color:#ecf0f1; margin-top:4px;">
                        🧘 Post-Market Review
                    </div>
                    <div style="font-size:0.8em; color:#bdc3c7; margin-top:4px;">
                        Every trade teaches. Every analysis improves. The Monk never stops learning.
                    </div>
                </div>
                <div style="text-align:right;">
                    <div style="font-size:2em; font-weight:700; color:#9b59b6;">
                        {now.strftime('%H:%M')}
                    </div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Daily Values Score ──────────────────────────────────────────────────
    st.markdown(
        '<div class="section-header"><h3>🟣 Daily Values Score -- Framework for Winning</h3></div>',
        unsafe_allow_html=True,
    )

    from components.scoring_widgets import render_values_score
    render_values_score(st.session_state["values_scores"])

    st.markdown("")

    # ── Daily Journal ───────────────────────────────────────────────────────
    st.markdown(
        '<div class="section-header"><h3>📓 Daily Trading Journal</h3></div>',
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Market Summary**")
        market_mood = st.selectbox(
            "Market Mood", ["Bullish", "Bearish", "Sideways", "Volatile", "Calm"],
        )
        nifty_change = st.number_input("Nifty Change (%)", step=0.01, format="%.2f")
        sector_leaders = st.text_input("Sector Leaders", placeholder="e.g. IT, Banking")
        sector_laggards = st.text_input("Sector Laggards", placeholder="e.g. Pharma, Auto")

    with col2:
        st.markdown("**Personal Performance**")
        trades_taken = st.number_input("Trades Taken", min_value=0, step=1)
        wins = st.number_input("Wins", min_value=0, step=1)
        losses = st.number_input("Losses", min_value=0, step=1)
        pnl = st.number_input("Day P&L (₹)", step=100.0, format="%.0f")

    st.markdown("**Reflection**")
    what_worked = st.text_area("What worked today?", height=80, placeholder="System adherence, patience on entry...")
    what_failed = st.text_area("What didn't work?", height=80, placeholder="Exited too early, ignored stop loss...")
    lesson = st.text_area("Key lesson / actionable insight", height=60, placeholder="One thing to improve tomorrow...")

    # ── Principle Review ────────────────────────────────────────────────────
    st.markdown(
        '<div class="section-header"><h3>📜 Which Principles Were Tested Today?</h3></div>',
        unsafe_allow_html=True,
    )

    principles = [
        ("PROCESS of FINANCE", "Did I delay gratification?"),
        ("Believe in the Journey", "Was I present during market hours?"),
        ("ITHACA", "Did I follow the system with integrity?"),
        ("Don't Get Mad, Get Even", "Did I react emotionally to any loss?"),
        ("Fortune Favors the Brave", "Did I have courage to execute valid signals?"),
    ]

    for principle, question in principles:
        col_p, col_q = st.columns([1, 3])
        with col_p:
            st.markdown(f"**{principle}**")
        with col_q:
            st.checkbox(question, key=f"principle_{principle}")

    # ── Courage Builder Daily Score ─────────────────────────────────────────
    st.markdown(
        '<div class="section-header"><h3>🟡 Courage Builder -- Daily Score</h3></div>',
        unsafe_allow_html=True,
    )

    from components.scoring_widgets import render_courage_score
    render_courage_score(
        st.session_state["courage_score"],
        st.session_state["courage_traits"],
    )

    # ── Post-Market Checklist ───────────────────────────────────────────────
    st.markdown(
        '<div class="section-header"><h3>✅ Post-Market Checklist</h3></div>',
        unsafe_allow_html=True,
    )

    post_checks = [
        "Reviewed all trades taken today",
        "Updated trade journal with entries",
        "Scored 7 Framework for Winning values",
        "Calculated daily Courage Builder Score",
        "Identified 1 actionable lesson",
        "Updated watchlist for tomorrow",
        "Reviewed Phase 5 dashboards",
        "Checked Edgewonk analytics (Phase 22)",
    ]

    completed = 0
    for check in post_checks:
        if st.checkbox(check, key=f"post_{check}"):
            completed += 1

    pct = completed / len(post_checks) * 100
    st.progress(pct / 100)
    st.markdown(
        f"<div style='text-align:center; font-size:0.8em; color:#bdc3c7;'>"
        f"{completed}/{len(post_checks)} complete ({pct:.0f}%)</div>",
        unsafe_allow_html=True,
    )
