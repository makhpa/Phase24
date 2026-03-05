"""
Trading Cockpit -- During-Market Real-Time View
================================================
The MAKING division's live trading screen.
Signal status, readiness matrix, and execution tracking.
"""

import streamlit as st
import datetime


def render_trading_cockpit(phases):
    now = datetime.datetime.now()

    st.markdown(
        f"""
        <div style="
            background: linear-gradient(135deg, #0e1a12 0%, #102c18 50%, #1a1a2e 100%);
            border-radius: 16px;
            padding: 24px 32px;
            margin-bottom: 20px;
            border-left: 4px solid #2ecc71;
        ">
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <div>
                    <div style="font-size:0.75em; color:#2ecc71; text-transform:uppercase; letter-spacing:2px;">
                        📈 MAKING DIVISION -- During Market
                    </div>
                    <div style="font-size:1.6em; font-weight:800; color:#ecf0f1; margin-top:4px;">
                        📊 Trading Cockpit
                    </div>
                    <div style="font-size:0.8em; color:#bdc3c7; margin-top:4px;">
                        Listen, don't predict. Execute the system. Be present.
                    </div>
                </div>
                <div style="text-align:right;">
                    <div style="font-size:2em; font-weight:700; color:#2ecc71;">
                        {now.strftime('%H:%M')}
                    </div>
                    <div style="font-size:0.7em; color:#7f8c8d;">
                        Market {'OPEN' if 9 <= now.hour < 16 else 'CLOSED'}
                    </div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Trading Readiness Matrix ────────────────────────────────────────────
    col1, col2 = st.columns([1, 2])

    with col1:
        from components.scoring_widgets import render_trading_readiness
        render_trading_readiness(
            st.session_state["courage_score"],
            st.session_state["risk_reward_ratio"],
        )

    with col2:
        st.markdown(
            """
            <div style="
                background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
                border-radius: 12px;
                padding: 20px;
            ">
                <div style="font-size:0.75em; color:#7f8c8d; text-transform:uppercase; letter-spacing:1px;">
                    Readiness Matrix Legend
                </div>
                <div style="margin-top:12px;">
                    <div style="display:flex; align-items:center; gap:10px; padding:6px 0;">
                        <span style="color:#2ecc71;">🟢 READY</span>
                        <span style="color:#7f8c8d; font-size:0.8em;">Score ≥ 70, R:R ≥ 2.0 → Full position</span>
                    </div>
                    <div style="display:flex; align-items:center; gap:10px; padding:6px 0;">
                        <span style="color:#f1c40f;">🟡 CAUTIOUS</span>
                        <span style="color:#7f8c8d; font-size:0.8em;">Score ≥ 60, R:R ≥ 1.5 → Half position</span>
                    </div>
                    <div style="display:flex; align-items:center; gap:10px; padding:6px 0;">
                        <span style="color:#e67e22;">🟠 REVIEW</span>
                        <span style="color:#7f8c8d; font-size:0.8em;">Score ≥ 50 → Review before deciding</span>
                    </div>
                    <div style="display:flex; align-items:center; gap:10px; padding:6px 0;">
                        <span style="color:#e74c3c;">🔴 WAIT</span>
                        <span style="color:#7f8c8d; font-size:0.8em;">Score < 50 → No trade, wait</span>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("")

    # ── Trade Log ───────────────────────────────────────────────────────────
    st.markdown(
        '<div class="section-header"><h3>📝 Today\'s Trade Log</h3></div>',
        unsafe_allow_html=True,
    )

    if "trades" not in st.session_state:
        st.session_state["trades"] = []

    with st.expander("➕ Log New Trade", expanded=False):
        tcol1, tcol2, tcol3, tcol4 = st.columns(4)
        with tcol1:
            symbol = st.text_input("Symbol", placeholder="e.g. RELIANCE")
        with tcol2:
            direction = st.selectbox("Direction", ["LONG", "SHORT"])
        with tcol3:
            entry_price = st.number_input("Entry Price", min_value=0.0, step=0.05)
        with tcol4:
            stop_loss = st.number_input("Stop Loss", min_value=0.0, step=0.05)

        tcol5, tcol6, tcol7, tcol8 = st.columns(4)
        with tcol5:
            target = st.number_input("Target", min_value=0.0, step=0.05)
        with tcol6:
            quantity = st.number_input("Quantity", min_value=1, step=1, value=1)
        with tcol7:
            courage = st.slider("Trade Courage Score", 0, 100, 65, key="trade_courage")
        with tcol8:
            legs = st.multiselect(
                "Confirming Legs",
                ["Leg 1: Math", "Leg 2: Economic", "Leg 3: Logical", "Leg 4: Statistical"],
            )

        if st.button("Log Trade", type="primary"):
            if symbol and entry_price > 0:
                rr = abs(target - entry_price) / abs(entry_price - stop_loss) if stop_loss != entry_price else 0
                trade = {
                    "time": datetime.datetime.now().strftime("%H:%M"),
                    "symbol": symbol.upper(),
                    "direction": direction,
                    "entry": entry_price,
                    "stop": stop_loss,
                    "target": target,
                    "qty": quantity,
                    "rr": rr,
                    "courage": courage,
                    "legs": len(legs),
                    "status": "OPEN",
                }
                st.session_state["trades"].append(trade)
                st.success(f"Trade logged: {symbol} {direction} @ {entry_price}")

    if st.session_state["trades"]:
        for i, trade in enumerate(st.session_state["trades"]):
            rr_color = "#2ecc71" if trade["rr"] >= 2.0 else "#f1c40f" if trade["rr"] >= 1.5 else "#e74c3c"
            dir_color = "#2ecc71" if trade["direction"] == "LONG" else "#e74c3c"
            st.markdown(
                f"""
                <div style="
                    background:#16213e;
                    border-radius:8px;
                    padding:12px 16px;
                    margin-bottom:6px;
                    display:flex;
                    justify-content:space-between;
                    align-items:center;
                ">
                    <div>
                        <span style="color:#7f8c8d; font-size:0.75em;">{trade['time']}</span>
                        <span style="color:{dir_color}; font-weight:700; margin-left:8px;">
                            {trade['direction']}
                        </span>
                        <span style="color:#ecf0f1; font-weight:600; margin-left:4px;">
                            {trade['symbol']}
                        </span>
                        <span style="color:#7f8c8d; font-size:0.8em; margin-left:8px;">
                            @ {trade['entry']} | SL: {trade['stop']} | TGT: {trade['target']}
                        </span>
                    </div>
                    <div>
                        <span style="color:{rr_color}; font-weight:600; font-size:0.85em;">
                            R:R {trade['rr']:.1f}
                        </span>
                        <span style="color:#7f8c8d; font-size:0.75em; margin-left:12px;">
                            Courage: {trade['courage']} | Legs: {trade['legs']}/4
                        </span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
    else:
        st.info("No trades logged today. Use the form above to log trades.")

    # ── Signal Pipeline Status ──────────────────────────────────────────────
    st.markdown(
        '<div class="section-header"><h3>🔄 Signal Pipeline -- Live Status</h3></div>',
        unsafe_allow_html=True,
    )

    signal_phases = [p for p in phases if p["category"] in ("data", "signals")]
    cols = st.columns(len(signal_phases))
    for i, phase in enumerate(signal_phases):
        with cols[i]:
            st.markdown(
                f"""
                <div style="
                    background:#16213e;
                    border-radius:8px;
                    padding:12px;
                    text-align:center;
                    border-top:2px solid #2ecc71;
                ">
                    <div style="font-size:1.4em;">{phase['icon']}</div>
                    <div style="font-size:0.65em; color:#bdc3c7; font-weight:600; margin-top:4px;">
                        P{phase['number']}
                    </div>
                    <div style="font-size:0.6em; color:#7f8c8d;">
                        {phase['title'][:12]}
                    </div>
                    <div style="font-size:0.6em; color:#2ecc71; margin-top:4px;">
                        🟢 ACTIVE
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
