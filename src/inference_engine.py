"""
inference_engine.py
-------------------
Syllabus Mapping:
- AI Unit 1: Constraint Satisfaction Problem (CSP) & Heuristic Search
- AI Unit 5: Expert Systems & Rule Based Architecture (Inference Engine, Forward Chaining)
- AI Lab Experiment 11: Product Recommendation Expert System using Rules & Constraints
- Python Unit 3: Functions, Lambda functions, Scope, and Return Statements
"""

from typing import Dict, Any, List, Optional, Tuple
import pandas as pd
import numpy as np

from src.models_oop import (CPU, GPU, Motherboard, RAM, Storage, PSU, Case, PCBuild,
                             Laptop, Monitor, Keyboard, Mouse)
from src.knowledge_base import HardwareKnowledgeBase
from src.data_manager import HardwareDataManager


def _format_inr(amount: float) -> str:
    """Helper: format a number as ₹ with Indian grouping."""
    p = int(amount)
    s = str(p)
    if len(s) <= 3:
        return f"₹{s}"
    last3 = s[-3:]
    rest = s[:-3]
    parts = []
    while rest:
        parts.append(rest[-2:] if len(rest) >= 2 else rest)
        rest = rest[:-2]
    return "₹" + ",".join(reversed(parts)) + "," + last3


