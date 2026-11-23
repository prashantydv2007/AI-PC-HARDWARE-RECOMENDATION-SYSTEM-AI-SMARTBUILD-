"""
test_system.py
--------------
Automated Test & Verification Suite for the AI PC Hardware Recommendation System.
Validates all syllabus requirements across Python and AI courses:
- Python Course (5.0CE202E02H): Units 1 through 6
- AI Course (BCS-DS-503A / BCS-DS-552A Lab #11)
"""

import os
import sys
import unittest

# Ensure local src directory is on sys.path
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if CURRENT_DIR not in sys.path:
    sys.path.insert(0, CURRENT_DIR)

from src.models_oop import CPU, GPU, Motherboard, RAM, Storage, PSU, PCBuild
from src.data_manager import HardwareDataManager
from src.knowledge_base import HardwareKnowledgeBase
from src.inference_engine import InferenceEngine
from src.recommender_ai import HybridPCRecommender
from src.visualizer import HardwareVisualizer


class TestAIHardwareRecommender(unittest.TestCase):
    
    @classmethod
    def setUpClass(cls):
        data_path = os.path.join(CURRENT_DIR, "data")
        cls.dm = HardwareDataManager(data_path)
        cls.recommender = HybridPCRecommender(cls.dm)

    def test_unit_4_oop_inheritance_and_encapsulation(self):
        """Python Unit 4: OOP Hierarchy & Inheritance test."""
        cpu = self.dm.get_cpu_by_id("cpu_5")
        self.assertIsInstance(cpu, CPU)
        self.assertEqual(cpu.brand, "AMD")
        self.assertEqual(cpu.socket, "AM5")
        self.assertGreater(cpu.get_price(), 0)

    def test_unit_5_pandas_filtering_and_loc(self):
        """Python Unit 5: Pandas loc, iloc & Boolean indexing."""
        filtered_gpus = self.dm.filter_gpus_by_budget(max_price=300.0)
        self.assertFalse(filtered_gpus.empty)
        # All filtered GPUs should be <= 300
        self.assertTrue((filtered_gpus["price_usd"] <= 300.0).all())

    def test_ai_constraint_satisfaction_socket_matching(self):
        """AI Unit 1 & 5: Socket compatibility constraint check."""
        # Create an incompatible build deliberately: AM5 CPU with LGA1700 Motherboard
        cpu_am5 = self.dm.get_cpu_by_id("cpu_5")  # Ryzen 5 7600 (AM5)
        mb_intel = self.dm.get_motherboard_by_id("mb_4")  # MSI H610M (LGA1700)
        ram_ddr4 = self.dm.get_ram_by_id("ram_2")  # DDR4
        gpu = self.dm.get_gpu_by_id("gpu_1")
        ssd = self.dm.get_storage_by_id("ssd_2")
        psu = self.dm.get_psu_by_id("psu_2")

        incompatible_build = PCBuild(
            cpu=cpu_am5, gpu=gpu, motherboard=mb_intel,
            ram=ram_ddr4, storage=ssd, psu=psu
        )
        self.assertFalse(incompatible_build.is_compatible)
        self.assertTrue(any("Socket mismatch" in log for log in incompatible_build.compatibility_log))

    def test_ai_lab_11_expert_system_recommendation(self):
        """AI Lab Experiment 11: End-to-end product recommendation inference."""
        result = self.recommender.recommend(
            budget=1200.0,
            workload="Gaming",
            resolution="1440p"
        )
        build = result["build"]
        
        # Verify recommendation properties
        self.assertIsNotNone(build)
        self.assertTrue(result["compatibility_passed"])
        self.assertGreater(build.total_cost, 0)
        self.assertLessEqual(build.total_cost, 1200.0 * 1.15)  # within margin
        self.assertGreaterEqual(len(result["reasoning_trace"]), 5)

    def test_unit_6_matplotlib_chart_generation(self):
        """Python Unit 6: Matplotlib visualization figure generation."""
        result = self.recommender.recommend(budget=1000.0, workload="Gaming")
        build = result["build"]
        
        fig1 = HardwareVisualizer.plot_budget_distribution(build)
        self.assertIsNotNone(fig1)
        
        fig2 = HardwareVisualizer.plot_performance_scores(result["performance_scores"])
        self.assertIsNotNone(fig2)
        
        fig3 = HardwareVisualizer.plot_power_budget(build)
        self.assertIsNotNone(fig3)


if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("RUNNING SYLLABUS UNIT & EXPERT SYSTEM VERIFICATION TESTS")
    print("=" * 60 + "\n")
    unittest.main()
