"""
Scoring Widgets -- Visual displays for the three-layer scoring system.
Values Score, Courage Builder Score, Business Health Score, MMM Integrated Score.
"""

import streamlit as st
import datetime


def _gauge_html(value: float, max_val: float, label: str, color: str, sublabel: str = "") -> str:
    """Generate a circular gauge HTML."""
    pct = min(value / max_val * 100, 100)
    circumference = 2 * 3.14159 * 45
    dash = circumference * pct / 100
    gap = circumference - dash

    if pct >= 70:
        ring_color = "#2ecc71"
    elif pct >= 50:
        ring_color = "#f1c40f"
    elif pct >= 40:
        ring_color = "#e67e22"
    else:
        ring_color = "#e74c3c"

    display_val = f"{value:.1f}" if max_val <= 10 else f"{value:.0f}"

    return f"""
    <div style="text-align:center; padding:10px;">
        <svg width="120" height="120" viewBox="0 0 100 100">
            <circle cx="50" cy="50" r="45" fill="none" stroke="#2c3e50" stroke-width="8"/>
            <circle cx="50" cy="50" r="45" fill="none" stroke="{ring_color}" stroke-width="8"
                    stroke-dasharray="{dash} {gap}"
                    stroke-linecap="round"
                    transform="rotate(-90 50 50)"/>
            <text x="50" y="45" text-anchor="middle" fill="#ecf0f1"
                  font-size="18" font-weight="700">{display_val}</text>
            <text x="50" y="60" text-anchor="middle" fill="#7f8c8d"
                  font-size="8">/ {max_val}</text>
        </svg>
        <div style="font-size:0.85em; font-weight:600; color:{color}; margin-top:4px;">{label}</div>
        <div style="font-size:0.65em; color:#7f8c8d;">{sublabel}</div>
    </div>
    """