class InferenceEngine:
    """
    Forward-Chaining Rule-Based Inference Engine with Constraint Satisfaction.
    Iteratively infers optimal hardware choices while satisfying:
    1. Socket constraint (CPU.socket == Motherboard.socket)
    2. RAM type constraint (Motherboard.ram_type == RAM.ram_type)
    3. PSU Wattage Headroom ((CPU.tdp + GPU.tdp + 70W) * 1.25 <= PSU.wattage)
    4. Budget constraint (Total cost <= User budget + allowable tolerance)
    All prices in ₹ (INR).
    """

    def __init__(self, data_manager: HardwareDataManager):
        self.dm = data_manager
        self.reasoning_trace: List[str] = []

    def log_inference(self, message: str) -> None:
        """Maintains audit trail for the Expert System Explanation Facility."""
        self.reasoning_trace.append(message)

    def evaluate_component_utility(self, df: pd.DataFrame, score_col: str,
                                  price_col: str = "price_inr",
                                  target_budget: Optional[float] = None) -> pd.Series:
        """
        Heuristic Utility Function (Best-First Heuristic Search):
        Balances peak benchmark performance within the allocated component budget
        while keeping price-to-performance efficiency high.
        Demonstrates NumPy vectorized arrays (Unit 5).
        """
        scores = df[score_col].to_numpy(dtype=float)
        prices = np.maximum(df[price_col].to_numpy(dtype=float), 1.0)
        if target_budget and target_budget > 0:
            # Best-first heuristic: maximize performance score + budget utilization closeness
            budget_fit = np.clip(prices / target_budget, 0.0, 1.0)
            utility = (scores * 0.85) + (budget_fit * 15.0)
        else:
            utility = (scores ** 1.25) / prices
        return pd.Series(utility, index=df.index)

    def solve_recommendation(self, 
                             budget: float, 
                             workload: str = "Gaming", 
                             resolution: str = "1080p", 
                             cpu_brand_pref: str = "Any", 
                             gpu_brand_pref: str = "Any") -> Tuple[PCBuild, List[str]]:
        """
        Executes Forward Chaining Inference:
        Facts -> Apply Rules -> Derive Subgoals -> Resolve Constraints -> Recommend Build
        All budget values in ₹ INR.
        """
        self.reasoning_trace.clear()
        self.log_inference(f"[STEP 1: Fact Assertion] Target Budget = {_format_inr(budget)}, Workload = '{workload}', Resolution = '{resolution}'")

        # 1. Retrieve Knowledge Base Rules & Nominal Budget Split
        workload_rules = HardwareKnowledgeBase.get_workload_rules(workload)
        budget_split = HardwareKnowledgeBase.get_budget_split(workload, budget)
        self.log_inference(
            f"[STEP 2: Budget Inference] Projected Budget Split: "
            f"CPU={_format_inr(budget_split['cpu'])}, GPU={_format_inr(budget_split['gpu'])}, "
            f"MB={_format_inr(budget_split['motherboard'])}, RAM={_format_inr(budget_split['ram'])}, "
            f"Storage={_format_inr(budget_split['storage'])}"
        )

        # 2. Heuristic GPU Selection
        selected_gpu = None
        if not workload_rules.get("needs_discrete_gpu", True) and budget < 45000:
            # Rule: Low budget office/general tasks infer Integrated Graphics
            self.log_inference("[RULE INFERRED] Workload does not require discrete graphics; defaulting to Integrated Graphics (iGPU) to save budget.")
            selected_gpu = self.dm.get_gpu_by_id("gpu_0")
        else:
            gpu_budget = budget_split["gpu"] * 1.20  # allow 20% search margin
            gpu_candidates = self.dm.filter_gpus_by_budget(gpu_budget, gpu_brand_pref)
            
            # Rule: Filter by minimum VRAM requirement
            min_vram = workload_rules.get("min_vram_gb", 0)
            if min_vram > 0 and (gpu_candidates["vram_gb"] >= min_vram).any():
                gpu_candidates = gpu_candidates[gpu_candidates["vram_gb"] >= min_vram]
            
            # Score metric based on workload
            score_col = "ml_score" if workload == "Machine Learning / AI" else "gaming_score"
            gpu_candidates["utility"] = self.evaluate_component_utility(gpu_candidates, score_col, target_budget=gpu_budget)
            best_gpu_id = gpu_candidates.sort_values(by=["utility", score_col], ascending=False).iloc[0]["id"]
            selected_gpu = self.dm.get_gpu_by_id(best_gpu_id)
            self.log_inference(f"[INFERRED GPU] Selected {selected_gpu.name} ({_format_inr(selected_gpu.price_inr)}) with {selected_gpu.vram_gb}GB VRAM.")

        # 3. Heuristic CPU Selection
        cpu_budget = budget_split["cpu"] * 1.15
        cpu_candidates = self.dm.filter_cpus_by_budget(cpu_budget, cpu_brand_pref)
        
        # Rule: Filter by minimum CPU core count
        min_cores = workload_rules.get("min_cores", 4)
        if (cpu_candidates["cores"] >= min_cores).any():
            cpu_candidates = cpu_candidates[cpu_candidates["cores"] >= min_cores]
            
        # If no discrete GPU was selected, CPU MUST have integrated graphics
        if selected_gpu.item_id == "gpu_0":
            if (cpu_candidates["has_igpu"] == 1).any():
                cpu_candidates = cpu_candidates[cpu_candidates["has_igpu"] == 1]
                self.log_inference("[CONSTRAINT SATISFIED] Enforced CPU with integrated graphics (has_igpu=1).")

        cpu_score_col = "productivity_score" if workload in ["Machine Learning / AI", "Content Creation / Video Editing", "Software Development / Data Science"] else "gaming_score"
        cpu_candidates["utility"] = self.evaluate_component_utility(cpu_candidates, cpu_score_col, target_budget=cpu_budget)
        best_cpu_id = cpu_candidates.sort_values(by=["utility", cpu_score_col], ascending=False).iloc[0]["id"]
        selected_cpu = self.dm.get_cpu_by_id(best_cpu_id)
        self.log_inference(f"[INFERRED CPU] Selected {selected_cpu.name} ({_format_inr(selected_cpu.price_inr)}) with {selected_cpu.cores}C/{selected_cpu.threads}T on Socket {selected_cpu.socket}.")

        # 4. Constraint Satisfaction: Motherboard Selection (Matches Socket)
        mb_candidates = self.dm.filter_motherboards(selected_cpu.socket, max_price=budget_split["motherboard"] * 1.25)
        best_mb_id = mb_candidates.sort_values("price_inr", ascending=False).iloc[0]["id"]
        selected_mb = self.dm.get_motherboard_by_id(best_mb_id)
        self.log_inference(f"[CONSTRAINT SOLVED: Motherboard] Socket '{selected_mb.socket}' matches CPU. Selected {selected_mb.name} ({_format_inr(selected_mb.price_inr)}), supporting {selected_mb.ram_type}.")

        # 5. Constraint Satisfaction: RAM Selection (Matches Motherboard RAM Type)
        required_ram_type = selected_mb.ram_type
        min_ram_capacity = workload_rules.get("min_ram_gb", 16)
        ram_candidates = self.dm.filter_rams(required_ram_type, min_ram_capacity, max_price=budget_split["ram"] * 1.25)
        best_ram_id = ram_candidates.sort_values(by=["capacity_gb", "speed_mhz"], ascending=[False, False]).iloc[0]["id"]
        selected_ram = self.dm.get_ram_by_id(best_ram_id)
        self.log_inference(f"[CONSTRAINT SOLVED: Memory] Selected {selected_ram.name} ({selected_ram.capacity_gb}GB {selected_ram.ram_type}) for {_format_inr(selected_ram.price_inr)}.")

        # 6. Storage Selection
        min_storage = workload_rules.get("min_storage_gb", 500)
        storage_candidates = self.dm.filter_storages(min_storage, max_price=budget_split["storage"] * 1.25)
        best_ssd_id = storage_candidates.sort_values(by=["capacity_gb", "read_speed_mbps"], ascending=[False, False]).iloc[0]["id"]
        selected_ssd = self.dm.get_storage_by_id(best_ssd_id)
        self.log_inference(f"[INFERRED STORAGE] Selected {selected_ssd.name} ({selected_ssd.capacity_gb}GB NVMe) for {_format_inr(selected_ssd.price_inr)}.")

        # 7. Constraint Satisfaction: PSU Selection (Wattage Headroom Rule)
        system_peak_wattage = selected_cpu.tdp_w + selected_gpu.tdp_w + 70
        required_psu_wattage = int(system_peak_wattage * 1.25)
        self.log_inference(f"[POWER CONSTRAINT] Estimated Draw = {system_peak_wattage}W; Minimum Safe PSU Capacity = {required_psu_wattage}W.")
        
        psu_candidates = self.dm.filter_psus(min_wattage=required_psu_wattage, max_price=budget_split["psu"] * 1.35)
        best_psu_id = psu_candidates.sort_values("price_inr").iloc[0]["id"]
        selected_psu = self.dm.get_psu_by_id(best_psu_id)
        self.log_inference(f"[CONSTRAINT SOLVED: PSU] Selected {selected_psu.name} ({selected_psu.wattage_w}W {selected_psu.efficiency_rating}) for {_format_inr(selected_psu.price_inr)}.")

        # 8. Chassis / Case Selection
        case_budget = max(budget_split["case"] * 1.5, 3500)
        affordable_cases = self.dm.cases_df.loc[self.dm.cases_df["price_inr"] <= case_budget]
        if affordable_cases.empty:
            affordable_cases = self.dm.cases_df.sort_values("price_inr").head(1)
        selected_case = self.dm.get_case_by_id(affordable_cases.sort_values("price_inr", ascending=False).iloc[0]["id"])

        # 9. Form Final Build and Verify All Constraints
        final_build = PCBuild(
            cpu=selected_cpu,
            gpu=selected_gpu,
            motherboard=selected_mb,
            ram=selected_ram,
            storage=selected_ssd,
            psu=selected_psu,
            pc_case=selected_case
        )

        cost_diff = final_build.total_cost - budget
        if cost_diff > 0:
            self.log_inference(f"[BUDGET ADJUSTMENT] Configuration exceeds initial target by {_format_inr(cost_diff)} due to baseline hardware constraints.")
        else:
            self.log_inference(f"[BUDGET MET] Configuration total is {_format_inr(final_build.total_cost)}, saving {_format_inr(abs(cost_diff))} under budget.")

        return final_build, list(self.reasoning_trace)

    # -------------------------------------------------------------------
    # NEW: Laptop Recommendation Engine
    # -------------------------------------------------------------------
    def solve_laptop_recommendation(self, budget: float, workload: str = "Gaming",
                                     brand_pref: Optional[str] = None,
                                     display_size: Optional[float] = None,
                                     display_size_max: Optional[float] = None,
                                     display_type: Optional[str] = None,
                                     min_srgb: float = 0.0,
                                     dci_p3_only: bool = False,
                                     min_refresh_hz: int = 0,
                                     display_resolution: Optional[str] = None) -> Tuple[List[Laptop], List[str]]:
        """
        Forward-Chaining Laptop Recommendation with Rich Display Constraints:
        Supports Panel Type (OLED/AMOLED/Mini-LED/QLED/Fast IPS/IPS/Liquid Retina),
        Color Gamut (sRGB %, DCI-P3), Refresh Rate (Hz), Resolution, and Screen Size.
        """
        self.reasoning_trace.clear()
        self.log_inference(
            f"[LAPTOP STEP 1: Fact Assertion] Budget = {_format_inr(budget)}, Workload = '{workload}', "
            f"Brand = '{brand_pref or 'Any'}', Panel = '{display_type or 'Any'}', "
            f"Min sRGB = {min_srgb}%, DCI-P3 = {dci_p3_only}, Min Hz = {min_refresh_hz}Hz, Res = '{display_resolution or 'Any'}'"
        )

        laptop_rules = HardwareKnowledgeBase.get_laptop_workload_rules(workload)
        min_ram = laptop_rules.get("min_ram_gb", 8)
        if budget < 40000:
            min_ram = 8
        self.log_inference(f"[LAPTOP STEP 2: KB Rules] Searching {len(self.dm.laptops_df)} catalog laptops | Min RAM = {min_ram}GB")

        candidates = self.dm.filter_laptops(
            max_price=budget, brand=brand_pref, min_ram=min_ram,
            display_size=display_size, display_size_max=display_size_max,
            display_type=display_type, min_srgb=min_srgb,
            dci_p3_only=dci_p3_only, min_refresh_hz=min_refresh_hz,
            display_resolution=display_resolution, workload=workload
        )

        if candidates.empty and (min_refresh_hz > 0 or display_resolution):
            self.log_inference("[LAPTOP CONSTRAINT RELAXED] No exact match for resolution/refresh rate; relaxing refresh & resolution filters.")
            candidates = self.dm.filter_laptops(
                max_price=budget, brand=brand_pref, min_ram=min_ram,
                display_size=display_size, display_size_max=display_size_max,
                display_type=display_type, min_srgb=min_srgb,
                dci_p3_only=dci_p3_only, workload=workload
            )

        if candidates.empty and (display_type or min_srgb > 0 or dci_p3_only):
            self.log_inference("[LAPTOP CONSTRAINT RELAXED] Relaxing panel/color-gamut constraint to preserve budget & brand preference.")
            candidates = self.dm.filter_laptops(
                max_price=budget, brand=brand_pref, min_ram=min_ram,
                display_size=display_size, display_size_max=display_size_max,
                workload=workload
            )

        if candidates.empty:
            self.log_inference("[LAPTOP CONSTRAINT RELAXED] Relaxing brand & display filters to show top options within budget.")
            candidates = self.dm.filter_laptops(max_price=budget, min_ram=8, workload=workload)

        if candidates.empty:
            self.log_inference("[LAPTOP FALLBACK] Showing closest entry laptops from catalog.")
            candidates = self.dm.laptops_df.sort_values("price_inr").head(3)

        top_3 = candidates.head(3)
        result_laptops: List[Laptop] = []
        for idx, (_, row) in enumerate(top_3.iterrows(), 1):
            laptop = self.dm.get_laptop_by_id(row["id"])
            result_laptops.append(laptop)
            self.log_inference(
                f"[LAPTOP PICK #{idx}] {laptop.name} — {laptop.display_size_inch}\" {laptop.display_resolution} "
                f"{laptop.display_type} {laptop.refresh_rate_hz}Hz ({laptop.srgb_percent}% sRGB / {laptop.color_gamut}, "
                f"{laptop.brightness_nits} nits) — {_format_inr(laptop.price_inr)}"
            )

        self.log_inference(f"[LAPTOP DONE] Returned {len(result_laptops)} laptop(s) out of {len(self.dm.laptops_df)} catalog models.")
        return result_laptops, list(self.reasoning_trace)

    # -------------------------------------------------------------------
    # NEW: Monitor Recommendation Engine
    # -------------------------------------------------------------------
    def solve_monitor_recommendation(self, budget: float, workload: str = "Gaming",
                                      resolution: Optional[str] = None) -> Tuple[List[Monitor], List[str]]:
        """
        Forward-Chaining Monitor Recommendation:
        Returns top 3 monitors matching budget, workload, and resolution.
        """
        self.reasoning_trace.clear()
        self.log_inference(f"[MONITOR STEP 1] Budget = {_format_inr(budget)}, Workload = '{workload}'")

        # Derive workload key for KB lookup
        workload_key = "Gaming" if "gaming" in workload.lower() else "Productivity"
        if "content" in workload.lower() or "video" in workload.lower():
            workload_key = "ContentCreation"

        if resolution:
            rec = HardwareKnowledgeBase.get_monitor_recommendation(resolution, workload_key)
        else:
            rec = HardwareKnowledgeBase.get_monitor_recommendation("1080p", workload_key)

        panel = rec.get("panel_type", None)
        min_refresh = rec.get("min_refresh_rate_hz", 0)
        size = rec.get("recommended_size_inch", None)
        self.log_inference(f"[MONITOR STEP 2: KB Rules] Recommended panel={panel}, refresh>={min_refresh}Hz, size>={size}\"")

        candidates = self.dm.filter_monitors(
            max_price=budget, size=size, panel_type=panel, min_refresh_rate=min_refresh
        )

        if candidates.empty:
            self.log_inference("[MONITOR CONSTRAINT RELAXED] Relaxing panel type.")
            candidates = self.dm.filter_monitors(max_price=budget, size=size, min_refresh_rate=min_refresh)

        if candidates.empty:
            self.log_inference("[MONITOR CONSTRAINT RELAXED] Relaxing all constraints.")
            candidates = self.dm.filter_monitors(max_price=budget)

        top_3 = candidates.head(3)
        result_monitors: List[Monitor] = []
        for idx, (_, row) in enumerate(top_3.iterrows(), 1):
            monitor = self.dm.get_monitor_by_id(row["id"])
            result_monitors.append(monitor)
            self.log_inference(
                f"[MONITOR PICK #{idx}] {monitor.name} — {monitor.size_inch}\" {monitor.panel_type} "
                f"{monitor.resolution} {monitor.refresh_rate_hz}Hz — {_format_inr(monitor.price_inr)}"
            )

        return result_monitors, list(self.reasoning_trace)

    # -------------------------------------------------------------------
    # NEW: Peripheral (Keyboard + Mouse) Recommendation Engine
    # -------------------------------------------------------------------
    def solve_peripheral_recommendation(self, budget: float,
                                         kb_type: Optional[str] = None,
                                         mouse_dpi: Optional[int] = None) -> Tuple[Dict[str, Any], List[str]]:
        """
        Recommends a keyboard + mouse pair within the given budget.
        Splits budget 55% keyboard / 45% mouse by default.
        """
        self.reasoning_trace.clear()
        self.log_inference(f"[PERIPHERAL STEP 1] Total Budget = {_format_inr(budget)}")

        kb_budget = budget * 0.55
        mouse_budget = budget * 0.45
        self.log_inference(f"[PERIPHERAL STEP 2: Budget Split] Keyboard={_format_inr(kb_budget)}, Mouse={_format_inr(mouse_budget)}")

        # Keyboard selection
        kb_candidates = self.dm.filter_keyboards(max_price=kb_budget, kb_type=kb_type)
        selected_kb = None
        if not kb_candidates.empty:
            kb_row = kb_candidates.iloc[0]
            selected_kb = self.dm.get_keyboard_by_id(kb_row["id"])
            self.log_inference(f"[KEYBOARD PICK] {selected_kb.name} — {selected_kb.kb_type}, {selected_kb.switch_type}, {selected_kb.connectivity} — {_format_inr(selected_kb.price_inr)}")
        else:
            self.log_inference("[KEYBOARD] No keyboard found within budget.")

        # Mouse selection
        min_dpi = mouse_dpi if mouse_dpi else 0
        mouse_candidates = self.dm.filter_mice(max_price=mouse_budget, min_dpi=min_dpi)
        selected_mouse = None
        if not mouse_candidates.empty:
            mouse_row = mouse_candidates.iloc[0]
            selected_mouse = self.dm.get_mouse_by_id(mouse_row["id"])
            self.log_inference(f"[MOUSE PICK] {selected_mouse.name} — {selected_mouse.mouse_type}, {selected_mouse.dpi_max} DPI, {selected_mouse.connectivity} — {_format_inr(selected_mouse.price_inr)}")
        else:
            self.log_inference("[MOUSE] No mouse found within budget.")

        total_spent = 0
        if selected_kb:
            total_spent += selected_kb.price_inr
        if selected_mouse:
            total_spent += selected_mouse.price_inr
        self.log_inference(f"[PERIPHERAL DONE] Total peripheral cost = {_format_inr(total_spent)}")

        return {
            "keyboard": selected_kb,
            "mouse": selected_mouse,
            "total_cost_inr": total_spent
        }, list(self.reasoning_trace)
