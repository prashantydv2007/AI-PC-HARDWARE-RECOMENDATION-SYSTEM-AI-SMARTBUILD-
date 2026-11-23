"""
models_oop.py
-------------
Syllabus Mapping:
- Unit 4 (Python): Object Oriented Programming (Classes, Constructors __init__,
  Encapsulation with private attributes, Inheritance, Method Overriding / Polymorphism)
- Unit 2 (AI): Knowledge Representation (Frames / Object-Attribute-Value representations)
All prices strictly in ₹ INR (Indian Rupees).
"""

from typing import Dict, Any, List, Optional


def _default_amazon_url(query: str) -> str:
    return f"https://www.amazon.in/s?k={query.replace(' ', '+')}"


def _default_flipkart_url(query: str) -> str:
    return f"https://www.flipkart.com/search?q={query.replace(' ', '+')}"


class HardwareComponent:
    """Base class for all PC & Laptop hardware components (Unit 4: OOP Inheritance & Encapsulation)."""

    def __init__(self, item_id: str, name: str, brand: str, price_inr: float,
                 tdp_w: int = 0, benchmark_score: float = 0.0,
                 buy_link_amazon: str = "", buy_link_flipkart: str = ""):
        self.item_id: str = str(item_id)
        self.name: str = str(name)
        self.brand: str = str(brand)
        self.__price_inr: float = float(price_inr)  # Private attribute (Encapsulation)
        self.tdp_w: int = int(tdp_w)
        self.benchmark_score: float = float(benchmark_score)
        self.buy_link_amazon: str = str(buy_link_amazon) if buy_link_amazon else _default_amazon_url(self.name)
        self.buy_link_flipkart: str = str(buy_link_flipkart) if buy_link_flipkart else _default_flipkart_url(self.name)

    @property
    def price_inr(self) -> float:
        """Encapsulated getter property for component price in ₹ INR."""
        return self.__price_inr

    def get_price(self) -> float:
        """Encapsulated getter method for component price in ₹ INR."""
        return self.__price_inr

    def get_display_info(self) -> str:
        """Polymorphic display method overridden by derived hardware classes."""
        return f"{self.name} ({self.brand}) — ₹{self.__price_inr:,.0f}"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.item_id,
            "name": self.name,
            "brand": self.brand,
            "price_inr": self.__price_inr,
            "tdp_w": self.tdp_w,
            "benchmark_score": self.benchmark_score
        }

    def __repr__(self) -> str:
        return f"<{self.__class__.__name__}: {self.name} (₹{self.__price_inr:,.0f})>"


class CPU(HardwareComponent):
    """Derived class representing Central Processing Unit."""

    def __init__(self, item_id: str, name: str, brand: str, cores: int, threads: int,
                 base_clock_ghz: float, boost_clock_ghz: float, socket: str, tdp_w: int,
                 benchmark_score: float, gaming_score: float, productivity_score: float,
                 price_inr: float, has_igpu: bool,
                 buy_link_amazon: str = "", buy_link_flipkart: str = ""):
        super().__init__(item_id, name, brand, price_inr, tdp_w, benchmark_score,
                         buy_link_amazon, buy_link_flipkart)
        self.cores: int = int(cores)
        self.threads: int = int(threads)
        self.base_clock_ghz: float = float(base_clock_ghz)
        self.boost_clock_ghz: float = float(boost_clock_ghz)
        self.socket: str = str(socket)
        self.gaming_score: float = float(gaming_score)
        self.productivity_score: float = float(productivity_score)
        self.has_igpu: bool = bool(int(has_igpu))

    def get_display_info(self) -> str:
        return f"{self.cores}C/{self.threads}T · {self.boost_clock_ghz} GHz Boost · Socket {self.socket} · {self.tdp_w}W TDP"

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "cores": self.cores, "threads": self.threads, "socket": self.socket,
            "gaming_score": self.gaming_score, "productivity_score": self.productivity_score,
            "has_igpu": self.has_igpu
        })
        return data


