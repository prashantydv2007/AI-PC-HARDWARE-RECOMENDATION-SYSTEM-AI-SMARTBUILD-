"""
================================================================================
AI SMARTBUILD: GENERATIVE AI PC & LAPTOP RECOMMENDATION SYSTEM
File: desktop_gui.py (Interactive Native Desktop Application)
AI Model: Google Gemini 3.8 Flash (`gemini-3.8-flash`) — ZERO CSV Datasets Used
Theme: Clean Executive White / Light Theme (Black & Neutral Slate Accents)
Curriculum:
  - Python Programming (5.0CE202E02H): Units 1 to 6
  - Generative AI & Interactive Decision Support (Google Gemini SDK + Live Chat)
================================================================================
"""

import os
import sys
import threading
import webbrowser
import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Ensure project root is on sys.path (Unit 3: Modules)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

# 100% CSV-Free Generative AI Engine (Google Gemini 3.8 Flash)
from src.gemini_ai_engine import GeminiHardwareAI, format_inr, GEMINI_MODEL_NAME

# Configure Matplotlib for Crisp White Theme (Unit 6)
matplotlib.rcParams.update({
    "figure.facecolor": "#FFFFFF",
    "axes.facecolor": "#FFFFFF",
    "text.color": "#0F172A",
    "axes.labelcolor": "#334155",
    "xtick.color": "#64748B",
    "ytick.color": "#64748B",
    "axes.edgecolor": "#CBD5E1",
    "grid.color": "#F1F5F9"
})

# ==============================================================================
# UNIT 1 & UNIT 2: CONSTANTS, LISTS & TUPLES FOR INTERACTIVE CONTROLS
# ==============================================================================
APP_TITLE: str = "AI SmartBuild — Google Gemini 3.8 Flash Hardware Advisor"
WORKLOAD_LIST = [
    "Gaming & Esports",
    "Machine Learning & AI",
    "Content Creation / Video Editing",
    "Software Development & Coding",
    "Student / Office Productivity"
]
RESOLUTION_TUPLE = ("1080p", "1440p", "4K")
PANEL_OPTIONS = [
    "Any", "OLED", "AMOLED", "OLED / AMOLED", "Mini-LED",
    "QLED", "Fast IPS", "IPS", "Liquid Retina", "WVA"
]
SRGB_OPTIONS = [
    "0% sRGB (Any)",
    "62.3% sRGB (Standard / 45% NTSC)",
    "100% sRGB (Color Accurate)",
    "100% DCI-P3 (Pro Creator / HDR)"
]
REFRESH_OPTIONS = ["Any", "90Hz+", "120Hz+", "144Hz+", "165Hz+", "240Hz"]
LAP_RES_OPTIONS = ["Any", "FHD (1080p)", "QHD / 2.5K+", "2.8K / 3K / 4K"]
SCREEN_SIZE_OPTIONS = ["Any", "Compact (13\"–14.5\")", "Standard (15.6\")", "Large (16\"+)"]


