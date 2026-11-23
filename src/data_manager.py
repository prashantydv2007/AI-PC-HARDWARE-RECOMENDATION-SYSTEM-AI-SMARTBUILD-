"""
data_manager.py
---------------
Syllabus Mapping:
- Unit 5 (Python): Introduction to NumPy and Pandas
  * DataFrames, Series, reading CSV data (pd.read_csv)
  * loc and iloc accessors
  * Boolean indexing & filtering
  * NumPy numerical arrays and operations
- Unit 2 (AI): Knowledge Acquisition & Fact Storage
All prices strictly in ₹ INR (Indian Rupees).
"""

import os
from typing import List, Optional
import pandas as pd
import numpy as np

from src.models_oop import (
    CPU, GPU, Motherboard, RAM, Storage, PSU, Case,
    Laptop, Monitor, Keyboard, Mouse
)


class HardwareDataManager:
    """
    Manages loading, filtering, and converting hardware CSV datasets using Pandas & NumPy.
    """

    def __init__(self, data_dir: str):
        self.data_dir = data_dir
        self.cpus_df: pd.DataFrame = pd.DataFrame()
        self.gpus_df: pd.DataFrame = pd.DataFrame()
        self.motherboards_df: pd.DataFrame = pd.DataFrame()
        self.rams_df: pd.DataFrame = pd.DataFrame()
        self.storages_df: pd.DataFrame = pd.DataFrame()
        self.psus_df: pd.DataFrame = pd.DataFrame()
        self.cases_df: pd.DataFrame = pd.DataFrame()
        self.templates_df: pd.DataFrame = pd.DataFrame()
        self.laptops_df: pd.DataFrame = pd.DataFrame()
        self.monitors_df: pd.DataFrame = pd.DataFrame()
        self.keyboards_df: pd.DataFrame = pd.DataFrame()
        self.mice_df: pd.DataFrame = pd.DataFrame()

        self.load_all_datasets()

    def load_all_datasets(self) -> None:
        """Reads all CSV datasets using Pandas read_csv (Unit 5)."""
        self.cpus_df = pd.read_csv(os.path.join(self.data_dir, "cpus.csv"))
        self.gpus_df = pd.read_csv(os.path.join(self.data_dir, "gpus.csv"))
        self.motherboards_df = pd.read_csv(os.path.join(self.data_dir, "motherboards.csv"))
        self.rams_df = pd.read_csv(os.path.join(self.data_dir, "rams.csv"))
        self.storages_df = pd.read_csv(os.path.join(self.data_dir, "storages.csv"))
        self.psus_df = pd.read_csv(os.path.join(self.data_dir, "psus.csv"))
        self.cases_df = pd.read_csv(os.path.join(self.data_dir, "cases.csv"))
        self.templates_df = pd.read_csv(os.path.join(self.data_dir, "build_templates.csv"))

        # Prefer expanded 30-laptop catalog with sRGB, color gamut, resolution & nits
        laptop_catalog_path = os.path.join(self.data_dir, "laptops_catalog.csv")
        laptop_fallback_path = os.path.join(self.data_dir, "laptops.csv")
        if os.path.exists(laptop_catalog_path):
            self.laptops_df = pd.read_csv(laptop_catalog_path)
        elif os.path.exists(laptop_fallback_path):
            self.laptops_df = pd.read_csv(laptop_fallback_path)

        for attr, fname in [
            ("monitors_df", "monitors.csv"),
            ("keyboards_df", "keyboards.csv"),
            ("mice_df", "mice.csv"),
        ]:
            path = os.path.join(self.data_dir, fname)
            if os.path.exists(path):
                setattr(self, attr, pd.read_csv(path))

    # -------------------------------------------------------------
    # Pandas & NumPy Filtering (Boolean Indexing + .loc / .iloc)
    # -------------------------------------------------------------
    def filter_cpus_by_budget(self, max_price: float, brand_preference: Optional[str] = None) -> pd.DataFrame:
        mask = self.cpus_df["price_inr"] <= max_price
        if brand_preference and brand_preference.lower() != "any":
            mask = mask & (self.cpus_df["brand"].str.lower() == brand_preference.lower())

        filtered = self.cpus_df.loc[mask].copy()
        if filtered.empty:
            subset = self.cpus_df
            if brand_preference and brand_preference.lower() != "any":
                brand_subset = subset.loc[subset["brand"].str.lower() == brand_preference.lower()]
                if not brand_subset.empty:
                    subset = brand_subset
            cheapest_idx = subset["price_inr"].idxmin()
            filtered = subset.loc[[cheapest_idx]].copy()
        return filtered

    def filter_gpus_by_budget(self, max_price: float, brand_preference: Optional[str] = None) -> pd.DataFrame:
        # Exclude integrated GPU (gpu_0) when searching discrete GPUs
        discrete_df = self.gpus_df.loc[self.gpus_df["id"] != "gpu_0"]
        mask = discrete_df["price_inr"] <= max_price
        if brand_preference and brand_preference.lower() != "any":
            mask = mask & (discrete_df["brand"].str.lower() == brand_preference.lower())

        filtered = discrete_df.loc[mask].copy()
        if filtered.empty:
            subset = discrete_df
            if brand_preference and brand_preference.lower() != "any":
                brand_subset = subset.loc[subset["brand"].str.lower() == brand_preference.lower()]
                if not brand_subset.empty:
                    subset = brand_subset
            filtered = subset.loc[[subset["price_inr"].idxmin()]].copy()
        return filtered

    def filter_motherboards(self, socket: str, max_price: float, ram_type: Optional[str] = None) -> pd.DataFrame:
        mask = (self.motherboards_df["socket"] == socket) & (self.motherboards_df["price_inr"] <= max_price)
        if ram_type:
            mask = mask & (self.motherboards_df["ram_type"] == ram_type)

        filtered = self.motherboards_df.loc[mask].copy()
        if filtered.empty:
            fallback_mask = self.motherboards_df["socket"] == socket
            filtered = self.motherboards_df.loc[fallback_mask].sort_values("price_inr").head(1).copy()
        return filtered

    def filter_rams(self, ram_type: str, min_capacity_gb: int, max_price: float) -> pd.DataFrame:
        mask = (
            (self.rams_df["type"] == ram_type)
            & (self.rams_df["capacity_gb"] >= min_capacity_gb)
            & (self.rams_df["price_inr"] <= max_price)
        )
        filtered = self.rams_df.loc[mask].copy()
        if filtered.empty:
            fallback_mask = (self.rams_df["type"] == ram_type) & (self.rams_df["capacity_gb"] >= min_capacity_gb)
            filtered = self.rams_df.loc[fallback_mask].sort_values("price_inr").head(1).copy()
            if filtered.empty:
                filtered = self.rams_df.loc[self.rams_df["type"] == ram_type].sort_values("price_inr").head(1).copy()
        return filtered

    def filter_psus(self, min_wattage: int, max_price: float) -> pd.DataFrame:
        mask = (self.psus_df["wattage_w"] >= min_wattage) & (self.psus_df["price_inr"] <= max_price)
        filtered = self.psus_df.loc[mask].copy()
        if filtered.empty:
            filtered = self.psus_df.loc[self.psus_df["wattage_w"] >= min_wattage].sort_values("price_inr").head(1).copy()
        if filtered.empty:
            filtered = self.psus_df.sort_values("wattage_w", ascending=False).head(1).copy()
        return filtered

    def filter_storages(self, min_capacity_gb: int, max_price: float) -> pd.DataFrame:
        mask = (self.storages_df["capacity_gb"] >= min_capacity_gb) & (self.storages_df["price_inr"] <= max_price)
        filtered = self.storages_df.loc[mask].copy()
        if filtered.empty:
            filtered = self.storages_df.sort_values("price_inr").head(1).copy()
        return filtered

    def filter_laptops(self, max_price: float, brand: Optional[str] = None,
                       min_ram: int = 8, display_size: Optional[float] = None,
                       display_size_max: Optional[float] = None,
                       display_type: Optional[str] = None,
                       min_srgb: float = 0.0,
                       dci_p3_only: bool = False,
                       min_refresh_hz: int = 0,
                       display_resolution: Optional[str] = None,
                       workload: str = "Gaming") -> pd.DataFrame:
        if self.laptops_df.empty:
            return pd.DataFrame()
        df = self.laptops_df.copy()
        mask = (df["price_inr"] <= max_price * 1.08) & (df["ram_gb"] >= min_ram)
        if brand and brand.lower() != "any":
            mask = mask & (df["brand"].str.lower() == brand.lower())
        if display_size:
            mask = mask & (df["display_size_inch"] >= display_size)
        if display_size_max:
            mask = mask & (df["display_size_inch"] <= display_size_max)
        if display_type and display_type.lower() != "any":
            dt_u = display_type.upper()
            if dt_u == "OLED / AMOLED":
                mask = mask & (df["display_type"].str.upper().str.contains("OLED"))
            elif dt_u == "IPS":
                mask = mask & (df["display_type"].str.upper().str.contains("IPS"))
            else:
                mask = mask & (df["display_type"].str.upper().str.contains(dt_u))
        if min_srgb and "srgb_percent" in df.columns:
            mask = mask & (df["srgb_percent"] >= min_srgb)
        if dci_p3_only and "color_gamut" in df.columns:
            mask = mask & (df["color_gamut"].str.upper().str.contains("DCI-P3"))
        if min_refresh_hz and "refresh_rate_hz" in df.columns:
            mask = mask & (df["refresh_rate_hz"] >= min_refresh_hz)
        if display_resolution and display_resolution.lower() != "any" and "display_resolution" in df.columns:
            res_u = display_resolution.upper()
            if "FHD" in res_u:
                mask = mask & (df["display_resolution"].str.upper().str.contains("FHD|WUXGA"))
            elif "QHD" in res_u or "2.5K" in res_u or "2K" in res_u:
                mask = mask & (df["display_resolution"].str.upper().str.contains("QHD|2.5K|2.8K|3K|4K"))
            elif "2.8K" in res_u or "3K" in res_u or "4K" in res_u:
                mask = mask & (df["display_resolution"].str.upper().str.contains("2.8K|3K|4K"))

        filtered = df.loc[mask].copy()
        if filtered.empty:
            return filtered

        score_col = "gaming_score" if "gaming" in workload.lower() else "productivity_score"
        scores = filtered[score_col].to_numpy(dtype=float)
        prices = np.maximum(filtered["price_inr"].to_numpy(dtype=float), 1.0)
        budget_fit = np.clip(prices / max(max_price, 1.0), 0.0, 1.0)
        filtered["ai_utility"] = (scores * 0.85) + (budget_fit * 15.0)
        return filtered.sort_values(by=["ai_utility", score_col], ascending=[False, False])

    def get_laptop_comparison(self, laptop_ids: List[str]) -> pd.DataFrame:
        if self.laptops_df.empty or not laptop_ids:
            return pd.DataFrame()
        subset = self.laptops_df.loc[self.laptops_df["id"].isin(laptop_ids)].copy()
        cols = [c for c in [
            "name", "price_inr", "processor", "gpu", "ram_gb", "display_size_inch",
            "display_type", "display_resolution", "refresh_rate_hz", "srgb_percent",
            "color_gamut", "brightness_nits", "battery_wh", "weight_kg"
        ] if c in subset.columns]
        return subset[cols]

    def filter_monitors(self, max_price: float, size: Optional[float] = None,
                        panel_type: Optional[str] = None, min_refresh_rate: int = 0) -> pd.DataFrame:
        if self.monitors_df.empty:
            return pd.DataFrame()
        df = self.monitors_df.copy()
        mask = (df["price_inr"] <= max_price) & (df["refresh_rate_hz"] >= min_refresh_rate)
        if size:
            mask = mask & (df["size_inch"] >= size)
        if panel_type and panel_type.lower() != "any":
            mask = mask & (df["panel_type"].str.upper() == panel_type.upper())
        filtered = df.loc[mask].sort_values(by=["refresh_rate_hz", "price_inr"], ascending=[False, True])
        return filtered

    def filter_keyboards(self, max_price: float, kb_type: Optional[str] = None) -> pd.DataFrame:
        if self.keyboards_df.empty:
            return pd.DataFrame()
        df = self.keyboards_df.copy()
        mask = df["price_inr"] <= max_price
        if kb_type and kb_type.lower() != "any":
            mask = mask & (df["kb_type"].str.lower() == kb_type.lower())
        filtered = df.loc[mask].sort_values("price_inr", ascending=False)
        if filtered.empty:
            filtered = df.sort_values("price_inr").head(1)
        return filtered

    def filter_mice(self, max_price: float, min_dpi: int = 0) -> pd.DataFrame:
        if self.mice_df.empty:
            return pd.DataFrame()
        df = self.mice_df.copy()
        mask = (df["price_inr"] <= max_price) & (df["dpi_max"] >= min_dpi)
        filtered = df.loc[mask].sort_values("dpi_max", ascending=False)
        if filtered.empty:
            filtered = df.sort_values("price_inr").head(1)
        return filtered

    # -------------------------------------------------------------
    # Object Instantiation (Pandas Row -> OOP Class Instance)
    # -------------------------------------------------------------
    def get_cpu_by_id(self, cpu_id: str) -> CPU:
        row = self.cpus_df.loc[self.cpus_df["id"] == cpu_id].iloc[0]
        return CPU(
            item_id=row["id"], name=row["name"], brand=row["brand"],
            cores=row["cores"], threads=row["threads"],
            base_clock_ghz=row["base_clock_ghz"], boost_clock_ghz=row["boost_clock_ghz"],
            socket=row["socket"], tdp_w=row["tdp_w"], benchmark_score=row["benchmark_score"],
            gaming_score=row["gaming_score"], productivity_score=row["productivity_score"],
            price_inr=row["price_inr"], has_igpu=row["has_igpu"],
            buy_link_amazon=row.get("buy_link_amazon", ""),
            buy_link_flipkart=row.get("buy_link_flipkart", "")
        )

    def get_gpu_by_id(self, gpu_id: str) -> GPU:
        row = self.gpus_df.loc[self.gpus_df["id"] == gpu_id].iloc[0]
        return GPU(
            item_id=row["id"], name=row["name"], brand=row["brand"],
            vram_gb=row["vram_gb"], vram_type=row["vram_type"], tdp_w=row["tdp_w"],
            benchmark_score=row["benchmark_score"], gaming_score=row["gaming_score"],
            ml_score=row["ml_score"], resolution_target=row["resolution_target"],
            price_inr=row["price_inr"],
            buy_link_amazon=row.get("buy_link_amazon", ""),
            buy_link_flipkart=row.get("buy_link_flipkart", "")
        )

    def get_motherboard_by_id(self, mb_id: str) -> Motherboard:
        row = self.motherboards_df.loc[self.motherboards_df["id"] == mb_id].iloc[0]
        return Motherboard(
            item_id=row["id"], name=row["name"], brand=row["brand"],
            socket=row["socket"], chipset=row["chipset"], ram_type=row["ram_type"],
            max_ram_gb=row["max_ram_gb"], ram_slots=row["ram_slots"],
            form_factor=row["form_factor"], pcie_gen=row["pcie_gen"],
            price_inr=row["price_inr"],
            buy_link_amazon=row.get("buy_link_amazon", ""),
            buy_link_flipkart=row.get("buy_link_flipkart", "")
        )

    def get_ram_by_id(self, ram_id: str) -> RAM:
        row = self.rams_df.loc[self.rams_df["id"] == ram_id].iloc[0]
        return RAM(
            item_id=row["id"], name=row["name"], brand=row["brand"],
            capacity_gb=row["capacity_gb"], ram_type=row["type"],
            speed_mhz=row["speed_mhz"], modules=row["modules"],
            cas_latency=row["cas_latency"], price_inr=row["price_inr"],
            buy_link_amazon=row.get("buy_link_amazon", ""),
            buy_link_flipkart=row.get("buy_link_flipkart", "")
        )

    def get_storage_by_id(self, ssd_id: str) -> Storage:
        row = self.storages_df.loc[self.storages_df["id"] == ssd_id].iloc[0]
        return Storage(
            item_id=row["id"], name=row["name"], brand=row["brand"],
            storage_type=row["type"], form_factor=row["form_factor"],
            capacity_gb=row["capacity_gb"], read_speed_mbps=row["read_speed_mbps"],
            write_speed_mbps=row["write_speed_mbps"], price_inr=row["price_inr"],
            buy_link_amazon=row.get("buy_link_amazon", ""),
            buy_link_flipkart=row.get("buy_link_flipkart", "")
        )

    def get_psu_by_id(self, psu_id: str) -> PSU:
        row = self.psus_df.loc[self.psus_df["id"] == psu_id].iloc[0]
        return PSU(
            item_id=row["id"], name=row["name"], brand=row["brand"],
            wattage_w=row["wattage_w"], efficiency_rating=row["efficiency_rating"],
            modularity=row["modularity"], price_inr=row["price_inr"],
            buy_link_amazon=row.get("buy_link_amazon", ""),
            buy_link_flipkart=row.get("buy_link_flipkart", "")
        )

    def get_case_by_id(self, case_id: str) -> Case:
        row = self.cases_df.loc[self.cases_df["id"] == case_id].iloc[0]
        return Case(
            item_id=row["id"], name=row["name"], brand=row["brand"],
            form_factor=row["form_factor"], max_gpu_len_mm=row["max_gpu_len_mm"],
            included_fans=row["included_fans"], price_inr=row["price_inr"]
        )

    def get_laptop_by_id(self, lap_id: str) -> Laptop:
        row = self.laptops_df.loc[self.laptops_df["id"] == lap_id].iloc[0]
        return Laptop(
            item_id=row["id"], name=row["name"], brand=row["brand"],
            processor=row["processor"], gpu=row["gpu"], ram_gb=row["ram_gb"],
            storage_gb=row["storage_gb"], display_size_inch=row["display_size_inch"],
            display_type=row["display_type"], refresh_rate_hz=row["refresh_rate_hz"],
            battery_wh=row["battery_wh"], weight_kg=row["weight_kg"],
            gaming_score=row["gaming_score"], productivity_score=row["productivity_score"],
            price_inr=row["price_inr"], role=row.get("role", "Recommended"),
            display_resolution=row.get("display_resolution", "FHD (1920x1080)"),
            srgb_percent=float(row.get("srgb_percent", 100.0)),
            color_gamut=row.get("color_gamut", "100% sRGB"),
            brightness_nits=int(row.get("brightness_nits", 300)),
            buy_link_amazon=row.get("buy_link_amazon", ""),
            buy_link_flipkart=row.get("buy_link_flipkart", "")
        )

    def get_monitor_by_id(self, mon_id: str) -> Monitor:
        row = self.monitors_df.loc[self.monitors_df["id"] == mon_id].iloc[0]
        return Monitor(
            item_id=row["id"], name=row["name"], brand=row["brand"],
            size_inch=row["size_inch"], panel_type=row["panel_type"],
            resolution=row["resolution"], refresh_rate_hz=row["refresh_rate_hz"],
            response_time_ms=row["response_time_ms"], price_inr=row["price_inr"],
            buy_link_amazon=row.get("buy_link_amazon", ""),
            buy_link_flipkart=row.get("buy_link_flipkart", "")
        )

    def get_keyboard_by_id(self, kb_id: str) -> Keyboard:
        row = self.keyboards_df.loc[self.keyboards_df["id"] == kb_id].iloc[0]
        return Keyboard(
            item_id=row["id"], name=row["name"], brand=row["brand"],
            kb_type=row["kb_type"], switch_type=row["switch_type"],
            connectivity=row["connectivity"], price_inr=row["price_inr"],
            buy_link_amazon=row.get("buy_link_amazon", ""),
            buy_link_flipkart=row.get("buy_link_flipkart", "")
        )

    def get_mouse_by_id(self, ms_id: str) -> Mouse:
        row = self.mice_df.loc[self.mice_df["id"] == ms_id].iloc[0]
        return Mouse(
            item_id=row["id"], name=row["name"], brand=row["brand"],
            mouse_type=row["mouse_type"], dpi_max=row["dpi_max"],
            connectivity=row["connectivity"], price_inr=row["price_inr"],
            buy_link_amazon=row.get("buy_link_amazon", ""),
            buy_link_flipkart=row.get("buy_link_flipkart", "")
        )