class GPU(HardwareComponent):
    """Derived class representing Graphics Processing Unit."""

    def __init__(self, item_id: str, name: str, brand: str, vram_gb: int, vram_type: str,
                 tdp_w: int, benchmark_score: float, gaming_score: float, ml_score: float,
                 resolution_target: str, price_inr: float,
                 buy_link_amazon: str = "", buy_link_flipkart: str = ""):
        super().__init__(item_id, name, brand, price_inr, tdp_w, benchmark_score,
                         buy_link_amazon, buy_link_flipkart)
        self.vram_gb: int = int(vram_gb)
        self.vram_type: str = str(vram_type)
        self.gaming_score: float = float(gaming_score)
        self.ml_score: float = float(ml_score)
        self.resolution_target: str = str(resolution_target)

    def get_display_info(self) -> str:
        return f"{self.vram_gb}GB {self.vram_type} · Target {self.resolution_target} · {self.tdp_w}W TDP"

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "vram_gb": self.vram_gb, "gaming_score": self.gaming_score,
            "ml_score": self.ml_score, "resolution_target": self.resolution_target
        })
        return data


class Motherboard(HardwareComponent):
    """Derived class representing Motherboard."""

    def __init__(self, item_id: str, name: str, brand: str, socket: str, chipset: str,
                 ram_type: str, max_ram_gb: int, ram_slots: int, form_factor: str,
                 pcie_gen: float, price_inr: float,
                 buy_link_amazon: str = "", buy_link_flipkart: str = ""):
        super().__init__(item_id, name, brand, price_inr, tdp_w=25, benchmark_score=0.0,
                         buy_link_amazon=buy_link_amazon, buy_link_flipkart=buy_link_flipkart)
        self.socket: str = str(socket)
        self.chipset: str = str(chipset)
        self.ram_type: str = str(ram_type)
        self.max_ram_gb: int = int(max_ram_gb)
        self.ram_slots: int = int(ram_slots)
        self.form_factor: str = str(form_factor)
        self.pcie_gen: float = float(pcie_gen)

    def get_display_info(self) -> str:
        return f"Socket {self.socket} · {self.chipset} · {self.ram_type} · {self.form_factor} · PCIe {self.pcie_gen}"


class RAM(HardwareComponent):
    """Derived class representing Random Access Memory."""

    def __init__(self, item_id: str, name: str, brand: str, capacity_gb: int,
                 ram_type: str, speed_mhz: int, modules: str, cas_latency: str, price_inr: float,
                 buy_link_amazon: str = "", buy_link_flipkart: str = ""):
        super().__init__(item_id, name, brand, price_inr, tdp_w=10, benchmark_score=float(speed_mhz),
                         buy_link_amazon=buy_link_amazon, buy_link_flipkart=buy_link_flipkart)
        self.capacity_gb: int = int(capacity_gb)
        self.ram_type: str = str(ram_type)
        self.speed_mhz: int = int(speed_mhz)
        self.modules: str = str(modules)
        self.cas_latency: str = str(cas_latency)

    def get_display_info(self) -> str:
        return f"{self.capacity_gb}GB ({self.modules}) · {self.ram_type}-{self.speed_mhz} · {self.cas_latency}"


class Storage(HardwareComponent):
    """Derived class representing SSD / Storage."""

    def __init__(self, item_id: str, name: str, brand: str, storage_type: str,
                 form_factor: str, capacity_gb: int, read_speed_mbps: int,
                 write_speed_mbps: int, price_inr: float,
                 buy_link_amazon: str = "", buy_link_flipkart: str = ""):
        super().__init__(item_id, name, brand, price_inr, tdp_w=5, benchmark_score=float(read_speed_mbps),
                         buy_link_amazon=buy_link_amazon, buy_link_flipkart=buy_link_flipkart)
        self.storage_type: str = str(storage_type)
        self.form_factor: str = str(form_factor)
        self.capacity_gb: int = int(capacity_gb)
        self.read_speed_mbps: int = int(read_speed_mbps)
        self.write_speed_mbps: int = int(write_speed_mbps)

    def get_display_info(self) -> str:
        return f"{self.capacity_gb}GB {self.storage_type} · Read {self.read_speed_mbps:,} MB/s · {self.form_factor}"


