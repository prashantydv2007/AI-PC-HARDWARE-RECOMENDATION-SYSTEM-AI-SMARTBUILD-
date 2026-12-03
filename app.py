"""
================================================================================
AI SMARTBUILD: GENERATIVE AI PC & LAPTOP RECOMMENDATION SYSTEM
File: app.py (Interactive Streamlit Web Dashboard)
AI Model: Google Gemini 3.8 Flash (`gemini-3.8-flash`) — ZERO CSV Datasets Used
Theme: Clean Executive White / Light Theme (Black & Neutral Slate Accents)
Curriculum:
  - Python Programming (5.0CE202E02H): Units 1 to 6
  - Generative AI & Interactive Decision Support (Google Gemini SDK + Live Chat)
================================================================================
"""

import os
import sys
import streamlit as st
import matplotlib
import matplotlib.pyplot as plt

# Ensure project root is on sys.path (Unit 3: Modules)
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if CURRENT_DIR not in sys.path:
    sys.path.insert(0, CURRENT_DIR)

# 100% CSV-Free Generative AI Engine (Google Gemini 3.8 Flash)
from src.gemini_ai_engine import GeminiHardwareAI, format_inr, GEMINI_MODEL_NAME

# Unit 2: Data Structures for UI Controls
WORKLOAD_OPTIONS = [
    "Gaming & Esports",
    "Machine Learning & AI",
    "Content Creation / Video Editing",
    "Software Development & Coding",
    "Student / Office Productivity"
]
PANEL_OPTIONS = ["Any", "OLED", "AMOLED", "OLED / AMOLED", "Mini-LED", "QLED", "Fast IPS", "IPS", "Liquid Retina", "WVA"]
SRGB_OPTIONS = [
    "0% sRGB (Any)",
    "62.3% sRGB (Standard / 45% NTSC)",
    "100% sRGB (Color Accurate)",
    "100% DCI-P3 (Pro Creator / HDR)"
]
REFRESH_OPTIONS = ["Any", "90Hz+", "120Hz+", "144Hz+", "165Hz+", "240Hz"]
LAP_RES_OPTIONS = ["Any", "FHD (1080p)", "QHD / 2.5K+", "2.8K / 3K / 4K"]
SCREEN_SIZE_OPTIONS = ["Any", "Compact (13\"–14.5\")", "Standard (15.6\")", "Large (16\"+)"]

# Unit 6: Matplotlib Crisp White Theme
matplotlib.rcParams.update({
    "figure.facecolor": "#FFFFFF",
    "axes.facecolor": "#FFFFFF",
    "text.color": "#0F172A",
    "axes.labelcolor": "#334155",
    "xtick.color": "#64748B",
    "ytick.color": "#64748B",
    "axes.edgecolor": "#CBD5E1",
    "grid.color": "#F1F5F9",
})

st.set_page_config(page_title="AI SmartBuild — Gemini 3.8 Flash", page_icon="⚡", layout="wide", initial_sidebar_state="expanded")

