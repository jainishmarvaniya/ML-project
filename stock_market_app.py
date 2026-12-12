import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from utils.styles import GLOBAL_CSS
from utils.data_loader import load_data, get_summary_stats
from utils.api_client import check_health

st.set_page_config(
    page_title="TCS StockVision AI",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(GLOBAL_CSS, unsafe_allow_html=True)

# ── Check backend health (once per session) ───────────────────────────────────
if 'backend_ok' not in st.session_state:
    is_up, health_data, err = check_health()
    st.session_state['backend_ok']   = is_up
    st.session_state['backend_err']  = err
    st.session_state['backend_info'] = health_data

backend_ok  = st.session_state.get('backend_ok', False)
backend_err = st.session_state.get('backend_err', '')

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="sidebar-logo">
        <div style="font-size:2.4rem;margin-bottom:8px;">📈</div>
        <div class="sidebar-logo-title">StockVision AI</div>
        <div class="sidebar-logo-sub">TCS Market Intelligence</div>
    </div>
    """, unsafe_allow_html=True)

    # Backend status pill
    if backend_ok:
        st.markdown("""
        <div style="display:flex;align-items:center;gap:8px;padding:8px 14px;
                    background:rgba(52,211,153,0.12);border:1px solid rgba(52,211,153,0.3);
                    border-radius:10px;margin-bottom:16px;">
            <span style="width:8px;height:8px;background:#34d399;border-radius:50%;
                         display:inline-block;animation:pulse 1.5s infinite;"></span>
            <span style="color:#34d399;font-size:0.8rem;font-weight:600;">FastAPI Backend Online</span>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div style="padding:8px 14px;background:rgba(248,113,113,0.12);
                    border:1px solid rgba(248,113,113,0.3);border-radius:10px;margin-bottom:16px;">
            <div style="color:#f87171;font-size:0.8rem;font-weight:600;">⚠️ Backend Offline</div>
            <div style="color:#475569;font-size:0.68rem;margin-top:3px;">
                Run: uvicorn backend.main:app --reload --port 8000
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        '<p style="color:#475569;font-size:0.72rem;letter-spacing:0.1em;'
        'text-transform:uppercase;font-weight:600;padding:0 8px;margin-bottom:6px;">Navigation</p>',
        unsafe_allow_html=True,
    )

    nav_items = [
        ("🏠 Home",      "pages/1_home.py"),
        ("📊 Dashboard", "pages/2_dashboard.py"),
        ("📈 Analytics", "pages/3_analytics.py"),
        ("📂 Dataset",   "pages/4_dataset.py"),
        ("🔮 Predict",   "pages/5_predict.py"),
        ("ℹ️ About",     "pages/6_about.py"),
    ]
    selection = st.radio(
        "Navigation",
        [item[0] for item in nav_items],
        label_visibility="collapsed",
        key="nav_radio",
    )

    st.markdown("""
    <div style="margin-top:40px;padding:16px;border-top:1px solid rgba(79,142,247,0.15);">
        <div style="display:flex;align-items:center;gap:8px;margin-bottom:6px;">
            <span class="live-dot"></span>
            <span style="color:#34d399;font-size:0.8rem;font-weight:600;">Data</span>
        </div>
        <p style="color:#475569;font-size:0.72rem;margin:0;">NSE: TCS  |  BSE: 532540</p>
        <p style="color:#475569;font-size:0.72rem;margin:3px 0 0;">Aug 2002 – Present</p>
    </div>
    """, unsafe_allow_html=True)

    # Refresh backend button
    if st.button("🔄 Recheck Backend", use_container_width=True, key="recheck_btn"):
        is_up, health_data, err = check_health()
        st.session_state['backend_ok']   = is_up
        st.session_state['backend_err']  = err
        st.session_state['backend_info'] = health_data
        st.rerun()

# ── Load CSV data once into session state ─────────────────────────────────────
if 'df' not in st.session_state or st.session_state.get('df') is None:
    with st.spinner("Loading TCS market data..."):
        df    = load_data()
        stats = get_summary_stats(df)
        st.session_state['df']    = df
        st.session_state['stats'] = stats
else:
    df    = st.session_state['df']
    stats = st.session_state['stats']

# ── Route to page ─────────────────────────────────────────────────────────────
page_map  = {item[0]: item[1] for item in nav_items}
page_file = page_map[selection]
page_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), page_file)

with open(page_path, encoding='utf-8') as f:
    exec(f.read(), {"__file__": page_path, "__name__": "__main__"})