class PSU(HardwareComponent):
    """Derived class representing Power Supply Unit."""

    def __init__(self, item_id: str, name: str, brand: str, wattage_w: int,
                 efficiency_rating: str, modularity: str, price_inr: float,
                 buy_link_amazon: str = "", buy_link_flipkart: str = ""):
        super().__init__(item_id, name, brand, price_inr, tdp_w=0, benchmark_score=float(wattage_w),
                         buy_link_amazon=buy_link_amazon, buy_link_flipkart=buy_link_flipkart)
        self.wattage_w: int = int(wattage_w)
        self.efficiency_rating: str = str(efficiency_rating)
        self.modularity: str = str(modularity)

    def get_display_info(self) -> str:
        return f"{self.wattage_w}W · {self.efficiency_rating} · {self.modularity}"


class Case(HardwareComponent):
    """Derived class representing PC Chassis / Cabinet."""

    def __init__(self, item_id: str, name: str, brand: str, form_factor: str,
                 max_gpu_len_mm: int, included_fans: int, price_inr: float,
                 buy_link_amazon: str = "", buy_link_flipkart: str = ""):
        super().__init__(item_id, name, brand, price_inr, tdp_w=0, benchmark_score=0.0,
                         buy_link_amazon=buy_link_amazon, buy_link_flipkart=buy_link_flipkart)
        self.form_factor: str = str(form_factor)
        self.max_gpu_len_mm: int = int(max_gpu_len_mm)
        self.included_fans: int = int(included_fans)

    def get_display_info(self) -> str:
        return f"{self.form_factor} · Max GPU {self.max_gpu_len_mm}mm · {self.included_fans} Included Fans"


class Laptop(HardwareComponent):
    """Derived class representing a Laptop configuration with rich display specs."""

    def __init__(self, item_id: str, name: str, brand: str, processor: str, gpu: str,
                 ram_gb: int, storage_gb: int, display_size_inch: float, display_type: str,
                 refresh_rate_hz: int, battery_wh: int, weight_kg: float,
                 gaming_score: float, productivity_score: float, price_inr: float,
                 role: str = "Recommended Pick",
                 display_resolution: str = "FHD (1920x1080)",
                 srgb_percent: float = 100.0,
                 color_gamut: str = "100% sRGB",
                 brightness_nits: int = 300,
                 buy_link_amazon: str = "", buy_link_flipkart: str = ""):
        super().__init__(item_id, name, brand, price_inr, tdp_w=0,
                         benchmark_score=(float(gaming_score) + float(productivity_score)) / 2.0,
                         buy_link_amazon=buy_link_amazon, buy_link_flipkart=buy_link_flipkart)
        self.processor: str = str(processor)
        self.gpu: str = str(gpu)
        self.ram_gb: int = int(ram_gb)
        self.storage_gb: int = int(storage_gb)
        self.display_size_inch: float = float(display_size_inch)
        self.display_type: str = str(display_type)
        self.display_resolution: str = str(display_resolution)
        self.refresh_rate_hz: int = int(refresh_rate_hz)
        self.srgb_percent: float = float(srgb_percent)
        self.color_gamut: str = str(color_gamut)
        self.brightness_nits: int = int(brightness_nits)
        self.battery_wh: int = int(battery_wh)
        self.weight_kg: float = float(weight_kg)
        self.gaming_score: float = float(gaming_score)
        self.productivity_score: float = float(productivity_score)
        self.role: str = str(role)

    def get_display_info(self) -> str:
        return (
            f"{self.display_size_inch}\" {self.display_resolution} {self.display_type} "
            f"{self.refresh_rate_hz}Hz · {self.srgb_percent:g}% sRGB ({self.color_gamut}) · {self.brightness_nits} nits"
        )


