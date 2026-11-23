"""
knowledge_base.py
-----------------
Syllabus Mapping:
- Unit 2 (AI): Knowledge Representation (Declarative Knowledge, Rules, Frames)
- Unit 5 (AI): Expert Systems (Knowledge Base architecture, Domain Knowledge)
- Unit 2 (Python): Python Data Structures (Dictionaries, Tuples, Sets, Lists)
"""

from typing import Dict, Any, List, Set


class HardwareKnowledgeBase:
    """
    Expert System Knowledge Base containing domain facts, budget allocation weights,
    minimum requirements per workload, and architectural compatibility constraints.
    """

    # Workload budget distribution heuristics (Declarative Knowledge)
    WORKLOAD_BUDGET_WEIGHTS: Dict[str, Dict[str, float]] = {
        "Gaming": {
            "gpu": 0.45,
            "cpu": 0.22,
            "motherboard": 0.11,
            "ram": 0.08,
            "storage": 0.06,
            "psu": 0.05,
            "case": 0.03
        },
        "Machine Learning / AI": {
            "gpu": 0.48,        # Tensor cores, VRAM, and FP16 compute priority
            "cpu": 0.20,
            "motherboard": 0.10,
            "ram": 0.11,        # Large RAM for datasets
            "storage": 0.05,
            "psu": 0.04,
            "case": 0.02
        },
        "Content Creation / Video Editing": {
            "cpu": 0.28,        # Multi-core rendering priority
            "gpu": 0.34,        # NVENC / Hardware acceleration
            "motherboard": 0.12,
            "ram": 0.12,        # 32GB+ for 4K timelines
            "storage": 0.07,
            "psu": 0.04,
            "case": 0.03
        },
        "Software Development / Data Science": {
            "cpu": 0.35,        # Multi-threaded compilation & containerization
            "gpu": 0.15,
            "motherboard": 0.15,
            "ram": 0.18,        # High RAM for VMs and Docker
            "storage": 0.10,
            "psu": 0.04,
            "case": 0.03
        },
        "Office / General Productivity": {
            "cpu": 0.40,
            "gpu": 0.00,        # Relies on Integrated Graphics
            "motherboard": 0.20,
            "ram": 0.16,
            "storage": 0.12,
            "psu": 0.07,
            "case": 0.05
        }
    }

    # Minimum technical thresholds per workload (Frames / Rules)
    WORKLOAD_REQUIREMENTS: Dict[str, Dict[str, Any]] = {
        "Gaming": {
            "min_cores": 6,
            "min_ram_gb": 16,
            "min_vram_gb": 8,
            "min_storage_gb": 500,
            "needs_discrete_gpu": True
        },
        "Machine Learning / AI": {
            "min_cores": 6,
            "min_ram_gb": 16,
            "min_vram_gb": 8,
            "preferred_gpu_brand": "NVIDIA",
            "min_storage_gb": 1000,
            "needs_discrete_gpu": True
        },
        "Content Creation / Video Editing": {
            "min_cores": 8,
            "min_ram_gb": 32,
            "min_vram_gb": 8,
            "min_storage_gb": 1000,
            "needs_discrete_gpu": True
        },
        "Software Development / Data Science": {
            "min_cores": 6,
            "min_ram_gb": 16,
            "min_vram_gb": 0,
            "min_storage_gb": 500,
            "needs_discrete_gpu": False
        },
        "Office / General Productivity": {
            "min_cores": 4,
            "min_ram_gb": 8,
            "min_vram_gb": 0,
            "min_storage_gb": 480,
            "needs_discrete_gpu": False
        }
    }

    # Laptop workload heuristic rules
    LAPTOP_WORKLOAD_RULES: Dict[str, Dict[str, Any]] = {
        "Gaming": {
            "min_ram_gb": 16,
            "min_display_size_inch": 15.0,
            "preferred_display_type": ["IPS", "OLED"]
        },
        "Machine Learning / AI": {
            "min_ram_gb": 16,
            "min_display_size_inch": 14.0,
            "preferred_display_type": ["IPS", "OLED"]
        },
        "Content Creation / Video Editing": {
            "min_ram_gb": 16,
            "min_display_size_inch": 14.0,
            "preferred_display_type": ["OLED", "IPS"]
        },
        "Software Development / Data Science": {
            "min_ram_gb": 16,
            "min_display_size_inch": 13.3,
            "preferred_display_type": ["IPS", "OLED"]
        },
        "Office / General Productivity": {
            "min_ram_gb": 8,
            "min_display_size_inch": 13.3,
            "preferred_display_type": ["IPS", "OLED"]
        }
    }

    # Socket & Motherboard Compatibility Matrix (Sets & Logic Programming facts)
    VALID_SOCKETS: Set[str] = {"AM4", "AM5", "LGA1700"}

    SOCKET_RAM_RULES: Dict[str, Set[str]] = {
        "AM4": {"DDR4"},
        "AM5": {"DDR5"},
        "LGA1700": {"DDR4", "DDR5"}
    }

    @staticmethod
    def get_budget_split(workload: str, total_budget: float) -> Dict[str, float]:
        """Calculates nominal budget allocation for each hardware category (Unit 2 Dict Comprehension)."""
        weights = HardwareKnowledgeBase.WORKLOAD_BUDGET_WEIGHTS.get(
            workload, HardwareKnowledgeBase.WORKLOAD_BUDGET_WEIGHTS["Gaming"]
        )
        return {component: round(weight * total_budget, 2) for component, weight in weights.items()}

    @staticmethod
    def get_workload_rules(workload: str) -> Dict[str, Any]:
        """Retrieves rule constraints for a specific desktop PC workload."""
        return HardwareKnowledgeBase.WORKLOAD_REQUIREMENTS.get(
            workload, HardwareKnowledgeBase.WORKLOAD_REQUIREMENTS["Gaming"]
        )

    @staticmethod
    def get_laptop_workload_rules(workload: str) -> Dict[str, Any]:
        """Retrieves rule constraints for a specific laptop workload."""
        return HardwareKnowledgeBase.LAPTOP_WORKLOAD_RULES.get(
            workload, HardwareKnowledgeBase.LAPTOP_WORKLOAD_RULES["Gaming"]
        )

    @staticmethod
    def get_monitor_recommendation(resolution: str, workload_key: str) -> Dict[str, Any]:
        """Infers ideal monitor panel, refresh rate, and size from resolution and workload."""
        if workload_key == "Gaming":
            if resolution == "4K":
                return {"panel_type": "IPS", "min_refresh_rate_hz": 60, "recommended_size_inch": 27.0}
            elif resolution == "1440p":
                return {"panel_type": "IPS", "min_refresh_rate_hz": 144, "recommended_size_inch": 27.0}
            return {"panel_type": "IPS", "min_refresh_rate_hz": 144, "recommended_size_inch": 24.0}
        elif workload_key == "ContentCreation":
            return {"panel_type": "IPS", "min_refresh_rate_hz": 60, "recommended_size_inch": 27.0}
        return {"panel_type": "IPS", "min_refresh_rate_hz": 75, "recommended_size_inch": 24.0}
