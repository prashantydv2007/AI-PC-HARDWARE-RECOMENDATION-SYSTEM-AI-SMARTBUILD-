"""
recommender_ai.py
-----------------
Syllabus Mapping:
- Scikit-learn (Machine Learning): Nearest Neighbors (KNN), Min-Max Normalization, Feature Vectorization
- AI Unit 1: Heuristic Search & Best-First Matching
- AI Unit 5: Hybrid Intelligent Architecture (combining ML pattern recognition with Rule-Based Expert Systems)
"""

from typing import Dict, Any, List, Tuple, Optional
import numpy as np
import pandas as pd
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import MinMaxScaler

from src.models_oop import PCBuild, Laptop, Monitor, Keyboard, Mouse
from src.data_manager import HardwareDataManager
from src.inference_engine import InferenceEngine, _format_inr


class HybridPCRecommender:
    """
    Hybrid AI Recommender combining:
    1. Machine Learning (KNN / Nearest Neighbors) to learn the optimal hardware archetype from prior benchmarks.
    2. Forward Chaining Inference Engine for hard constraint satisfaction (socket, memory, power).
    All prices in ₹ (INR).
    """

    WORKLOAD_ENCODING: Dict[str, float] = {
        "Gaming": 1.0,
        "Machine Learning / AI": 2.0,
        "Content Creation / Video Editing": 3.0,
        "Software Development / Data Science": 4.0,
        "Office / General Productivity": 5.0
    }

    RESOLUTION_ENCODING: Dict[str, float] = {
        "1080p": 1.0,
        "1440p": 2.0,
        "4K": 3.0
    }

    @staticmethod
    def _encode_workload(workload: str) -> float:
        w = str(workload).lower()
        if "gaming" in w:
            return 1.0
        if "machine" in w or "ai" in w or "learning" in w:
            return 2.0
        if "content" in w or "video" in w or "edit" in w:
            return 3.0
        if "dev" in w or "data" in w or "coding" in w:
            return 4.0
        return 5.0

    def __init__(self, data_manager: HardwareDataManager):
        self.dm = data_manager
        self.engine = InferenceEngine(data_manager)
        self.scaler = MinMaxScaler()
        self.knn_model = NearestNeighbors(n_neighbors=1, metric="euclidean")
        self._train_knn_archetype_model()

    def _train_knn_archetype_model(self) -> None:
        """
        Trains a K-Nearest Neighbors model on curated build templates using Scikit-Learn.
        Features: [Normalized Budget (₹ INR), Workload Index, Resolution Target]
        """
        df = self.dm.templates_df.copy()

        # Feature Extraction
        features = []
        for _, row in df.iterrows():
            workload_val = self._encode_workload(row["primary_usecase"])
            res_val = self.RESOLUTION_ENCODING.get(str(row["resolution_target"]).strip(), 1.0)
            features.append([float(row["target_budget_inr"]), workload_val, res_val])

        X = np.array(features)
        X_scaled = self.scaler.fit_transform(X)
        self.knn_model.fit(X_scaled)

    def find_nearest_benchmark_template(self, budget: float, workload: str, resolution: str) -> Dict[str, Any]:
        """
        Uses Scikit-Learn NearestNeighbors to find the closest reference configuration.
        Budget in ₹ INR.
        """
        workload_val = self._encode_workload(workload)
        res_val = self.RESOLUTION_ENCODING.get(str(resolution).strip(), 1.0)

        query = np.array([[budget, workload_val, res_val]])
        query_scaled = self.scaler.transform(query)

        distances, indices = self.knn_model.kneighbors(query_scaled)
        best_match_idx = indices[0][0]
        similarity_score = round(max(0.0, (1.0 - distances[0][0] / np.sqrt(3.0)) * 100.0), 1)

        template_row = self.dm.templates_df.iloc[best_match_idx]
        return {
            "template_name": template_row["build_name"],
            "target_budget_inr": template_row["target_budget_inr"],
            "similarity_percentage": similarity_score,
            "cpu_id": template_row["cpu_id"],
            "gpu_id": template_row["gpu_id"],
            "mb_id": template_row["mb_id"],
            "ram_id": template_row["ram_id"],
            "ssd_id": template_row["ssd_id"],
            "psu_id": template_row["psu_id"],
            "case_id": template_row["case_id"]
        }

    def recommend(self, 
                  budget: float, 
                  workload: str = "Gaming", 
                  resolution: str = "1080p", 
                  cpu_brand_pref: str = "Any", 
                  gpu_brand_pref: str = "Any") -> Dict[str, Any]:
        """
        Executes hybrid recommendation for Desktop PC Build:
        1. KNN retrieves the closest archetype template.
        2. Inference engine optimizes parts to user's exact budget and satisfies all constraints.
        3. Returns the synthesized result with explainability logs.
        Budget in ₹ INR.
        """
        # ML Step
        archetype = self.find_nearest_benchmark_template(budget, workload, resolution)
        
        # Expert System Step
        recommended_build, reasoning_trace = self.engine.solve_recommendation(
            budget=budget,
            workload=workload,
            resolution=resolution,
            cpu_brand_pref=cpu_brand_pref,
            gpu_brand_pref=gpu_brand_pref
        )

        return {
            "build": recommended_build,
            "reasoning_trace": reasoning_trace,
            "ml_archetype": archetype,
            "performance_scores": recommended_build.calculate_scores(),
            "compatibility_passed": recommended_build.is_compatible,
            "compatibility_log": recommended_build.compatibility_log
        }

    # -------------------------------------------------------------------
    # NEW: Laptop Recommendation
    # -------------------------------------------------------------------
    def recommend_laptop(self, budget: float, workload: str = "Gaming",
                         brand_pref: Optional[str] = None,
                         display_size: Optional[float] = None,
                         display_size_max: Optional[float] = None,
                         display_type: Optional[str] = None,
                         min_srgb: float = 0.0,
                         dci_p3_only: bool = False,
                         min_refresh_hz: int = 0,
                         display_resolution: Optional[str] = None) -> Dict[str, Any]:
        """
        Returns a dict with top 3 laptops, comparison table, and reasoning trace.
        Budget in ₹ INR.
        """
        top_laptops, reasoning = self.engine.solve_laptop_recommendation(
            budget=budget, workload=workload, brand_pref=brand_pref,
            display_size=display_size, display_size_max=display_size_max,
            display_type=display_type, min_srgb=min_srgb,
            dci_p3_only=dci_p3_only, min_refresh_hz=min_refresh_hz,
            display_resolution=display_resolution
        )

        laptop_ids = [lp.item_id for lp in top_laptops]
        comparison_df = self.dm.get_laptop_comparison(laptop_ids)

        return {
            "top_laptops": top_laptops,
            "comparison_table": comparison_df,
            "reasoning_trace": reasoning,
            "budget_inr": budget,
            "workload": workload
        }

    # -------------------------------------------------------------------
    # NEW: Peripheral Recommendation (Monitor + Keyboard + Mouse)
    # -------------------------------------------------------------------
    def recommend_peripherals(self, monitor_needed: bool = True,
                              kb_needed: bool = True,
                              mouse_needed: bool = True,
                              budgets: Optional[Dict[str, float]] = None,
                              prefs: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Returns a dict with recommended monitor, keyboard, mouse picks.
        budgets: {"monitor": 15000, "keyboard": 3000, "mouse": 2000} (₹ INR)
        prefs: {"workload": "Gaming", "resolution": "1080p", "kb_type": "Mechanical", "mouse_dpi": 12000}
        """
        if budgets is None:
            budgets = {"monitor": 20000, "keyboard": 3000, "mouse": 2000}
        if prefs is None:
            prefs = {}

        result: Dict[str, Any] = {
            "monitor": None,
            "keyboard": None,
            "mouse": None,
            "reasoning_traces": {},
            "total_cost_inr": 0
        }

        workload = prefs.get("workload", "Gaming")
        total = 0

        # Monitor
        if monitor_needed:
            monitors, mon_trace = self.engine.solve_monitor_recommendation(
                budget=budgets.get("monitor", 20000),
                workload=workload,
                resolution=prefs.get("resolution", None)
            )
            if monitors:
                result["monitor"] = monitors[0]
                total += monitors[0].price_inr
            result["reasoning_traces"]["monitor"] = mon_trace

        # Keyboard + Mouse
        if kb_needed or mouse_needed:
            kb_budget = budgets.get("keyboard", 3000) if kb_needed else 0
            mouse_budget = budgets.get("mouse", 2000) if mouse_needed else 0
            peripheral_budget = kb_budget + mouse_budget

            peripherals, peri_trace = self.engine.solve_peripheral_recommendation(
                budget=peripheral_budget,
                kb_type=prefs.get("kb_type", None),
                mouse_dpi=prefs.get("mouse_dpi", None)
            )
            if kb_needed and peripherals.get("keyboard"):
                result["keyboard"] = peripherals["keyboard"]
                total += peripherals["keyboard"].price_inr
            if mouse_needed and peripherals.get("mouse"):
                result["mouse"] = peripherals["mouse"]
                total += peripherals["mouse"].price_inr
            result["reasoning_traces"]["peripherals"] = peri_trace

        result["total_cost_inr"] = total
        return result