class Monitor(HardwareComponent):
    """Derived class representing a PC Display Monitor."""

    def __init__(self, item_id: str, name: str, brand: str, size_inch: float,
                 panel_type: str, resolution: str, refresh_rate_hz: int,
                 response_time_ms: int, price_inr: float,
                 buy_link_amazon: str = "", buy_link_flipkart: str = ""):
        super().__init__(item_id, name, brand, price_inr, tdp_w=35, benchmark_score=float(refresh_rate_hz),
                         buy_link_amazon=buy_link_amazon, buy_link_flipkart=buy_link_flipkart)
        self.size_inch: float = float(size_inch)
        self.panel_type: str = str(panel_type)
        self.resolution: str = str(resolution)
        self.refresh_rate_hz: int = int(refresh_rate_hz)
        self.response_time_ms: int = int(response_time_ms)

    def get_display_info(self) -> str:
        return f"{self.size_inch}\" {self.resolution} {self.panel_type} · {self.refresh_rate_hz}Hz · {self.response_time_ms}ms"


class Keyboard(HardwareComponent):
    """Derived class representing a Keyboard."""

    def __init__(self, item_id: str, name: str, brand: str, kb_type: str,
                 switch_type: str, connectivity: str, price_inr: float,
                 buy_link_amazon: str = "", buy_link_flipkart: str = ""):
        super().__init__(item_id, name, brand, price_inr, tdp_w=0, benchmark_score=0.0,
                         buy_link_amazon=buy_link_amazon, buy_link_flipkart=buy_link_flipkart)
        self.kb_type: str = str(kb_type)
        self.switch_type: str = str(switch_type)
        self.connectivity: str = str(connectivity)

    def get_display_info(self) -> str:
        return f"{self.kb_type} · {self.switch_type} · {self.connectivity}"


class Mouse(HardwareComponent):
    """Derived class representing a Mouse."""

    def __init__(self, item_id: str, name: str, brand: str, mouse_type: str,
                 dpi_max: int, connectivity: str, price_inr: float,
                 buy_link_amazon: str = "", buy_link_flipkart: str = ""):
        super().__init__(item_id, name, brand, price_inr, tdp_w=0, benchmark_score=float(dpi_max),
                         buy_link_amazon=buy_link_amazon, buy_link_flipkart=buy_link_flipkart)
        self.mouse_type: str = str(mouse_type)
        self.dpi_max: int = int(dpi_max)
        self.connectivity: str = str(connectivity)

    def get_display_info(self) -> str:
        return f"{self.mouse_type} · Up to {self.dpi_max:,} DPI · {self.connectivity}"


