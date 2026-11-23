"""
main_cli.py
-----------
Interactive Command-Line Interface for the AI PC Hardware Recommendation System.
Demonstrates:
- Clean modular execution
- Immediate testing without web dependencies
- Syllabus demonstration for viva & lab evaluations
"""

import os
import sys

# Ensure local src directory is on sys.path
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if CURRENT_DIR not in sys.path:
    sys.path.insert(0, CURRENT_DIR)

from src.data_manager import HardwareDataManager
from src.recommender_ai import HybridPCRecommender


def print_banner():
    print("=" * 72)
    print("       AI-BASED PC HARDWARE RECOMMENDATION SYSTEM")
    print("   Course Alignment: Python (5.0CE202E02H) & AI (BCS-DS-503A / Lab #11)")
    print("   Manav Rachna International Institute of Research and Studies")
    print("=" * 72)


def main():
    print_banner()
    data_path = os.path.join(CURRENT_DIR, "data")
    print("\n[+] Initializing Hardware Knowledge Base and Machine Learning Models...")
    dm = HardwareDataManager(data_path)
    recommender = HybridPCRecommender(dm)
    print("[✓] Knowledge Base & KNN Models Loaded Successfully.\n")

    while True:
        print("-" * 50)
        print("CONFIGURE YOUR PC REQUIREMENTS:")
        print("-" * 50)
        
        # 1. Budget
        while True:
            try:
                budget_input = input("Enter your total budget in USD [$400 - $4000] (default: 1200): ").strip()
                budget = float(budget_input) if budget_input else 1200.0
                if 350 <= budget <= 10000:
                    break
                print("Please enter a realistic budget between $350 and $10000.")
            except ValueError:
                print("Invalid input! Please enter a numerical amount.")

        # 2. Workload
        print("\nSelect Primary Workload:")
        workloads = [
            "Gaming",
            "Machine Learning / AI",
            "Content Creation / Video Editing",
            "Software Development / Data Science",
            "Office / General Productivity"
        ]
        for idx, w in enumerate(workloads, start=1):
            print(f"  {idx}. {w}")
        
        choice = input("Enter choice (1-5, default: 1): ").strip()
        workload_idx = int(choice) - 1 if choice.isdigit() and 1 <= int(choice) <= 5 else 0
        workload = workloads[workload_idx]

        # 3. Resolution
        print("\nSelect Target Resolution:")
        resolutions = ["1080p", "1440p", "4K"]
        for idx, r in enumerate(resolutions, start=1):
            print(f"  {idx}. {r}")
        res_choice = input("Enter choice (1-3, default: 2): ").strip()
        res_idx = int(res_choice) - 1 if res_choice.isdigit() and 1 <= int(res_choice) <= 3 else 1
        resolution = resolutions[res_idx]

        # 4. Optional Brand Preference
        brand_choice = input("\nAny GPU brand preference? (NVIDIA / AMD / Any, default: Any): ").strip()
        gpu_brand = brand_choice if brand_choice.lower() in ["nvidia", "amd"] else "Any"

        print("\n" + "=" * 60)
        print("🧠 EXECUTING AI INFERENCE & CONSTRAINT SATISFACTION ENGINE...")
        print("=" * 60)

        result = recommender.recommend(
            budget=budget,
            workload=workload,
            resolution=resolution,
            gpu_brand_pref=gpu_brand
        )

        build = result["build"]
        scores = result["performance_scores"]
        archetype = result["ml_archetype"]

        print(f"\n[+] AI Archetype Match: {archetype['template_name']} ({archetype['similarity_percentage']}% Match)")
        print(f"[+] Total Build Cost:   ${build.total_cost:,.2f} (Target: ${budget:,.2f})")
        print(f"[+] Estimated Peak Draw: {build.estimated_wattage}W (PSU Headroom: {build.psu.wattage_w}W)")
        print(f"[+] Constraint Solver:   {'ALL CONSTRAINTS PASSED ✓' if result['compatibility_passed'] else 'ATTENTION REQUIRED ⚠'}")
        
        print("\n" + "-" * 60)
        print("RECOMMENDED COMPONENT SPECIFICATION:")
        print("-" * 60)
        print(f"• CPU:         {build.cpu.name} | {build.cpu.cores}C/{build.cpu.threads}T | Socket {build.cpu.socket} [${build.cpu.price_usd}]")
        print(f"• Motherboard: {build.motherboard.name} | {build.motherboard.socket} | {build.motherboard.ram_type} [${build.motherboard.price_usd}]")
        print(f"• Memory:      {build.ram.name} | {build.ram.capacity_gb}GB {build.ram.ram_type} @ {build.ram.speed_mhz}MHz [${build.ram.price_usd}]")
        print(f"• GPU:         {build.gpu.name} | {build.gpu.vram_gb}GB VRAM [${build.gpu.price_usd}]")
        print(f"• Storage:     {build.storage.name} | {build.storage.capacity_gb}GB NVMe ({build.storage.read_speed_mbps} MB/s) [${build.storage.price_usd}]")
        print(f"• Power (PSU): {build.psu.name} | {build.psu.wattage_w}W {build.psu.efficiency_rating} [${build.psu.price_usd}]")
        if build.case:
            print(f"• Cabinet:     {build.case.name} [${build.case.price_usd}]")

        print("\n" + "-" * 60)
        print("PREDICTED PERFORMANCE BENCHMARKS (0-100 INDEX):")
        print("-" * 60)
        for domain, score in scores.items():
            bar_len = int(score // 3)
            bar_graph = "█" * bar_len + "░" * (33 - bar_len)
            print(f"• {domain:<32}: [{bar_graph}] {score}/100")

        print("\n" + "-" * 60)
        print("EXPERT SYSTEM FORWARD-CHAINING AUDIT LOG:")
        print("-" * 60)
        for log_step in result["reasoning_trace"][:6]:
            print(f"  {log_step}")
        if len(result["reasoning_trace"]) > 6:
            print(f"  ... (+ {len(result['reasoning_trace']) - 6} additional inference rules resolved)")

        print("\n" + "=" * 60)
        again = input("Do you want to evaluate another configuration? (y/n, default: n): ").strip().lower()
        if again != 'y':
            print("\nThank you for using the AI PC Hardware Recommendation System!")
            break


if __name__ == "__main__":
    main()