# ==============================================================================
# UNIT 4 & UNIT 6: INTERACTIVE TKINTER APPLICATION CLASS (WHITE THEME)
# ==============================================================================
class AISmartBuildDesktopApp(tk.Tk):
    """
    User-Friendly Interactive Desktop GUI powered exclusively by Google Gemini 3.8 Flash.
    Theme: Modern White / Light Theme with MRIIRS Navy (#000000) Accents.
    Features:
      - Zero CSV limitations: AI recommends ANY real-world PC part or Indian-market laptop.
      - Non-blocking background threading with clear status indicators.
      - Interactive 3-Step Guided Wizard + Quick Demo Presets.
      - Live Follow-up AI Chat tab to ask Gemini anything about the recommendation.
    """

    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry("1280x820")
        self.minsize(1060, 720)
        self.configure(bg="#F8FAFC")

        self.ai = GeminiHardwareAI(project_root=BASE_DIR)
        self.current_result = None
        self.is_loading = False

        self._configure_styles()
        self._build_ui()
        self._show_welcome_screen()

    def _configure_styles(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TNotebook", background="#F8FAFC", borderwidth=0)
        style.configure(
            "TNotebook.Tab", background="#E2E8F0", foreground="#475569",
            padding=[14, 7], font=("Segoe UI", 9, "bold")
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", "#000000")],
            foreground=[("selected", "#FFFFFF")]
        )
        style.configure(
            "Treeview", background="#FFFFFF", foreground="#0F172A",
            fieldbackground="#FFFFFF", rowheight=28, font=("Segoe UI", 8)
        )
        style.configure(
            "Treeview.Heading", background="#F1F5F9", foreground="#0F172A",
            font=("Segoe UI", 8, "bold")
        )

    def _build_ui(self):
        # ------------------------------------------------------------------
        # TOP HEADER + STEP 1: GEMINI API KEY CONNECTION BAR
        # ------------------------------------------------------------------
        top_bar = tk.Frame(self, bg="#FFFFFF", padx=16, pady=10, highlightbackground="#E2E8F0", highlightthickness=1)
        top_bar.pack(fill="x")

        title_col = tk.Frame(top_bar, bg="#FFFFFF")
        title_col.pack(side="left", fill="x", expand=True)
        tk.Label(
            title_col,
            text="⚡ AI SmartBuild — Interactive PC & Laptop Advisor",
            font=("Segoe UI", 14, "bold"), fg="#000000", bg="#FFFFFF"
        ).pack(anchor="w")
        tk.Label(
            title_col,
            text=f"Powered by Google Gemini 3.8 Flash ({GEMINI_MODEL_NAME}) • 100% Live AI (No CSV Limits) • Prices in ₹ INR",
            font=("Segoe UI", 8), fg="#64748B", bg="#FFFFFF"
        ).pack(anchor="w")

        # API Key inline setup panel (Right side of header)
        api_col = tk.Frame(top_bar, bg="#FFFFFF")
        api_col.pack(side="right")

        self.lbl_api_status = tk.Label(
            api_col,
            text="● Gemini Ready" if self.ai.has_api_key() else "○ API Key Needed",
            font=("Segoe UI", 8, "bold"),
            fg="#16A34A" if self.ai.has_api_key() else "#D97706",
            bg="#FFFFFF"
        )
        self.lbl_api_status.pack(side="left", padx=(0, 8))

        self.var_api_key = tk.StringVar(value=self.ai.api_key)
        self.entry_api = tk.Entry(
            api_col, textvariable=self.var_api_key, show="•", width=24,
            bg="#F8FAFC", fg="#0F172A", insertbackground="#0F172A",
            relief="flat", font=("Consolas", 9),
            highlightbackground="#CBD5E1", highlightthickness=1
        )
        self.entry_api.pack(side="left", padx=(0, 6), ipady=4)

        tk.Button(
            api_col, text="Save & Test", command=self._save_and_test_key,
            bg="#000000", fg="#FFFFFF", font=("Segoe UI", 8, "bold"),
            relief="flat", padx=8, pady=4, cursor="hand2"
        ).pack(side="left", padx=(0, 5))

        tk.Button(
            api_col, text="Get Free Key ↗",
            command=lambda: webbrowser.open("https://aistudio.google.com/apikey"),
            bg="#F1F5F9", fg="#0F172A", font=("Segoe UI", 8, "bold"),
            relief="flat", padx=8, pady=4, cursor="hand2"
        ).pack(side="left")

        # ------------------------------------------------------------------
        # MAIN BODY: LEFT GUIDED WIZARD + RIGHT INTERACTIVE WORKSPACE
        # ------------------------------------------------------------------
        body = tk.Frame(self, bg="#F8FAFC", padx=14, pady=10)
        body.pack(fill="both", expand=True)

        # LEFT SIDEBAR (Scrollable so controls never get cut off)
        left_container = tk.Frame(body, bg="#FFFFFF", width=320, highlightbackground="#E2E8F0", highlightthickness=1)
        left_container.pack(side="left", fill="y", padx=(0, 14))
        left_container.pack_propagate(False)

        side_canvas = tk.Canvas(left_container, bg="#FFFFFF", highlightthickness=0)
        side_scroll = ttk.Scrollbar(left_container, orient="vertical", command=side_canvas.yview)
        self.sidebar = tk.Frame(side_canvas, bg="#FFFFFF", padx=14, pady=12)

        self.sidebar.bind("<Configure>", lambda e: side_canvas.configure(scrollregion=side_canvas.bbox("all")))
        side_canvas.create_window((0, 0), window=self.sidebar, anchor="nw", width=298)
        side_canvas.configure(yscrollcommand=side_scroll.set)
        side_canvas.pack(side="left", fill="both", expand=True)
        side_scroll.pack(side="right", fill="y")

        # STEP 2A: Mode Selector
        tk.Label(self.sidebar, text="STEP 1 — WHAT DO YOU WANT TO FIND?", font=("Segoe UI", 8, "bold"), fg="#64748B", bg="#FFFFFF").pack(anchor="w")
        mode_frame = tk.Frame(self.sidebar, bg="#FFFFFF")
        mode_frame.pack(fill="x", pady=(4, 10))

        self.var_mode = tk.StringVar(value="PC")
        self.btn_mode_pc = tk.Button(
            mode_frame, text="🖥️ Custom PC", command=lambda: self._switch_mode("PC"),
            font=("Segoe UI", 9, "bold"), relief="flat", pady=7, cursor="hand2"
        )
        self.btn_mode_pc.pack(side="left", fill="x", expand=True, padx=(0, 4))

        self.btn_mode_lap = tk.Button(
            mode_frame, text="💻 Laptop Finder", command=lambda: self._switch_mode("LAPTOP"),
            font=("Segoe UI", 9, "bold"), relief="flat", pady=7, cursor="hand2"
        )
        self.btn_mode_lap.pack(side="left", fill="x", expand=True, padx=(4, 0))

        # STEP 2B: Budget Slider
        tk.Label(self.sidebar, text="STEP 2 — YOUR BUDGET (₹ INR)", font=("Segoe UI", 8, "bold"), fg="#64748B", bg="#FFFFFF").pack(anchor="w")
        self.lbl_budget = tk.Label(self.sidebar, text="₹1,15,000", font=("Segoe UI", 16, "bold"), fg="#000000", bg="#FFFFFF")
        self.lbl_budget.pack(anchor="w")

        self.slider_budget = tk.Scale(
            self.sidebar, from_=30000, to=350000, resolution=5000, orient="horizontal",
            bg="#FFFFFF", fg="#0F172A", troughcolor="#E2E8F0", highlightthickness=0, showvalue=False,
            command=lambda v: self.lbl_budget.config(text=format_inr(float(v)))
        )
        self.slider_budget.set(115000)
        self.slider_budget.pack(fill="x", pady=(0, 10))

        # Workload
        tk.Label(self.sidebar, text="PRIMARY PURPOSE / WORKLOAD", font=("Segoe UI", 8, "bold"), fg="#64748B", bg="#FFFFFF").pack(anchor="w")
        self.var_workload = tk.StringVar(value=WORKLOAD_LIST[0])
        ttk.Combobox(self.sidebar, textvariable=self.var_workload, state="readonly", values=WORKLOAD_LIST).pack(fill="x", pady=(2, 10))

        # PC-ONLY CONTROLS
        self.pc_controls = tk.Frame(self.sidebar, bg="#FFFFFF")
        tk.Label(self.pc_controls, text="TARGET RESOLUTION", font=("Segoe UI", 8, "bold"), fg="#64748B", bg="#FFFFFF").pack(anchor="w")
        self.var_resolution = tk.StringVar(value="1440p")
        ttk.Combobox(self.pc_controls, textvariable=self.var_resolution, state="readonly", values=list(RESOLUTION_TUPLE)).pack(fill="x", pady=(2, 8))

        tk.Label(self.pc_controls, text="CPU BRAND", font=("Segoe UI", 8, "bold"), fg="#64748B", bg="#FFFFFF").pack(anchor="w")
        self.var_cpu_brand = tk.StringVar(value="Any")
        ttk.Combobox(self.pc_controls, textvariable=self.var_cpu_brand, state="readonly", values=["Any", "AMD", "Intel"]).pack(fill="x", pady=(2, 8))

        tk.Label(self.pc_controls, text="GPU BRAND", font=("Segoe UI", 8, "bold"), fg="#64748B", bg="#FFFFFF").pack(anchor="w")
        self.var_gpu_brand = tk.StringVar(value="Any")
        ttk.Combobox(self.pc_controls, textvariable=self.var_gpu_brand, state="readonly", values=["Any", "NVIDIA", "AMD", "Intel"]).pack(fill="x", pady=(2, 8))

        tk.Label(self.pc_controls, text="ADD PERIPHERALS (OPTIONAL)", font=("Segoe UI", 8, "bold"), fg="#64748B", bg="#FFFFFF").pack(anchor="w")
        self.var_inc_mon = tk.BooleanVar(value=False)
        self.var_inc_kb = tk.BooleanVar(value=False)
        self.var_inc_mouse = tk.BooleanVar(value=False)
        for text, var in [("Include Monitor", self.var_inc_mon), ("Include Mechanical Keyboard", self.var_inc_kb), ("Include Gaming Mouse", self.var_inc_mouse)]:
            tk.Checkbutton(
                self.pc_controls, text=text, variable=var, bg="#FFFFFF", fg="#0F172A",
                selectcolor="#FFFFFF", activebackground="#FFFFFF", activeforeground="#0F172A"
            ).pack(anchor="w")

        # LAPTOP-ONLY CONTROLS (Full Display + sRGB Options)
        self.lap_controls = tk.Frame(self.sidebar, bg="#FFFFFF")
        for lbl, attr, opts in [
            ("PREFERRED BRAND", "var_lap_brand", ["Any", "Lenovo", "ASUS", "HP", "Acer", "Dell", "Apple", "MSI", "Samsung"]),
            ("DISPLAY PANEL TYPE", "var_lap_panel", PANEL_OPTIONS),
            ("sRGB PERCENTAGE / COLOR GAMUT", "var_lap_srgb", SRGB_OPTIONS),
            ("MINIMUM REFRESH RATE", "var_lap_hz", REFRESH_OPTIONS),
            ("DISPLAY RESOLUTION", "var_lap_res", LAP_RES_OPTIONS),
            ("SCREEN SIZE", "var_lap_size", SCREEN_SIZE_OPTIONS),
        ]:
            tk.Label(self.lap_controls, text=lbl, font=("Segoe UI", 8, "bold"), fg="#64748B", bg="#FFFFFF").pack(anchor="w")
            v = tk.StringVar(value=opts[0])
            setattr(self, attr, v)
            ttk.Combobox(self.lap_controls, textvariable=v, state="readonly", values=opts).pack(fill="x", pady=(2, 6))

        # STEP 2C: Free-text Custom AI Prompt Box
        tk.Label(self.sidebar, text="💬 TELL AI ANYTHING EXTRA (OPTIONAL)", font=("Segoe UI", 8, "bold"), fg="#64748B", bg="#FFFFFF").pack(anchor="w", pady=(8, 2))
        self.txt_custom = tk.Text(
            self.sidebar, height=3, bg="#F8FAFC", fg="#0F172A", insertbackground="#0F172A",
            font=("Segoe UI", 9), relief="flat", wrap="word", padx=6, pady=6,
            highlightbackground="#CBD5E1", highlightthickness=1
        )
        self.txt_custom.pack(fill="x", pady=(0, 10))
        self.txt_custom.insert("1.0", "")

        # Primary CTA Button
        self.btn_generate = tk.Button(
            self.sidebar, text="✨ ASK GEMINI AI TO RECOMMEND",
            command=self._start_ai_recommendation,
            font=("Segoe UI", 10, "bold"), bg="#000000", fg="#FFFFFF",
            activebackground="#262626", pady=10, relief="flat", cursor="hand2"
        )
        self.btn_generate.pack(fill="x", pady=(4, 6))

        # RIGHT WORKSPACE PANEL
        self.right_panel = tk.Frame(body, bg="#F8FAFC")
        self.right_panel.pack(side="right", fill="both", expand=True)

        self._switch_mode("PC", show_welcome=False)

    def _switch_mode(self, mode: str, show_welcome: bool = False):
        self.var_mode.set(mode)
        if mode == "PC":
            self.btn_mode_pc.config(bg="#000000", fg="#FFFFFF")
            self.btn_mode_lap.config(bg="#F1F5F9", fg="#475569")
            self.lap_controls.pack_forget()
            self.pc_controls.pack(fill="x", before=self.txt_custom.master.winfo_children()[-3])
        else:
            self.btn_mode_lap.config(bg="#000000", fg="#FFFFFF")
            self.btn_mode_pc.config(bg="#F1F5F9", fg="#475569")
            self.pc_controls.pack_forget()
            self.lap_controls.pack(fill="x", before=self.txt_custom.master.winfo_children()[-3])
        if show_welcome:
            self._show_welcome_screen()

    def _save_and_test_key(self):
        key = self.var_api_key.get().strip()
        if len(key) < 15:
            messagebox.showwarning("Invalid API Key", "Please paste a valid Google Gemini API key from aistudio.google.com/apikey.")
            return
        self.ai.save_api_key(key)
        self.lbl_api_status.config(text="⏳ Testing...", fg="#D97706")

        def _test():
            try:
                reply = self.ai.test_connection()
                self.after(0, lambda: self.lbl_api_status.config(text="● Gemini 3.8 Flash Ready", fg="#16A34A"))
                self.after(0, lambda: messagebox.showinfo("Gemini Connected!", f"API Key saved & verified!\n\nGemini replied: {reply}"))
            except Exception as exc:
                self.after(0, lambda: self.lbl_api_status.config(text="✕ Key Error", fg="#DC2626"))
                self.after(0, lambda: messagebox.showerror("Connection Failed", f"Could not connect to Gemini:\n\n{exc}"))

        threading.Thread(target=_test, daemon=True).start()

    def _clear_right(self):
        for w in self.right_panel.winfo_children():
            w.destroy()

    def _show_welcome_screen(self):
        """User-friendly onboarding screen with 3 clear steps & 1-click quick presets."""
        self._clear_right()

        wrap = tk.Frame(self.right_panel, bg="#F8FAFC")
        wrap.pack(fill="both", expand=True, padx=10, pady=10)

        hero = tk.Frame(wrap, bg="#FFFFFF", padx=24, pady=22, highlightbackground="#E2E8F0", highlightthickness=1)
        hero.pack(fill="x", pady=(0, 16))

        tk.Label(
            hero, text="Welcome to AI SmartBuild — Live Gemini 3.8 Flash Advisor",
            font=("Segoe UI", 16, "bold"), fg="#000000", bg="#FFFFFF"
        ).pack(anchor="w")
        tk.Label(
            hero,
            text="No static CSV files or fixed limits. Google Gemini 3.8 Flash searches the real Indian PC & Laptop market in ₹ INR,\nverifies every compatibility constraint, explains why each part was chosen, and answers your follow-up questions live.",
            font=("Segoe UI", 10), fg="#475569", bg="#FFFFFF", justify="left"
        ).pack(anchor="w", pady=(6, 0))

        # 3 Easy Steps Row
        steps_row = tk.Frame(wrap, bg="#F8FAFC")
        steps_row.pack(fill="x", pady=(0, 18))
        for num, st_title, st_desc in [
            ("STEP 1", "Connect Free Gemini Key", "Paste your free Google AI Studio API key at the top right (saved automatically for future runs)."),
            ("STEP 2", "Set Budget & Preferences", "Choose Custom PC or Laptop Finder on the left, adjust ₹ budget, display sRGB %, or type any custom request."),
            ("STEP 3", "Inspect & Chat with AI", "View tailored recommendations, visual charts / side-by-side matrix, buy links, and ask Gemini follow-up questions."),
        ]:
            c = tk.Frame(steps_row, bg="#FFFFFF", padx=14, pady=14, highlightbackground="#E2E8F0", highlightthickness=1)
            c.pack(side="left", fill="both", expand=True, padx=4)
            tk.Label(c, text=num, font=("Consolas", 9, "bold"), fg="#000000", bg="#FFFFFF").pack(anchor="w")
            tk.Label(c, text=st_title, font=("Segoe UI", 11, "bold"), fg="#0F172A", bg="#FFFFFF").pack(anchor="w", pady=(2, 4))
            tk.Label(c, text=st_desc, font=("Segoe UI", 9), fg="#64748B", bg="#FFFFFF", wraplength=240, justify="left").pack(anchor="w")

        # 1-Click Interactive Quick Presets
        tk.Label(wrap, text="⚡ TRY A ONE-CLICK QUICK PRESET", font=("Segoe UI", 9, "bold"), fg="#64748B", bg="#F8FAFC").pack(anchor="w", pady=(4, 8))
        presets_row = tk.Frame(wrap, bg="#F8FAFC")
        presets_row.pack(fill="x")

        presets = [
            ("🎮 ₹1,15,000 Gaming PC", "1440p High-FPS Desktop + Peripherals", lambda: self._run_preset("PC", 115000, "Gaming & Esports", "1440p", notes="Focus on high FPS 1440p gaming and future upgradeability")),
            ("🤖 ₹1,80,000 AI / ML PC", "NVIDIA CUDA + 32GB DDR5 Workstation", lambda: self._run_preset("PC", 180000, "Machine Learning & AI", "4K", gpu="NVIDIA", notes="Maximize NVIDIA VRAM for PyTorch and local LLMs")),
            ("💻 ₹85,000 OLED Laptop", "100% sRGB / DCI-P3 Coding & Creator", lambda: self._run_preset("LAPTOP", 85000, "Software Development & Coding", panel="OLED", srgb="100% sRGB (Color Accurate)", notes="Great battery life and sharp color-accurate screen for college")),
        ]
        for title, sub, cmd in presets:
            card = tk.Frame(presets_row, bg="#FFFFFF", padx=14, pady=12, highlightbackground="#E2E8F0", highlightthickness=1)
            card.pack(side="left", fill="both", expand=True, padx=4)
            tk.Label(card, text=title, font=("Segoe UI", 11, "bold"), fg="#000000", bg="#FFFFFF").pack(anchor="w")
            tk.Label(card, text=sub, font=("Segoe UI", 9), fg="#64748B", bg="#FFFFFF").pack(anchor="w", pady=(2, 8))
            tk.Button(
                card, text="Run with Gemini AI →", command=cmd,
                bg="#000000", fg="#FFFFFF", font=("Segoe UI", 9, "bold"),
                relief="flat", padx=10, pady=5, cursor="hand2"
            ).pack(anchor="w")

    def _run_preset(self, mode, budget, workload, res="1440p", gpu="Any", panel="Any", srgb="0% sRGB (Any)", notes=""):
        self._switch_mode(mode)
        self.slider_budget.set(budget)
        self.lbl_budget.config(text=format_inr(budget))
        self.var_workload.set(workload)
        if mode == "PC":
            self.var_resolution.set(res)
            self.var_gpu_brand.set(gpu)
        else:
            self.var_lap_panel.set(panel)
            self.var_lap_srgb.set(srgb)
        self.txt_custom.delete("1.0", "end")
        self.txt_custom.insert("1.0", notes)
        self._start_ai_recommendation()

    def _show_loading_screen(self, message: str):
        self._clear_right()
        box = tk.Frame(self.right_panel, bg="#FFFFFF", padx=30, pady=40, highlightbackground="#E2E8F0", highlightthickness=1)
        box.pack(expand=True)
        tk.Label(box, text="🧠 Google Gemini 3.8 Flash is Thinking...", font=("Segoe UI", 15, "bold"), fg="#000000", bg="#FFFFFF").pack()
        tk.Label(box, text=message, font=("Segoe UI", 10), fg="#64748B", bg="#FFFFFF").pack(pady=(8, 16))
        pb = ttk.Progressbar(box, mode="indeterminate", length=360)
        pb.pack()
        pb.start(12)

    def _start_ai_recommendation(self):
        if self.is_loading:
            return
        if not self.ai.has_api_key():
            key_in = self.var_api_key.get().strip()
            if len(key_in) > 15:
                self.ai.save_api_key(key_in)
            else:
                messagebox.showinfo(
                    "Gemini API Key Needed",
                    "To run live Google Gemini 3.8 Flash AI (zero CSV files):\n\n"
                    "1. Click 'Get Free Key ↗' at the top right (aistudio.google.com/apikey)\n"
                    "2. Paste your free key into the top box and click 'Save & Test'\n"
                    "3. Click 'Ask Gemini AI to Recommend'!"
                )
                return

        self.is_loading = True
        self.btn_generate.config(state="disabled", text="⏳ ASKING GEMINI AI...")
        mode = self.var_mode.get()
        budget = float(self.slider_budget.get())
        workload = self.var_workload.get()
        notes = self.txt_custom.get("1.0", "end").strip()

        if mode == "PC":
            self._show_loading_screen(f"Designing a compatible ₹{int(budget):,} {workload} Desktop PC build for India...")
            params = dict(
                budget_inr=budget, workload=workload,
                resolution=self.var_resolution.get(),
                cpu_brand=self.var_cpu_brand.get(),
                gpu_brand=self.var_gpu_brand.get(),
                include_monitor=self.var_inc_mon.get(),
                include_keyboard=self.var_inc_kb.get(),
                include_mouse=self.var_inc_mouse.get(),
                custom_notes=notes
            )
            worker = lambda: self.ai.recommend_pc_build(**params)
        else:
            self._show_loading_screen(f"Searching real Indian-market laptops under ₹{int(budget):,} for {workload}...")
            params = dict(
                budget_inr=budget, workload=workload,
                brand_pref=self.var_lap_brand.get(),
                panel_type=self.var_lap_panel.get(),
                srgb_pref=self.var_lap_srgb.get(),
                min_refresh_hz=self.var_lap_hz.get(),
                resolution_pref=self.var_lap_res.get(),
                screen_size_pref=self.var_lap_size.get(),
                custom_notes=notes
            )
            worker = lambda: self.ai.recommend_laptops(**params)

        def _bg():
            try:
                res = worker()
                self.after(0, lambda: self._on_ai_success(res))
            except Exception as exc:
                self.after(0, lambda: self._on_ai_error(str(exc)))

        threading.Thread(target=_bg, daemon=True).start()

    def _on_ai_error(self, err_msg: str):
        self.is_loading = False
        self.btn_generate.config(state="normal", text="✨ ASK GEMINI AI TO RECOMMEND")
        self._show_welcome_screen()
        messagebox.showerror("Gemini AI Error", f"Could not get recommendation from Gemini 3.8 Flash:\n\n{err_msg}")

    def _on_ai_success(self, result: dict):
        self.is_loading = False
        self.btn_generate.config(state="normal", text="✨ ASK GEMINI AI TO RECOMMEND")
        self.current_result = result
        self.lbl_api_status.config(text="● Gemini 3.8 Flash Live", fg="#16A34A")
        self._render_results_dashboard(result)

    def _render_results_dashboard(self, result: dict):
        self._clear_right()
        is_pc = (result["mode"] == "PC")

        # 1. KPI Header Strip
        kpi_bar = tk.Frame(self.right_panel, bg="#FFFFFF", padx=12, pady=10, highlightbackground="#E2E8F0", highlightthickness=1)
        kpi_bar.pack(fill="x", pady=(0, 8))

        if is_pc:
            kpis = [
                ("AI BUILD TOTAL", format_inr(result["total_cost_inr"])),
                ("AI MODEL", "Gemini 3.8 Flash (Live)"),
                ("EST. POWER / PSU", f"{result['estimated_wattage_w']}W / {result['psu_wattage_w']}W"),
                ("PARTS COUNT", f"{len(result['components'])} Verified Items"),
            ]
        else:
            laps = result["laptops"]
            min_p = min((l.get_price() for l in laps), default=0)
            kpis = [
                ("TOP PICKS FOUND", f"{len(laps)} Real Laptops"),
                ("AI MODEL", "Gemini 3.8 Flash (Live)"),
                ("STARTING FROM", format_inr(min_p)),
                ("YOUR BUDGET", format_inr(result["budget_inr"])),
            ]

        for label, val in kpis:
            b = tk.Frame(kpi_bar, bg="#FFFFFF", padx=10)
            b.pack(side="left", expand=True, fill="x")
            tk.Label(b, text=label, font=("Segoe UI", 7, "bold"), fg="#64748B", bg="#FFFFFF").pack(anchor="w")
            tk.Label(b, text=val, font=("Segoe UI", 10, "bold"), fg="#000000", bg="#FFFFFF").pack(anchor="w")

        # 2. Friendly AI Summary Banner
        summary_f = tk.Frame(self.right_panel, bg="#F1F5F9", padx=12, pady=8, highlightbackground="#CBD5E1", highlightthickness=1)
        summary_f.pack(fill="x", pady=(0, 8))
        title_txt = f"✨ {result.get('build_title', 'AI Recommendation')}" if is_pc else "✨ Gemini AI Summary"
        tk.Label(summary_f, text=title_txt, font=("Segoe UI", 10, "bold"), fg="#000000", bg="#F1F5F9").pack(anchor="w")
        tk.Label(summary_f, text=result.get("ai_summary", ""), font=("Segoe UI", 9), fg="#334155", bg="#F1F5F9", wraplength=860, justify="left").pack(anchor="w", pady=(2, 0))

        # 3. 4 Interactive Tabs
        nb = ttk.Notebook(self.right_panel)
        nb.pack(fill="both", expand=True)

        tab_rec = tk.Frame(nb, bg="#F8FAFC")
        tab_vis = tk.Frame(nb, bg="#F8FAFC")
        tab_chat = tk.Frame(nb, bg="#F8FAFC")
        tab_why = tk.Frame(nb, bg="#F8FAFC")

        nb.add(tab_rec, text=" ✨ AI Recommendation ")
        nb.add(tab_vis, text=" 📊 Budget Chart & Scores " if is_pc else " ⚖️ Side-by-Side Compare ")
        nb.add(tab_chat, text=" 💬 Chat with Gemini AI ")
        nb.add(tab_why, text=" 🧠 How AI Decided ")

        if is_pc:
            self._populate_pc_tab(tab_rec, result)
            self._populate_pc_chart_tab(tab_vis, result)
        else:
            self._populate_laptop_tab(tab_rec, result)
            self._populate_laptop_compare_tab(tab_vis, result)

        self._populate_chat_tab(tab_chat)
        self._populate_reasoning_tab(tab_why, result)

    def _populate_pc_tab(self, parent, result):
        canvas = tk.Canvas(parent, bg="#F8FAFC", highlightthickness=0)
        scroll = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        inner = tk.Frame(canvas, bg="#F8FAFC", pady=6)
        inner.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=inner, anchor="nw")
        canvas.configure(yscrollcommand=scroll.set)
        canvas.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

        for comp in result["components"]:
            card = tk.Frame(inner, bg="#FFFFFF", padx=12, pady=8, highlightbackground="#E2E8F0", highlightthickness=1)
            card.pack(fill="x", pady=4, padx=4)

            left = tk.Frame(card, bg="#FFFFFF")
            left.pack(side="left", fill="both", expand=True)
            tk.Label(left, text=comp.category.upper(), font=("Segoe UI", 7, "bold"), fg="#000000", bg="#FFFFFF").pack(anchor="w")
            tk.Label(left, text=comp.name, font=("Segoe UI", 10, "bold"), fg="#0F172A", bg="#FFFFFF").pack(anchor="w")
            tk.Label(left, text=comp.specs, font=("Segoe UI", 9), fg="#475569", bg="#FFFFFF").pack(anchor="w")
            if comp.why_chosen:
                tk.Label(left, text=f"💡 {comp.why_chosen}", font=("Segoe UI", 8, "italic"), fg="#64748B", bg="#FFFFFF", wraplength=600, justify="left").pack(anchor="w", pady=(2, 0))

            right = tk.Frame(card, bg="#FFFFFF")
            right.pack(side="right", padx=(10, 0))
            tk.Label(right, text=format_inr(comp.get_price()), font=("Segoe UI", 11, "bold"), fg="#000000", bg="#FFFFFF").pack(anchor="e")
            links = tk.Frame(right, bg="#FFFFFF")
            links.pack(anchor="e", pady=(4, 0))
            tk.Button(links, text="Amazon ↗", font=("Segoe UI", 8, "bold"), bg="#000000", fg="#FFFFFF", relief="flat", padx=6, cursor="hand2", command=lambda u=comp.buy_link_amazon: webbrowser.open(u)).pack(side="left", padx=2)
            tk.Button(links, text="Flipkart ↗", font=("Segoe UI", 8, "bold"), bg="#F1F5F9", fg="#0F172A", relief="flat", padx=6, cursor="hand2", command=lambda u=comp.buy_link_flipkart: webbrowser.open(u)).pack(side="left")

    def _populate_pc_chart_tab(self, parent, result):
        left = tk.Frame(parent, bg="#FFFFFF", padx=12, pady=12, highlightbackground="#E2E8F0", highlightthickness=1)
        left.pack(side="left", fill="both", expand=True, padx=(0, 6), pady=6)
        tk.Label(left, text="BUDGET DISTRIBUTION (UNIT 6: MATPLOTLIB)", font=("Segoe UI", 9, "bold"), fg="#000000", bg="#FFFFFF").pack(pady=(0, 6))

        paid = [c for c in result["components"] if c.get_price() > 0][:7]
        fig, ax = plt.subplots(figsize=(4.4, 3.8), dpi=100)
        fig.patch.set_facecolor("#FFFFFF")
        ax.set_facecolor("#FFFFFF")
        labels = [c.category.split("(")[0].strip() for c in paid]
        costs = [c.get_price() for c in paid]
        blues = ["#000000", "#1E40AF", "#2563EB", "#3B82F6", "#60A5FA", "#93C5FD", "#CBD5E1"]
        ax.pie(costs, labels=labels, autopct="%1.0f%%", startangle=140, colors=grays[:len(costs)],
               textprops={"color": "#0F172A", "fontsize": 8}, wedgeprops={"edgecolor": "#FFFFFF", "linewidth": 1.5})
        ax.axis("equal")
        chart = FigureCanvasTkAgg(fig, master=left)
        chart.draw()
        chart.get_tk_widget().pack(fill="both", expand=True)
        plt.close(fig)

        right = tk.Frame(parent, bg="#FFFFFF", width=320, padx=16, pady=16, highlightbackground="#E2E8F0", highlightthickness=1)
        right.pack(side="right", fill="y", padx=(6, 0), pady=6)
        right.pack_propagate(False)
        tk.Label(right, text="AI ESTIMATED PERFORMANCE (0–100)", font=("Segoe UI", 9, "bold"), fg="#000000", bg="#FFFFFF").pack(anchor="w", pady=(0, 12))
        for domain, sc in result["performance_scores"].items():
            tk.Label(right, text=f"{domain}:  {sc}/100", font=("Segoe UI", 10, "bold"), fg="#0F172A", bg="#FFFFFF").pack(anchor="w", pady=(6, 2))
            pb = ttk.Progressbar(right, maximum=100, value=int(sc), length=270)
            pb.pack(anchor="w", pady=(0, 8))

    def _populate_laptop_tab(self, parent, result):
        cards = tk.Frame(parent, bg="#F8FAFC", pady=8)
        cards.pack(fill="both", expand=True)
        for lap in result["laptops"]:
            c = tk.Frame(cards, bg="#FFFFFF", padx=12, pady=10, highlightbackground="#E2E8F0", highlightthickness=1)
            c.pack(side="left", fill="both", expand=True, padx=4)
            tk.Label(c, text=lap.rank_badge.upper(), font=("Segoe UI", 8, "bold"), fg="#000000", bg="#FFFFFF").pack(anchor="w")
            tk.Label(c, text=lap.name, font=("Segoe UI", 11, "bold"), fg="#0F172A", bg="#FFFFFF", wraplength=260, justify="left").pack(anchor="w")
            tk.Label(c, text=format_inr(lap.get_price()), font=("Segoe UI", 13, "bold"), fg="#000000", bg="#FFFFFF").pack(anchor="w", pady=(2, 6))

            for line in [
                f"• CPU: {lap.cpu}",
                f"• GPU: {lap.gpu_and_tgp}",
                f"• RAM / SSD: {lap.ram} · {lap.storage}",
                f"• Display: {lap.display_size} {lap.display_type} {lap.refresh_rate_hz} ({lap.display_resolution})",
                f"• Color: {lap.srgb_percent} ({lap.color_gamut}) · {lap.brightness_nits}",
                f"• Battery: {lap.battery_wh} | {lap.weight_kg}",
            ]:
                tk.Label(c, text=line, font=("Segoe UI", 9), fg="#475569", bg="#FFFFFF", wraplength=265, justify="left").pack(anchor="w", pady=1)

            if lap.why_chosen:
                tk.Label(c, text=f"💡 {lap.why_chosen}", font=("Segoe UI", 8, "italic"), fg="#64748B", bg="#FFFFFF", wraplength=265, justify="left").pack(anchor="w", pady=(6, 4))

            links = tk.Frame(c, bg="#FFFFFF")
            links.pack(side="bottom", anchor="w", pady=(8, 0))
            tk.Button(links, text="Amazon.in ↗", font=("Segoe UI", 8, "bold"), bg="#000000", fg="#FFFFFF", relief="flat", padx=7, pady=3, cursor="hand2", command=lambda u=lap.buy_link_amazon: webbrowser.open(u)).pack(side="left", padx=(0, 5))
            tk.Button(links, text="Flipkart ↗", font=("Segoe UI", 8, "bold"), bg="#F1F5F9", fg="#0F172A", relief="flat", padx=7, pady=3, cursor="hand2", command=lambda u=lap.buy_link_flipkart: webbrowser.open(u)).pack(side="left")

    def _populate_laptop_compare_tab(self, parent, result):
        laps = result["laptops"]
        if not laps:
            return
        verdict = tk.Frame(parent, bg="#F1F5F9", padx=12, pady=8, highlightbackground="#CBD5E1", highlightthickness=1)
        verdict.pack(fill="x", pady=6)
        tk.Label(verdict, text=f"🏆 AI VERDICT: {result.get('winner_verdict', '')}", font=("Segoe UI", 9, "bold"), fg="#000000", bg="#F1F5F9", wraplength=860, justify="left").pack(anchor="w")

        cols = ["spec"] + [f"l{i}" for i in range(len(laps))]
        tree = ttk.Treeview(parent, columns=cols, show="headings", height=10)
        tree.heading("spec", text="Specification")
        tree.column("spec", width=150)
        for i, l in enumerate(laps):
            tree.heading(f"l{i}", text=l.name)
            tree.column(f"l{i}", width=240)

        rows = [
            ("Price (₹ INR)", [format_inr(l.get_price()) for l in laps]),
            ("Processor (CPU)", [l.cpu for l in laps]),
            ("Graphics (GPU & TGP)", [l.gpu_and_tgp for l in laps]),
            ("RAM & Storage", [f"{l.ram} / {l.storage}" for l in laps]),
            ("Panel & Refresh", [f"{l.display_size} {l.display_type} · {l.refresh_rate_hz}" for l in laps]),
            ("Resolution", [l.display_resolution for l in laps]),
            ("Color (sRGB / Gamut)", [f"{l.srgb_percent} ({l.color_gamut})" for l in laps]),
            ("Brightness", [l.brightness_nits for l in laps]),
            ("Battery & Weight", [f"{l.battery_wh} | {l.weight_kg}" for l in laps]),
            ("Key Pros", [", ".join(l.pros[:2]) for l in laps]),
        ]
        for label, vals in rows:
            tree.insert("", "end", values=[label] + vals)
        tree.pack(fill="both", expand=True, pady=(0, 6))

    def _populate_chat_tab(self, parent):
        # Quick prompt chips so users immediately know what they can ask
        chips = tk.Frame(parent, bg="#F8FAFC", pady=6)
        chips.pack(fill="x")
        tk.Label(chips, text="Quick Ask:", font=("Segoe UI", 8, "bold"), fg="#64748B", bg="#F8FAFC").pack(side="left", padx=(0, 6))
        for q in [
            "Explain this simply for a beginner",
            "Make it ₹15,000 cheaper",
            "Check for any bottlenecks or cons",
            "Suggest one upgrade worth buying"
        ]:
            tk.Button(
                chips, text=q, command=lambda txt=q: self._send_chat(txt),
                bg="#FFFFFF", fg="#000000", font=("Segoe UI", 8, "bold"), relief="flat",
                padx=8, pady=4, cursor="hand2", highlightbackground="#E2E8F0", highlightthickness=1
            ).pack(side="left", padx=3)

        self.chat_display = tk.Text(
            parent, bg="#FFFFFF", fg="#0F172A", font=("Segoe UI", 10),
            relief="flat", padx=12, pady=10, wrap="word", state="disabled",
            highlightbackground="#E2E8F0", highlightthickness=1
        )
        self.chat_display.pack(fill="both", expand=True, pady=(0, 6))
        self._append_chat("AI SmartBuild (Gemini 3.8 Flash)", "Ask me anything about this recommendation — swap parts, compare thermals, adjust budget, or ask for a simple viva explanation!")

        inp = tk.Frame(parent, bg="#F8FAFC")
        inp.pack(fill="x")
        self.var_chat_input = tk.StringVar()
        ent = tk.Entry(
            inp, textvariable=self.var_chat_input, bg="#FFFFFF", fg="#0F172A",
            insertbackground="#0F172A", font=("Segoe UI", 10), relief="flat",
            highlightbackground="#CBD5E1", highlightthickness=1
        )
        ent.pack(side="left", fill="x", expand=True, ipady=6, padx=(0, 8))
        ent.bind("<Return>", lambda e: self._send_chat(self.var_chat_input.get()))

        tk.Button(
            inp, text="Send to Gemini →", command=lambda: self._send_chat(self.var_chat_input.get()),
            bg="#000000", fg="#FFFFFF", font=("Segoe UI", 9, "bold"),
            relief="flat", padx=14, pady=6, cursor="hand2"
        ).pack(side="right")

    def _append_chat(self, sender: str, text: str):
        self.chat_display.config(state="normal")
        self.chat_display.insert("end", f"{sender}:\n{text}\n\n")
        self.chat_display.see("end")
        self.chat_display.config(state="disabled")

    def _send_chat(self, msg: str):
        q = msg.strip()
        if not q:
            return
        self.var_chat_input.set("")
        self._append_chat("You", q)

        def _bg():
            try:
                reply = self.ai.ask_followup(q)
                self.after(0, lambda: self._append_chat("AI SmartBuild (Gemini 3.8 Flash)", reply))
            except Exception as exc:
                self.after(0, lambda: self._append_chat("System Error", str(exc)))

        threading.Thread(target=_bg, daemon=True).start()

    def _populate_reasoning_tab(self, parent, result):
        box = tk.Text(parent, bg="#FFFFFF", fg="#1E293B", font=("Consolas", 9), relief="flat", padx=14, pady=12, wrap="word", highlightbackground="#E2E8F0", highlightthickness=1)
        box.pack(fill="both", expand=True, pady=6)
        box.insert("end", f"=== LIVE GENERATIVE AI MODEL ===\n  Model: {result['model_used']} (Google Gemini API — Zero CSV Files)\n\n")
        box.insert("end", "=== STEP-BY-STEP AI REASONING ===\n")
        for step in result.get("reasoning_steps", []):
            box.insert("end", f"  • {step}\n")
        if result.get("compatibility_checks"):
            box.insert("end", "\n=== COMPATIBILITY & ENGINEERING CHECKS ===\n")
            for chk in result["compatibility_checks"]:
                box.insert("end", f"  {chk}\n")
        box.config(state="disabled")


if __name__ == "__main__":
    app = AISmartBuildDesktopApp()
    app.mainloop()