# Clean Modern White & Black Theme CSS
st.markdown("""
<style>
    .stApp { background-color: #FFFFFF !important; color: #0F172A !important; }
    section[data-testid="stSidebar"] { background-color: #F8FAFC !important; border-right: 1px solid #E2E8F0 !important; }
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3 { color: #1E293B !important; }
    section[data-testid="stSidebar"] button[kind="primary"] * { color: #FFFFFF !important; }
    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div,
    textarea { background-color: #FFFFFF !important; color: #0F172A !important; border-color: #CBD5E1 !important; }
    .stSelectbox label, .stSlider label, .stRadio label, .stCheckbox label, .stTextArea label, .stTextInput label {
        color: #0F172A !important; font-weight: 600 !important;
    }
    .hw-card { background-color: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 10px; padding: 15px; margin-bottom: 12px; box-shadow: 0 1px 3px rgba(0,0,0,0.05); }
    .hw-card:hover { border-color: #000000; }
    .hw-card h4 { color: #0F172A; font-size: 0.98rem; font-weight: 700; margin: 0 0 6px 0; }
    .hw-spec { font-size: 0.82rem; color: #475569; margin: 2px 0; line-height: 1.45; }
    .hw-why { font-size: 0.8rem; color: #64748B; font-style: italic; margin-top: 6px; padding-top: 6px; border-top: 1px solid #F1F5F9; }
    .hw-price { display: inline-block; background: #F1F5F9; color: #000000; font-weight: 700; font-size: 0.92rem; padding: 3px 10px; border-radius: 5px; border: 1px solid #CBD5E1; margin-top: 8px; }
    .buy-link-btn { display: inline-block; padding: 4px 10px; border-radius: 5px; background: #000000; border: 1px solid #000000; color: #FFFFFF !important; font-size: 0.74rem; font-family: monospace; text-decoration: none; margin-right: 6px; margin-top: 6px; }
    .buy-link-btn:hover { background: #262626; color: #FFFFFF !important; }
    .buy-link-btn-alt { display: inline-block; padding: 4px 10px; border-radius: 5px; background: #F1F5F9; border: 1px solid #CBD5E1; color: #0F172A !important; font-size: 0.74rem; font-family: monospace; text-decoration: none; margin-right: 6px; margin-top: 6px; }
    .buy-link-btn-alt:hover { background: #E2E8F0; color: #000000 !important; }
    .kpi-box { background-color: #F8FAFC; border: 1px solid #E2E8F0; border-radius: 10px; padding: 12px 14px; text-align: center; }
    .kpi-label { font-size: 0.68rem; color: #64748B; text-transform: uppercase; letter-spacing: 0.5px; font-weight: 700; }
    .kpi-value { font-size: 1.15rem; font-weight: 800; color: #000000; margin: 3px 0; }
    .kpi-sub { font-size: 0.7rem; color: #64748B; font-family: monospace; }
    .summary-banner { background-color: #F8FAFC; border: 1px solid #E2E8F0; border-left: 4px solid #000000; border-radius: 8px; padding: 14px 16px; margin-bottom: 14px; }
    .summary-banner * { color: #0F172A !important; }
    .log-line { font-family: monospace; font-size: 0.8rem; color: #334155; padding: 5px 10px; border-left: 2px solid #000000; margin: 4px 0; background: #F8FAFC; }
    .stTabs [data-baseweb="tab"] { color: #64748B !important; font-weight: 600; }
    .stTabs [aria-selected="true"] { color: #000000 !important; border-bottom-color: #000000 !important; font-weight: 700; }
    footer { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

# Session State Initialization
if "ai_engine" not in st.session_state:
    st.session_state.ai_engine = GeminiHardwareAI(project_root=CURRENT_DIR)
if "last_result" not in st.session_state:
    st.session_state.last_result = None
if "chat_messages" not in st.session_state:
    st.session_state.chat_messages = []

ai: GeminiHardwareAI = st.session_state.ai_engine

# ---------------------------------------------------------------------------
# SIDEBAR: STEP 1 (API KEY) & STEP 2 (USER NEEDS)
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown("### ⚡ AI SmartBuild")
    st.caption(f"Live Google Gemini 3.8 Flash (`{GEMINI_MODEL_NAME}`)")

    with st.expander("🔑 Step 1: Gemini API Key Setup", expanded=not ai.has_api_key()):
        api_in = st.text_input("Google Gemini API Key", value=ai.api_key, type="password", placeholder="Paste AIza... key here")
        c_save, c_link = st.columns(2)
        with c_save:
            if st.button("Save & Test", use_container_width=True):
                if len(api_in.strip()) < 15:
                    st.error("Enter a valid key.")
                else:
                    ai.save_api_key(api_in.strip())
                    try:
                        msg = ai.test_connection()
                        st.success(f"Connected: {msg}")
                    except Exception as e:
                        st.error(f"Error: {e}")
        with c_link:
            st.link_button("Get Free Key ↗", "https://aistudio.google.com/apikey", use_container_width=True)

    if ai.has_api_key():
        st.success("● Gemini 3.8 Flash Ready", icon="✅")
    else:
        st.warning("○ Add your free Gemini API key above")

    st.markdown("---")
    st.markdown("**Step 2: Choose Mode & Needs**")
    mode_label = st.radio("Mode", ["🖥️ Build a Custom PC", "💻 Find & Compare Laptops"], label_visibility="collapsed")
    is_pc_mode = mode_label.startswith("🖥️")

    if is_pc_mode:
        budget = st.slider("Budget (₹ INR)", min_value=30000, max_value=350000, value=115000, step=5000)
        st.caption(f"Target: **{format_inr(budget)}**")
        workload = st.selectbox("Primary Workload", WORKLOAD_OPTIONS)
        resolution = st.select_slider("Target Resolution", options=["1080p", "1440p", "4K"], value="1440p")
        c1, c2 = st.columns(2)
        with c1:
            cpu_brand = st.selectbox("CPU Brand", ["Any", "AMD", "Intel"])
        with c2:
            gpu_brand = st.selectbox("GPU Brand", ["Any", "NVIDIA", "AMD", "Intel"])
        st.markdown("**Peripherals (Optional)**")
        inc_mon = st.checkbox("Include Monitor")
        inc_kb = st.checkbox("Include Mechanical Keyboard")
        inc_ms = st.checkbox("Include Gaming Mouse")
    else:
        lap_budget = st.slider("Laptop Budget (₹ INR)", min_value=30000, max_value=300000, value=85000, step=5000)
        st.caption(f"Target: **{format_inr(lap_budget)}**")
        lap_workload = st.selectbox("Usage Requirement", WORKLOAD_OPTIONS)
        lap_brand = st.selectbox("Preferred Brand", ["Any", "Lenovo", "ASUS", "HP", "Acer", "Dell", "Apple", "MSI", "Samsung"])
        lap_panel = st.selectbox("Display Panel Type", PANEL_OPTIONS)
        lap_srgb = st.selectbox("sRGB Percentage / Color Gamut", SRGB_OPTIONS)
        lap_hz = st.selectbox("Minimum Refresh Rate", REFRESH_OPTIONS)
        lap_res = st.selectbox("Display Resolution", LAP_RES_OPTIONS)
        lap_size = st.selectbox("Screen Size", SCREEN_SIZE_OPTIONS)

    custom_notes = st.text_area("💬 Tell AI anything extra (optional)", placeholder="e.g., Quiet cooling, great for Blender & Valorant, or light weight with USB-C charging...", height=75)

    generate_clicked = st.button("✨ Ask Gemini AI to Recommend", type="primary", use_container_width=True)

# ---------------------------------------------------------------------------
# MAIN HEADER
# ---------------------------------------------------------------------------
st.markdown(f"""
<div style="display:flex; align-items:center; justify-content:space-between; padding-bottom:10px; border-bottom:1px solid #E2E8F0; margin-bottom:15px;">
    <div>
        <div style="font-size:1.4rem; font-weight:800; color:#000000;">⚡ AI SmartBuild — Interactive PC & Laptop Advisor</div>
        <div style="font-size:0.78rem; color:#64748B;">100% Generative AI Powered by Google Gemini 3.8 Flash • Zero CSV Limitations • All Prices in ₹ INR</div>
    </div>
    <div style="font-family:monospace; font-size:0.75rem; color:#000000; background:#F1F5F9; padding:5px 10px; border-radius:6px; border:1px solid #CBD5E1; font-weight:bold;">
        {GEMINI_MODEL_NAME}
    </div>
</div>
""", unsafe_allow_html=True)

# Trigger Live Gemini Call
if generate_clicked:
    if not ai.has_api_key():
        st.error("Please enter your free Google Gemini API key in the sidebar (Step 1) first.")
    else:
        with st.spinner("🧠 Asking Google Gemini 3.8 Flash to analyze real Indian-market hardware in ₹ INR..."):
            try:
                if is_pc_mode:
                    res = ai.recommend_pc_build(
                        budget_inr=float(budget), workload=workload, resolution=resolution,
                        cpu_brand=cpu_brand, gpu_brand=gpu_brand,
                        include_monitor=inc_mon, include_keyboard=inc_kb, include_mouse=inc_ms,
                        custom_notes=custom_notes
                    )
                else:
                    res = ai.recommend_laptops(
                        budget_inr=float(lap_budget), workload=lap_workload, brand_pref=lap_brand,
                        panel_type=lap_panel, srgb_pref=lap_srgb, min_refresh_hz=lap_hz,
                        resolution_pref=lap_res, screen_size_pref=lap_size,
                        custom_notes=custom_notes
                    )
                st.session_state.last_result = res
                st.session_state.chat_messages = []
            except Exception as exc:
                st.error(f"Gemini AI Request Failed: {exc}")

# ---------------------------------------------------------------------------
# WELCOME ONBOARDING SCREEN (Before first generation)
# ---------------------------------------------------------------------------
result = st.session_state.last_result
if result is None:
    st.markdown("""
    <div class="summary-banner">
        <div style="font-size:1.1rem; font-weight:700; color:#000000;">Welcome! How AI SmartBuild Works (3 Simple Steps)</div>
        <div style="font-size:0.88rem; color:#475569; margin-top:6px;">
            1. <b>Connect Gemini AI:</b> Paste your free Google AI Studio key in the sidebar (saved automatically).<br>
            2. <b>Describe What You Need:</b> Set your ₹ INR budget, PC or Laptop mode, display sRGB %, or type any custom request.<br>
            3. <b>Explore & Chat Live:</b> Review real-world compatible parts, charts, comparison tables, buy links, and ask Gemini follow-up questions!
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("#### ⚡ Quick One-Click Demo Presets")
    p1, p2, p3 = st.columns(3)
    with p1:
        if st.button("🎮 ₹1,15,000 1440p Gaming PC", use_container_width=True):
            if ai.has_api_key():
                with st.spinner("🧠 Generating 1440p Gaming PC via Gemini 3.8 Flash..."):
                    st.session_state.last_result = ai.recommend_pc_build(115000, "Gaming & Esports", "1440p", custom_notes="High FPS 1440p build with great value")
                    st.session_state.chat_messages = []
                    st.rerun()
            else:
                st.warning("Add your free Gemini API key in the sidebar first!")
    with p2:
        if st.button("🤖 ₹1,80,000 AI / ML Workstation", use_container_width=True):
            if ai.has_api_key():
                with st.spinner("🧠 Generating AI/ML Workstation via Gemini 3.8 Flash..."):
                    st.session_state.last_result = ai.recommend_pc_build(180000, "Machine Learning & AI", "4K", gpu_brand="NVIDIA", custom_notes="Maximize NVIDIA VRAM for PyTorch & LLMs")
                    st.session_state.chat_messages = []
                    st.rerun()
            else:
                st.warning("Add your free Gemini API key in the sidebar first!")
    with p3:
        if st.button("💻 ₹85,000 100% sRGB OLED Laptop", use_container_width=True):
            if ai.has_api_key():
                with st.spinner("🧠 Finding top OLED Laptops via Gemini 3.8 Flash..."):
                    st.session_state.last_result = ai.recommend_laptops(85000, "Software Development & Coding", panel_type="OLED", srgb_pref="100% sRGB (Color Accurate)")
                    st.session_state.chat_messages = []
                    st.rerun()
            else:
                st.warning("Add your free Gemini API key in the sidebar first!")
    st.stop()

# ---------------------------------------------------------------------------
# RESULTS DASHBOARD (PC OR LAPTOP)
# ---------------------------------------------------------------------------
is_pc_res = (result["mode"] == "PC")

# Summary Banner
banner_title = f"✨ {result.get('build_title', 'AI Recommendation')}" if is_pc_res else "✨ Gemini AI Laptop Recommendation"
st.markdown(f"""
<div class="summary-banner">
    <div style="font-size:1.05rem; font-weight:700; color:#000000;">{banner_title}</div>
    <div style="font-size:0.88rem; color:#475569; margin-top:4px;">{result.get('ai_summary', '')}</div>
</div>
""", unsafe_allow_html=True)

# KPI Row
k1, k2, k3, k4 = st.columns(4)
if is_pc_res:
    diff = result["total_cost_inr"] - result["budget_inr"]
    k1.markdown(f'<div class="kpi-box"><div class="kpi-label">Build Total Cost</div><div class="kpi-value">{format_inr(result["total_cost_inr"])}</div><div class="kpi-sub">{"−" if diff <= 0 else "+"} {format_inr(abs(diff))} vs budget</div></div>', unsafe_allow_html=True)
    k2.markdown(f'<div class="kpi-box"><div class="kpi-label">Peak Draw / PSU</div><div class="kpi-value">{result["estimated_wattage_w"]}W / {result["psu_wattage_w"]}W</div><div class="kpi-sub">AI Power Verified</div></div>', unsafe_allow_html=True)
    k3.markdown(f'<div class="kpi-box"><div class="kpi-label">AI Model</div><div class="kpi-value" style="font-size:0.95rem;">Gemini 3.8 Flash</div><div class="kpi-sub">Zero CSV Limits</div></div>', unsafe_allow_html=True)
    k4.markdown(f'<div class="kpi-box"><div class="kpi-label">Components</div><div class="kpi-value">{len(result["components"])} Parts</div><div class="kpi-sub">Socket • RAM • Power ✓</div></div>', unsafe_allow_html=True)
else:
    laps = result["laptops"]
    min_p = min((l.get_price() for l in laps), default=0)
    k1.markdown(f'<div class="kpi-box"><div class="kpi-label">Top AI Picks</div><div class="kpi-value">{len(laps)} Laptops</div><div class="kpi-sub">Real Indian Models</div></div>', unsafe_allow_html=True)
    k2.markdown(f'<div class="kpi-box"><div class="kpi-label">Starting From</div><div class="kpi-value">{format_inr(min_p)}</div><div class="kpi-sub">Within {format_inr(result["budget_inr"])}</div></div>', unsafe_allow_html=True)
    k3.markdown(f'<div class="kpi-box"><div class="kpi-label">AI Model</div><div class="kpi-value" style="font-size:0.95rem;">Gemini 3.8 Flash</div><div class="kpi-sub">Zero CSV Limits</div></div>', unsafe_allow_html=True)
    k4.markdown(f'<div class="kpi-box"><div class="kpi-label">Display Match</div><div class="kpi-value" style="font-size:0.95rem;">Verified ✓</div><div class="kpi-sub">sRGB • Panel • Hz</div></div>', unsafe_allow_html=True)

st.markdown("<div style='height:12px;'></div>", unsafe_allow_html=True)

tab_rec, tab_vis, tab_chat, tab_why = st.tabs([
    "✨ AI Recommendation",
    "📊 Budget Chart & Benchmarks" if is_pc_res else "⚖️ Side-by-Side Comparison",
    "💬 Ask Gemini AI (Live Chat)",
    "🧠 How AI Decided"
])

with tab_rec:
    if is_pc_res:
        c_left, c_right = st.columns(2)
        comps = result["components"]
        mid = (len(comps) + 1) // 2
        for col, subset in [(c_left, comps[:mid]), (c_right, comps[mid:])]:
            with col:
                for comp in subset:
                    st.markdown(f"""<div class="hw-card">
                        <div style="font-size:0.68rem; font-family:monospace; color:#000000; font-weight:bold; text-transform:uppercase;">{comp.category}</div>
                        <h4>{comp.name}</h4>
                        <div class="hw-spec">{comp.specs}</div>
                        <div class="hw-why">💡 {comp.why_chosen}</div>
                        <div class="hw-price">{format_inr(comp.get_price())}</div>
                        <div>
                            <a class="buy-link-btn" href="{comp.buy_link_amazon}" target="_blank">Amazon.in ↗</a>
                            <a class="buy-link-btn-alt" href="{comp.buy_link_flipkart}" target="_blank">Flipkart ↗</a>
                        </div>
                    </div>""", unsafe_allow_html=True)
    else:
        laps = result["laptops"]
        if laps:
            cols = st.columns(len(laps))
            for idx, lap in enumerate(laps):
                with cols[idx]:
                    st.markdown(f"""<div class="hw-card">
                        <div style="font-size:0.68rem; font-family:monospace; color:#000000; font-weight:bold;">{lap.rank_badge.upper()}</div>
                        <h4>{lap.name}</h4>
                        <div class="hw-spec"><b>CPU:</b> {lap.cpu}</div>
                        <div class="hw-spec"><b>GPU:</b> {lap.gpu_and_tgp}</div>
                        <div class="hw-spec"><b>RAM / SSD:</b> {lap.ram} · {lap.storage}</div>
                        <div class="hw-spec"><b>Panel:</b> {lap.display_size} {lap.display_type} · {lap.refresh_rate_hz}</div>
                        <div class="hw-spec"><b>Resolution:</b> {lap.display_resolution}</div>
                        <div class="hw-spec"><b>Color & Brightness:</b> {lap.srgb_percent} ({lap.color_gamut}) · {lap.brightness_nits}</div>
                        <div class="hw-spec"><b>Battery:</b> {lap.battery_wh} ({lap.weight_kg})</div>
                        <div class="hw-why">💡 {lap.why_chosen}</div>
                        <div class="hw-price">{format_inr(lap.get_price())}</div>
                        <div>
                            <a class="buy-link-btn" href="{lap.buy_link_amazon}" target="_blank">Amazon.in ↗</a>
                            <a class="buy-link-btn-alt" href="{lap.buy_link_flipkart}" target="_blank">Flipkart ↗</a>
                        </div>
                    </div>""", unsafe_allow_html=True)

with tab_vis:
    if is_pc_res:
        col_c, col_b = st.columns(2)
        with col_c:
            st.markdown("#### Budget Distribution (Unit 6: Matplotlib)")
            paid = [c for c in result["components"] if c.get_price() > 0][:7]
            fig, ax = plt.subplots(figsize=(5, 4), dpi=100)
            fig.patch.set_facecolor("#FFFFFF")
            ax.set_facecolor("#FFFFFF")
            labels = [c.category.split("(")[0].strip() for c in paid]
            costs = [c.get_price() for c in paid]
            grays = ["#000000", "#262626", "#4B5563", "#6B7280", "#9CA3AF", "#CBD5E1", "#E5E7EB"]
            ax.pie(costs, labels=labels, autopct="%1.1f%%", startangle=140, colors=grays[:len(costs)],
                   textprops={"color": "#0F172A", "fontsize": 8}, wedgeprops={"edgecolor": "#FFFFFF", "linewidth": 1.5})
            ax.axis("equal")
            st.pyplot(fig)
            plt.close(fig)
        with col_b:
            st.markdown("#### AI Performance Ratings (0–100)")
            for domain, sc in result["performance_scores"].items():
                st.write(f"**{domain}:** {sc}/100")
                st.progress(int(sc) / 100)
    else:
        laps = result["laptops"]
        if result.get("winner_verdict"):
            st.info(f"🏆 **AI Winner Verdict:** {result['winner_verdict']}")
        if laps:
            comp_dict = {
                "Specification": [
                    "Price (₹ INR)", "Processor (CPU)", "Graphics (GPU & TGP)", "RAM & Storage",
                    "Panel & Refresh", "Resolution", "Color Accuracy (sRGB / Gamut)",
                    "Brightness", "Battery & Weight", "Key Pros", "Trade-offs / Cons"
                ]
            }
            for l in laps:
                comp_dict[l.name] = [
                    format_inr(l.get_price()), l.cpu, l.gpu_and_tgp, f"{l.ram} / {l.storage}",
                    f"{l.display_size} {l.display_type} · {l.refresh_rate_hz}", l.display_resolution,
                    f"{l.srgb_percent} ({l.color_gamut})", l.brightness_nits,
                    f"{l.battery_wh} | {l.weight_kg}", ", ".join(l.pros), ", ".join(l.cons)
                ]
            st.table(comp_dict)

with tab_chat:
    st.markdown("#### 💬 Live Interactive Q&A with Google Gemini 3.8 Flash")
    q_cols = st.columns(4)
    quick_prompts = [
        "Explain this simply",
        "Make it ₹15,000 cheaper",
        "Check for bottlenecks",
        "Best upgrade to add later?"
    ]
    clicked_quick = None
    for col, qp in zip(q_cols, quick_prompts):
        if col.button(qp, use_container_width=True):
            clicked_quick = qp

    for m in st.session_state.chat_messages:
        with st.chat_message(m["role"]):
            st.markdown(m["content"])

    user_q = st.chat_input("Ask Gemini anything (e.g., 'Swap CPU to Intel', 'Compare battery life')...")
    final_q = clicked_quick or user_q
    if final_q:
        st.session_state.chat_messages.append({"role": "user", "content": final_q})
        with st.spinner("🧠 Gemini 3.8 Flash is replying..."):
            try:
                ans = ai.ask_followup(final_q)
            except Exception as e:
                ans = f"Error calling Gemini: {e}"
        st.session_state.chat_messages.append({"role": "assistant", "content": ans})
        st.rerun()

with tab_why:
    st.markdown(f"#### 🧠 Live AI Reasoning Process (`{result['model_used']}` — Zero CSV Files)")
    for step in result.get("reasoning_steps", []):
        st.markdown(f'<div class="log-line">• {step}</div>', unsafe_allow_html=True)
    if result.get("compatibility_checks"):
        st.markdown("#### ✅ Compatibility Verification Checks")
        for chk in result["compatibility_checks"]:
            st.markdown(f'<div class="log-line">{chk}</div>', unsafe_allow_html=True)
