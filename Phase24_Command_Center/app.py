"""
Phase 24: THE COMMAND CENTER -- The CEO's Cockpit
=================================================

Unified Streamlit dashboard showing all 23 phases of the
Money Making Monk trading system in one screen.

Run: streamlit run app.py
"""

import streamlit as st
import json
import os
import datetime

st.set_page_config(
    page_title="MMM Command Center",
    page_icon="🎛️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Dark Theme CSS ──────────────────────────────────────────────────────────
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    .stApp {
        background-color: #0a0a1a;
        font-family: 'Inter', sans-serif;
    }
    [data-testid="stSidebar"] {
        background-color: #0d1117;
        border-right: 1px solid #1a1a2e;
    }
    [data-testid="stSidebar"] .stMarkdown h1,
    [data-testid="stSidebar"] .stMarkdown h2,
    [data-testid="stSidebar"] .stMarkdown h3 {
        color: #ecf0f1;
    }
    h1, h2, h3, h4 { color: #ecf0f1 !important; }
    .stMarkdown p { color: #bdc3c7; }
    .stMetric label { color: #7f8c8d !important; }
    .stMetric [data-testid="stMetricValue"] { color: #ecf0f1 !important; }
    div[data-testid="stExpander"] {
        background-color: #16213e;
        border: 1px solid #1a1a2e;
        border-radius: 8px;
    }
    .block-container { padding-top: 1rem; }
    [data-testid="stHorizontalBlock"] { gap: 0.5rem; }

    .header-banner {
        background: linear-gradient(135deg, #0f3460 0%, #16213e 50%, #1a1a2e 100%);
        border-radius: 16px;
        padding: 24px 32px;
        margin-bottom: 20px;
        border: 1px solid #1a2a4a;
        box-shadow: 0 8px 32px rgba(0,0,0,0.3);
    }
    .section-header {
        background: linear-gradient(90deg, #16213e 0%, transparent 100%);
        border-left: 3px solid #3498db;
        padding: 8px 16px;
        border-radius: 0 8px 8px 0;
        margin: 20px 0 12px 0;
    }
    .section-header h3 {
        margin: 0;
        font-size: 1em;
        color: #ecf0f1;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def load_phase_registry():
    """Load phase data from JSON registry."""
    registry_path = os.path.join(os.path.dirname(__file__), "data", "phase_registry.json")
    with open(registry_path, "r", encoding="utf-8") as f:
        return json.load(f)


def load_session_state():
    """Initialize session state with default scoring values."""
    defaults = {
        "values_scores": {
            "Confidence": 7, "Discipline": 8, "Patience": 6,
            "Gratitude": 7, "Humility": 7, "Perseverance": 8, "Wisdom": 6,
        },
        "courage_score": 62,
        "courage_traits": {
            "Discipline": 72, "Patience": 60, "Confidence": 55,
            "Courage": 50, "Consistency": 45,
        },
        "business_score": 0.48,
        "business_steps": {
            "MOAT": 0.55, "Risk/Reward": 0.50, "Brand": 0.40, "ROC": 0.45,
            "Gross Profit": 0.50, "Net Profit": 0.40, "OCF": 0.55,
            "ROE": 0.45, "FCF": 0.50, "Health": 0.50,
        },
        "risk_reward_ratio": 2.0,
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val


def main():
    registry = load_phase_registry()
    phases = registry["phases"]
    load_session_state()

    # ── Sidebar ─────────────────────────────────────────────────────────────
    with st.sidebar:
        st.markdown("## 🎛️ Command Center")
        st.markdown("---")

        view = st.radio(
            "Navigation",
            [
                "🏠 CEO Dashboard",
                "🌅 Morning Briefing",
                "📊 Trading Cockpit",
                "🧘 Post-Market Review",
                "📋 Board Meeting",
                "🔍 Phase Explorer",
                "⚙️ Settings",
            ],
            label_visibility="collapsed",
        )

        st.markdown("---")

        from components.scoring_widgets import render_daily_schedule_indicator
        render_daily_schedule_indicator()

        st.markdown("---")
        st.markdown(
            """
            <div style="text-align:center; padding:8px;">
                <div style="font-size:0.65em; color:#7f8c8d;">MONEY MAKING MONK</div>
                <div style="font-size:0.55em; color:#536878; margin-top:4px;">
                    Phase 24: Command Center v1.0
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # ── Route Views ─────────────────────────────────────────────────────────
    if "CEO Dashboard" in view:
        render_ceo_dashboard(phases)
    elif "Morning Briefing" in view:
        from pages.morning_briefing import render_morning_briefing
        render_morning_briefing(phases)
    elif "Trading Cockpit" in view:
        from pages.trading_cockpit import render_trading_cockpit
        render_trading_cockpit(phases)
    elif "Post-Market" in view:
        from pages.post_market import render_post_market
        render_post_market(phases)
    elif "Board Meeting" in view:
        from pages.board_meeting import render_board_meeting
        render_board_meeting(phases)
    elif "Phase Explorer" in view:
        from pages.phase_explorer import render_phase_explorer
        render_phase_explorer(phases)
    elif "Settings" in view:
        render_settings()


def render_ceo_dashboard(phases):
    """Main CEO Dashboard -- the unified view."""
    # ── Header Banner ───────────────────────────────────────────────────────
    now = datetime.datetime.now()
    st.markdown(
        f"""
        <div class="header-banner">
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <div>
                    <div style="font-size:0.75em; color:#7f8c8d; text-transform:uppercase; letter-spacing:2px;">
                        Phase 24: The Command Center
                    </div>
                    <div style="font-size:1.8em; font-weight:800; color:#ecf0f1; margin-top:4px;">
                        🎛️ CEO's Cockpit
                    </div>
                    <div style="font-size:0.85em; color:#bdc3c7; margin-top:4px;">
                        <em>"Disciplined before, present during, wise after."</em>
                    </div>
                </div>
                <div style="text-align:right;">
                    <div style="font-size:0.7em; color:#7f8c8d;">
                        {now.strftime('%A, %B %d, %Y')}
                    </div>
                    <div style="font-size:1.6em; font-weight:700; color:#ecf0f1;">
                        {now.strftime('%H:%M')}
                    </div>
                    <div style="font-size:0.7em; color:#3498db;">
                        23 Phases Active
                    </div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── MMM Integrated Score (Hero) ─────────────────────────────────────────
    from components.scoring_widgets import (
        render_integrated_score,
        render_trading_readiness,
        render_values_score,
        render_courage_score,
        render_business_health,
    )

    col_score, col_readiness = st.columns([2, 1])
    with col_score:
        values_avg = sum(st.session_state["values_scores"].values()) / 7
        render_integrated_score(
            values_avg,
            st.session_state["courage_score"],
            st.session_state["business_score"],
        )
    with col_readiness:
        render_trading_readiness(
            st.session_state["courage_score"],
            st.session_state["risk_reward_ratio"],
        )

    st.markdown("")

    # ── Three Pillars ───────────────────────────────────────────────────────
    st.markdown(
        '<div class="section-header"><h3>🏛️ Three Pillars -- MMM Operating System</h3></div>',
        unsafe_allow_html=True,
    )
    from components.mmm_pillars import render_three_pillars
    render_three_pillars(phases)

    st.markdown("")

    # ── Three Scoring Layers ────────────────────────────────────────────────
    st.markdown(
        '<div class="section-header"><h3>📊 Three-Layer Scoring System</h3></div>',
        unsafe_allow_html=True,
    )

    tab1, tab2, tab3 = st.tabs([
        "🟣 Layer 1: Values (Constitution)",
        "🟡 Layer 2: Courage (Progression)",
        "🟢 Layer 3: Business (Health)",
    ])

    with tab1:
        render_values_score(st.session_state["values_scores"])
    with tab2:
        render_courage_score(
            st.session_state["courage_score"],
            st.session_state["courage_traits"],
        )
    with tab3:
        render_business_health(
            st.session_state["business_score"],
            st.session_state["business_steps"],
        )

    st.markdown("")

    # ── All 23 Phases Grid ──────────────────────────────────────────────────
    st.markdown(
        '<div class="section-header"><h3>🗺️ All 23 Phases -- System Overview</h3></div>',
        unsafe_allow_html=True,
    )

    filter_col1, filter_col2 = st.columns(2)
    with filter_col1:
        pillar_filter = st.selectbox(
            "Filter by Pillar",
            ["ALL", "MONEY", "MAKING", "MONK"],
            label_visibility="collapsed",
        )
    with filter_col2:
        cat_filter = st.selectbox(
            "Filter by Category",
            ["All Categories"] + list(registry["categories"].keys()),
            label_visibility="collapsed",
        )

    from components.phase_cards import render_phase_grid
    render_phase_grid(
        phases,
        columns=6,
        filter_pillar=pillar_filter if pillar_filter != "ALL" else None,
        filter_category=cat_filter if cat_filter != "All Categories" else None,
    )

    # ── Phase Pipeline Flow ─────────────────────────────────────────────────
    st.markdown(
        '<div class="section-header"><h3>🔄 Phase Pipeline Architecture</h3></div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div style="
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            border-radius: 12px;
            padding: 24px;
            font-family: monospace;
            font-size: 0.75em;
            color: #bdc3c7;
            overflow-x: auto;
        ">
<pre style="color:#bdc3c7; margin:0;">
📡 P0 Data ──→ 📊 P1 Indicators ──→ 🧠 P2 ML ──→ 🕯️ P3 Patterns
                                                          │
                    ┌─────────────────────────────────────┘
                    ▼
              ⚖️ P4 Consolidation ──→ 📈 P5 Dashboards
                    │
        ┌───────────┼───────────┐
        ▼           ▼           ▼
   💰 MONEY    📈 MAKING    🧘 MONK
   Pre-Mkt     During       Post-Mkt
   P1,P6,P10   P2,P3,P4     P5,P7,P8,P9
        │           │           │
        ▼           ▼           ▼
   🏢 P20 Business ←── 🧘‍♂️ P21 MMM ──→ 🔧 P22 Platforms
                              │
                              ▼
                         🎬 P23 YouTube
                              │
                              ▼
                    🎛️ P24 COMMAND CENTER (You Are Here)
</pre>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Footer ──────────────────────────────────────────────────────────────
    st.markdown("")
    st.markdown(
        """
        <div style="text-align:center; padding:20px; color:#536878; font-size:0.7em;">
            <em>"We are Money Making Monks. Disciplined before, present during, wise after."</em><br>
            Phase 24: The Command Center v1.0 | Built with 23 phases of genuine analysis
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_settings():
    """Settings page for adjusting scores and configuration."""
    st.markdown(
        """
        <div class="header-banner">
            <div style="font-size:0.75em; color:#7f8c8d; text-transform:uppercase;">Settings</div>
            <div style="font-size:1.5em; font-weight:700; color:#ecf0f1;">⚙️ Score Configuration</div>
            <div style="font-size:0.8em; color:#bdc3c7;">Adjust your daily scores and parameters</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("### 🟣 Framework for Winning -- 7 Values")
    values = ["Confidence", "Discipline", "Patience", "Gratitude", "Humility", "Perseverance", "Wisdom"]
    cols = st.columns(4)
    for i, val in enumerate(values):
        with cols[i % 4]:
            st.session_state["values_scores"][val] = st.slider(
                val, 0, 10, st.session_state["values_scores"][val], key=f"val_{val}"
            )

    st.markdown("---")
    st.markdown("### 🟡 Courage Builder")
    st.session_state["courage_score"] = st.slider(
        "Overall Courage Score", 0, 100, st.session_state["courage_score"]
    )
    traits = ["Discipline", "Patience", "Confidence", "Courage", "Consistency"]
    cols = st.columns(5)
    for i, trait in enumerate(traits):
        with cols[i]:
            st.session_state["courage_traits"][trait] = st.slider(
                trait, 0, 100, st.session_state["courage_traits"][trait], key=f"trait_{trait}"
            )

    st.markdown("---")
    st.markdown("### 🟢 Business Health (Phase 20)")
    st.session_state["business_score"] = st.slider(
        "Composite Score", 0.0, 1.0, st.session_state["business_score"], 0.01
    )

    st.markdown("---")
    st.markdown("### 📊 Trading Parameters")
    st.session_state["risk_reward_ratio"] = st.slider(
        "Risk/Reward Ratio", 0.5, 5.0, st.session_state["risk_reward_ratio"], 0.1
    )


if __name__ == "__main__":
    main()