class PCBuild:
    """
    Encapsulates a complete PC system configuration with AI Constraint Satisfaction
    verification and multi-domain performance indices.
    """

    def __init__(self, cpu: CPU, gpu: GPU, motherboard: Motherboard,
                 ram: RAM, storage: Storage, psu: PSU, pc_case: Optional[Case] = None):
        self.cpu: CPU = cpu
        self.gpu: GPU = gpu
        self.motherboard: Motherboard = motherboard
        self.ram: RAM = ram
        self.storage: Storage = storage
        self.psu: PSU = psu
        self.case: Optional[Case] = pc_case
        self.compatibility_log: List[str] = []
        self.is_compatible: bool = self.verify_compatibility()

    @property
    def total_cost(self) -> float:
        """Compute total PC build price in ₹ INR."""
        cost = (self.cpu.price_inr + self.gpu.price_inr + self.motherboard.price_inr +
                self.ram.price_inr + self.storage.price_inr + self.psu.price_inr)
        if self.case:
            cost += self.case.price_inr
        return round(cost, 2)

    @property
    def estimated_wattage(self) -> int:
        """Compute estimated peak power draw in Watts."""
        base_overhead = 70
        return self.cpu.tdp_w + self.gpu.tdp_w + base_overhead

    def all_parts(self) -> List[tuple]:
        """Returns ordered (category, component) tuples for UI rendering."""
        items = [
            ("Processor (CPU)", self.cpu),
            ("Graphics Card (GPU)", self.gpu),
            ("Motherboard", self.motherboard),
            ("Memory (RAM)", self.ram),
            ("Storage (SSD)", self.storage),
            ("Power Supply (PSU)", self.psu),
        ]
        if self.case:
            items.append(("PC Cabinet", self.case))
        return items

    def verify_compatibility(self) -> bool:
        """
        AI Constraint Satisfaction Problem (CSP) Verification:
        1. CPU socket == Motherboard socket
        2. Motherboard RAM type == RAM generation (DDR4 / DDR5)
        3. PSU wattage >= estimated peak draw * 1.25 safe headroom
        """
        self.compatibility_log.clear()
        valid = True

        if self.cpu.socket != self.motherboard.socket:
            self.compatibility_log.append(
                f"[FAILED] Socket mismatch: CPU '{self.cpu.socket}' vs MB '{self.motherboard.socket}'."
            )
            valid = False
        else:
            self.compatibility_log.append(
                f"[PASSED] Socket Match: Both CPU and Motherboard use '{self.cpu.socket}'."
            )

        if self.motherboard.ram_type != self.ram.ram_type:
            self.compatibility_log.append(
                f"[FAILED] RAM mismatch: MB expects '{self.motherboard.ram_type}' vs RAM '{self.ram.ram_type}'."
            )
            valid = False
        else:
            self.compatibility_log.append(
                f"[PASSED] Memory Match: Both Motherboard and RAM use '{self.ram.ram_type}'."
            )

        recommended_psu = int(self.estimated_wattage * 1.25)
        if self.psu.wattage_w < self.estimated_wattage:
            self.compatibility_log.append(
                f"[FAILED] Insufficient PSU: Peak draw {self.estimated_wattage}W > PSU {self.psu.wattage_w}W."
            )
            valid = False
        elif self.psu.wattage_w < recommended_psu:
            self.compatibility_log.append(
                f"[WARNING] Tight Power: Draw {self.estimated_wattage}W, PSU {self.psu.wattage_w}W (ideal >= {recommended_psu}W)."
            )
        else:
            self.compatibility_log.append(
                f"[PASSED] PSU Headroom: Draw {self.estimated_wattage}W vs PSU {self.psu.wattage_w}W (+{self.psu.wattage_w - self.estimated_wattage}W margin)."
            )

        return valid

    def calculate_scores(self) -> Dict[str, float]:
        """Weighted domain performance scores (0-100)."""
        gaming_index = (self.gpu.gaming_score * 0.60) + (self.cpu.gaming_score * 0.30) + (
            (self.ram.capacity_gb / 32.0) * 10.0
        )
        gaming_index = min(100.0, max(10.0, gaming_index))

        ml_ram_score = min(100.0, (self.ram.capacity_gb / 64.0) * 100.0)
        ml_index = (self.gpu.ml_score * 0.65) + (self.cpu.productivity_score * 0.20) + (ml_ram_score * 0.15)
        ml_index = min(100.0, max(10.0, ml_index))

        ssd_speed_score = min(100.0, (self.storage.read_speed_mbps / 7000.0) * 100.0)
        productivity_index = (self.cpu.productivity_score * 0.45) + (self.gpu.gaming_score * 0.30) + (
            (self.ram.capacity_gb / 32.0 * 50.0 + ssd_speed_score * 0.5) * 0.25
        )
        productivity_index = min(100.0, max(10.0, productivity_index))

        return {
            "Gaming": round(gaming_index, 1),
            "Machine Learning / AI": round(ml_index, 1),
            "Content Creation / Productivity": round(productivity_index, 1)
        }