def render_values_score(scores: dict):
    """Render the Framework for Winning 7 Values Score."""
    values = ["Confidence", "Discipline", "Patience", "Gratitude", "Humility", "Perseverance", "Wisdom"]
    avg = sum(scores.get(v, 0) for v in values) / len(values)

    if avg >= 8.0:
        level, level_color = "EXCELLENT", "#2ecc71"
    elif avg >= 6.0:
        level, level_color = "GOOD", "#f1c40f"
    elif avg >= 4.0:
        level, level_color = "WARNING", "#e67e22"
    else:
        level, level_color = "CRITICAL", "#e74c3c"

    st.markdown(
        f"""
        <div style="
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            border-radius: 12px;
            padding: 20px;
            border-left: 4px solid #9b59b6;
        ">
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <div>
                    <div style="font-size:0.75em; color:#7f8c8d; text-transform:uppercase; letter-spacing:1px;">
                        Layer 1: Constitution
                    </div>
                    <div style="font-size:1.1em; font-weight:700; color:#ecf0f1; margin-top:4px;">
                        Framework for Winning
                    </div>
                </div>
                <div style="text-align:right;">
                    <div style="font-size:2em; font-weight:700; color:{level_color};">{avg:.1f}</div>
                    <div style="font-size:0.7em; color:{level_color}; font-weight:600;">{level}</div>
                </div>
            </div>
            <div style="margin-top:16px; display:flex; gap:8px; flex-wrap:wrap;">
        """,
        unsafe_allow_html=True,
    )

    cols = st.columns(7)
    for i, val in enumerate(values):
        score = scores.get(val, 0)
        bar_color = "#2ecc71" if score >= 7 else "#f1c40f" if score >= 5 else "#e74c3c"
        with cols[i]:
            st.markdown(
                f"""
                <div style="text-align:center;">
                    <div style="
                        background:#2c3e50;
                        border-radius:6px;
                        height:60px;
                        position:relative;
                        overflow:hidden;
                    ">
                        <div style="
                            position:absolute;
                            bottom:0;
                            width:100%;
                            height:{score * 10}%;
                            background:{bar_color};
                            border-radius:0 0 6px 6px;
                            transition:height 0.5s;
                        "></div>
                    </div>
                    <div style="font-size:0.6em; color:#bdc3c7; margin-top:4px;">{val[:4]}</div>
                    <div style="font-size:0.75em; font-weight:600; color:#ecf0f1;">{score}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("</div></div>", unsafe_allow_html=True)


def render_courage_score(score: float, traits: dict):
    """Render the Courage Builder Score gauge and trait breakdown."""
    if score >= 70:
        readiness, r_color = "READY", "#2ecc71"
    elif score >= 60:
        readiness, r_color = "CAUTIOUS", "#f1c40f"
    elif score >= 50:
        readiness, r_color = "REVIEW", "#e67e22"
    else:
        readiness, r_color = "WAIT", "#e74c3c"

    st.markdown(
        f"""
        <div style="
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            border-radius: 12px;
            padding: 20px;
            border-left: 4px solid #f1c40f;
        ">
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <div>
                    <div style="font-size:0.75em; color:#7f8c8d; text-transform:uppercase; letter-spacing:1px;">
                        Layer 2: Progression
                    </div>
                    <div style="font-size:1.1em; font-weight:700; color:#ecf0f1; margin-top:4px;">
                        Courage Builder
                    </div>
                </div>
                <div style="text-align:right;">
                    <div style="font-size:2em; font-weight:700; color:{r_color};">{score:.0f}</div>
                    <div style="font-size:0.7em; color:{r_color}; font-weight:600;">{readiness}</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    trait_order = ["Discipline", "Patience", "Confidence", "Courage", "Consistency"]
    cols = st.columns(5)
    for i, trait in enumerate(trait_order):
        val = traits.get(trait, 0)
        with cols[i]:
            pct = min(val, 100)
            bar_color = "#2ecc71" if pct >= 70 else "#f1c40f" if pct >= 50 else "#e74c3c"
            st.markdown(
                f"""
                <div style="text-align:center; padding:8px 4px;">
                    <div style="font-size:0.65em; color:#bdc3c7; margin-bottom:4px;">{trait}</div>
                    <div style="background:#2c3e50; border-radius:4px; height:8px; overflow:hidden;">
                        <div style="width:{pct}%; height:100%; background:{bar_color}; border-radius:4px;"></div>
                    </div>
                    <div style="font-size:0.75em; font-weight:600; color:#ecf0f1; margin-top:4px;">{val:.0f}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


def render_business_health(score: float, steps: dict):
    """Render the Phase 20 Business Health Score."""
    if score >= 0.65:
        status, s_color = "VIABLE", "#2ecc71"
    elif score >= 0.50:
        status, s_color = "BUILDING", "#f1c40f"
    elif score >= 0.35:
        status, s_color = "EARLY", "#e67e22"
    else:
        status, s_color = "PRE-LAUNCH", "#e74c3c"

    st.markdown(
        f"""
        <div style="
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            border-radius: 12px;
            padding: 20px;
            border-left: 4px solid #2ecc71;
        ">
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <div>
                    <div style="font-size:0.75em; color:#7f8c8d; text-transform:uppercase; letter-spacing:1px;">
                        Layer 3: Business
                    </div>
                    <div style="font-size:1.1em; font-weight:700; color:#ecf0f1; margin-top:4px;">
                        Phase 20 Health
                    </div>
                </div>
                <div style="text-align:right;">
                    <div style="font-size:2em; font-weight:700; color:{s_color};">{score:.2f}</div>
                    <div style="font-size:0.7em; color:{s_color}; font-weight:600;">{status}</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    step_names = ["MOAT", "Risk/Reward", "Brand", "ROC", "Gross Profit",
                  "Net Profit", "OCF", "ROE", "FCF", "Health"]
    cols = st.columns(10)
    for i, name in enumerate(step_names):
        val = steps.get(name, 0)
        with cols[i]:
            color = "#2ecc71" if val >= 0.6 else "#f1c40f" if val >= 0.4 else "#e74c3c"
            st.markdown(
                f"""
                <div style="text-align:center; padding:4px 2px;">
                    <div style="font-size:0.5em; color:#bdc3c7;">{name[:5]}</div>
                    <div style="font-size:0.7em; font-weight:700; color:{color};">{val:.1f}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


def render_integrated_score(values_avg: float, courage: float, business: float):
    """Render the MMM Integrated Score -- the master formula."""
    values_norm = values_avg / 10.0
    courage_norm = courage / 100.0
    integrated = values_norm * 0.30 + courage_norm * 0.30 + business * 0.40

    if integrated >= 0.70:
        status, color = "THRIVING", "#2ecc71"
        desc = "All layers aligned -- scale with confidence"
    elif integrated >= 0.55:
        status, color = "HEALTHY", "#f1c40f"
        desc = "Minor gaps -- address in weekly review"
    elif integrated >= 0.40:
        status, color = "STRUGGLING", "#e67e22"
        desc = "Significant gaps -- reduce exposure, diagnose"
    else:
        status, color = "CRITICAL", "#e74c3c"
        desc = "Pause trading -- return to fundamentals"

    st.markdown(
        f"""
        <div style="
            background: linear-gradient(135deg, #0f3460 0%, #16213e 50%, #1a1a2e 100%);
            border-radius: 16px;
            padding: 24px;
            border: 2px solid {color}44;
            text-align: center;
            box-shadow: 0 8px 32px rgba(0,0,0,0.4);
        ">
            <div style="font-size:0.75em; color:#7f8c8d; text-transform:uppercase; letter-spacing:2px;">
                MMM Integrated Score
            </div>
            <div style="font-size:3.5em; font-weight:800; color:{color}; margin:8px 0;">
                {integrated:.2f}
            </div>
            <div style="
                display:inline-block;
                background:{color}22;
                color:{color};
                padding:4px 16px;
                border-radius:20px;
                font-size:0.85em;
                font-weight:700;
            ">{status}</div>
            <div style="font-size:0.75em; color:#bdc3c7; margin-top:12px;">{desc}</div>
            <div style="
                margin-top:16px;
                padding-top:12px;
                border-top:1px solid #2c3e5066;
                display:flex;
                justify-content:center;
                gap:24px;
            ">
                <div>
                    <div style="font-size:0.6em; color:#7f8c8d;">VALUES (30%)</div>
                    <div style="font-size:1em; font-weight:600; color:#9b59b6;">{values_norm:.2f}</div>
                </div>
                <div>
                    <div style="font-size:0.6em; color:#7f8c8d;">COURAGE (30%)</div>
                    <div style="font-size:1em; font-weight:600; color:#f1c40f;">{courage_norm:.2f}</div>
                </div>
                <div>
                    <div style="font-size:0.6em; color:#7f8c8d;">BUSINESS (40%)</div>
                    <div style="font-size:1em; font-weight:600; color:#2ecc71;">{business:.2f}</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    return integrated


def render_trading_readiness(courage_score: float, risk_reward: float):
    """Render the Trading Readiness Matrix."""
    if courage_score >= 70 and risk_reward >= 2.0:
        status, color, action = "READY", "#2ecc71", "Execute with full position"
        icon = "🟢"
    elif courage_score >= 60 and risk_reward >= 1.5:
        status, color, action = "CAUTIOUS", "#f1c40f", "Execute with half position"
        icon = "🟡"
    elif courage_score >= 50:
        status, color, action = "REVIEW", "#e67e22", "Review before deciding"
        icon = "🟠"
    else:
        status, color, action = "WAIT", "#e74c3c", "No trade -- wait for better setup"
        icon = "🔴"

    st.markdown(
        f"""
        <div style="
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            border: 2px solid {color};
            border-radius: 12px;
            padding: 20px;
            text-align: center;
        ">
            <div style="font-size:2em;">{icon}</div>
            <div style="font-size:1.4em; font-weight:800; color:{color}; margin:8px 0;">
                {status}
            </div>
            <div style="font-size:0.8em; color:#bdc3c7;">{action}</div>
            <div style="margin-top:12px; display:flex; justify-content:center; gap:20px;">
                <div>
                    <div style="font-size:0.6em; color:#7f8c8d;">COURAGE</div>
                    <div style="font-size:1em; font-weight:600; color:#ecf0f1;">{courage_score:.0f}</div>
                </div>
                <div>
                    <div style="font-size:0.6em; color:#7f8c8d;">R:R</div>
                    <div style="font-size:1em; font-weight:600; color:#ecf0f1;">{risk_reward:.1f}</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_daily_schedule_indicator():
    """Show current position in the MMM daily cycle."""
    now = datetime.datetime.now()
    hour = now.hour
    minute = now.minute

    if hour < 9:
        phase_name, phase_color, phase_icon = "PRE-MARKET PREP", "#7f8c8d", "🌅"
        progress = 0
    elif hour == 9 and minute < 15:
        phase_name, phase_color, phase_icon = "MONEY DIVISION", "#f1c40f", "💰"
        progress = 25
    elif hour < 15 or (hour == 15 and minute < 30):
        phase_name, phase_color, phase_icon = "MAKING DIVISION", "#2ecc71", "📈"
        progress = 50
    elif hour < 17:
        phase_name, phase_color, phase_icon = "MONK DIVISION", "#9b59b6", "🧘"
        progress = 75
    else:
        phase_name, phase_color, phase_icon = "POST-SESSION", "#34495e", "🌙"
        progress = 100

    st.markdown(
        f"""
        <div style="
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            border-radius: 12px;
            padding: 16px 20px;
            border-left: 4px solid {phase_color};
        ">
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <div>
                    <div style="font-size:0.65em; color:#7f8c8d; text-transform:uppercase;">
                        Daily Cycle
                    </div>
                    <div style="font-size:1em; font-weight:700; color:{phase_color}; margin-top:4px;">
                        {phase_icon} {phase_name}
                    </div>
                </div>
                <div style="font-size:0.8em; color:#bdc3c7;">
                    {now.strftime('%H:%M')}
                </div>
            </div>
            <div style="margin-top:12px; background:#2c3e50; border-radius:4px; height:6px; overflow:hidden;">
                <div style="width:{progress}%; height:100%; background:{phase_color}; border-radius:4px;"></div>
            </div>
            <div style="display:flex; justify-content:space-between; margin-top:6px; font-size:0.55em; color:#7f8c8d;">
                <span>MONEY 09:00</span>
                <span>MAKING 09:15</span>
                <span>MONK 15:30</span>
                <span>END 17:00</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
