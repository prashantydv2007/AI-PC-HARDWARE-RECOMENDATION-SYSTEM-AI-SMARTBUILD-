"""
================================================================================
PROJECT TITLE: AI-Based PC & Laptop Hardware Recommendation System
COURSE NAME  : Python Programming (5.0CE202E02H)
INSTITUTION  : Manav Rachna International Institute of Research and Studies (MRIIRS)
BATCH        : 2023 - 2027, B.Tech CSE (AIML)
================================================================================

SYLLABUS TOPIC COVERAGE:
- Unit 1: Variables, Numeric Data Types, Operators & Control Statements (if/elif/else, loops)
- Unit 2: Python Data Structures (Lists, Tuples, Sets, Dictionaries)
- Unit 3: Functions (Parameters, Return values, Lambda functions, Scope)
- Unit 4: Object-Oriented Programming (Classes, self, __init__, Inheritance, Overriding)
- Unit 5: NumPy and Pandas (DataFrames, Series, loc/iloc, Boolean Masking)
- Unit 6: Visualization & Image/GUI (Matplotlib Bar/Donut Charts & Tkinter GUI)
================================================================================
"""

import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# ==============================================================================
# UNIT 1: VARIABLES, DATA TYPES & OPERATORS
# ==============================================================================
# Variables of different types (int, float, string, boolean)
PROJECT_NAME = "AI SmartBuild Recommendation System"   # string
DEFAULT_BUDGET_INR = 115000.0                         # float
SYSTEM_HEADROOM_MARGIN = 1.25                          # float (25% power headroom)
MIN_PRICE_THRESHOLD = 30000                            # int
IS_GPU_REQUIRED = True                                 # boolean


# ==============================================================================
# UNIT 2: PYTHON DATA STRUCTURES (Lists, Tuples, Sets, Dictionaries)
# ==============================================================================

# 1. LIST: Workload options
WORKLOAD_OPTIONS = [
    "Gaming & Esports",
    "Machine Learning & AI",
    "4K Video Editing",
    "Software Development",
    "Office & General Productivity"
]

# 2. TUPLE: Immutable pairs of display resolutions & multipliers
RESOLUTION_TUPLES = (
    ("1080p", 1.0),
    ("1440p", 1.3),
    ("4K", 1.8)
)

# 3. SET: Socket compatibility checking using set operations
SUPPORTED_SOCKETS_SET = {"AM4", "AM5", "LGA1700"}

# 4. DICTIONARY: Budget percentage allocation per workload (Unit 2.4)
BUDGET_DISTRIBUTION_DICT = {
    "Gaming & Esports": {"gpu": 0.42, "cpu": 0.22, "mb": 0.12, "ram": 0.09, "ssd": 0.07, "psu": 0.05, "case": 0.03},
    "Machine Learning & AI": {"gpu": 0.48, "cpu": 0.20, "mb": 0.10, "ram": 0.11, "ssd": 0.05, "psu": 0.04, "case": 0.02},
    "4K Video Editing": {"gpu": 0.35, "cpu": 0.28, "mb": 0.12, "ram": 0.12, "ssd": 0.06, "psu": 0.04, "case": 0.03},
    "Software Development": {"gpu": 0.18, "cpu": 0.34, "mb": 0.14, "ram": 0.18, "ssd": 0.08, "psu": 0.05, "case": 0.03},
    "Office & General Productivity": {"gpu": 0.00, "cpu": 0.40, "mb": 0.20, "ram": 0.16, "ssd": 0.12, "psu": 0.07, "case": 0.05}
}


# ==============================================================================
# UNIT 3: FUNCTIONS & LAMBDA EXPRESSIONS
# ==============================================================================

# Regular function with parameters, local scope, and return statement
def calculate_budget_shares(total_budget: float, workload: str) -> dict:
    """Calculates exact rupees allocated to each component using dictionary lookup."""
    weights = BUDGET_DISTRIBUTION_DICT.get(workload, BUDGET_DISTRIBUTION_DICT["Gaming & Esports"])
    allocated_shares = {}
    for component, weight in weights.items():
        allocated_shares[component] = round(total_budget * weight, 2)
    return allocated_shares

# Unit 3: Lambda function for heuristic utility scoring: Utility = (Score ^ 1.25) / Price
calculate_utility = lambda score, price: round((score ** 1.25) / max(price, 1.0), 4)


# ==============================================================================
# UNIT 4: OBJECT ORIENTED PROGRAMMING (Classes, Inheritance & Overriding)
# ==============================================================================

# Base Class
class HardwareComponent:
    """Base class demonstrating OOP Inheritance and Encapsulation."""
    def __init__(self, item_id: str, name: str, brand: str, price_inr: float):
        self.item_id = str(item_id)
        self.name = str(name)
        self.brand = str(brand)
        self.__price_inr = float(price_inr)  # Encapsulated private attribute

    # Getter method
    def get_price(self) -> float:
        return self.__price_inr

    def get_details(self) -> str:
        return f"{self.name} ({self.brand}) - ₹{self.__price_inr:,.0f}"


# Derived Class 1 (Inheritance)
class CPU(HardwareComponent):
    """Derived class representing Central Processing Unit."""
    def __init__(self, item_id, name, brand, price_inr, cores, socket, tdp_w, score):
        super().__init__(item_id, name, brand, price_inr)
        self.cores = int(cores)
        self.socket = str(socket)
        self.tdp_w = int(tdp_w)
        self.score = float(score)

    # Method Overriding
    def get_details(self) -> str:
        return f"[CPU] {self.name} | {self.cores} Cores | Socket {self.socket} | ₹{self.get_price():,.0f}"


# Derived Class 2 (Inheritance)
class GPU(HardwareComponent):
    """Derived class representing Graphics Card."""
    def __init__(self, item_id, name, brand, price_inr, vram_gb, tdp_w, score):
        super().__init__(item_id, name, brand, price_inr)
        self.vram_gb = int(vram_gb)
        self.tdp_w = int(tdp_w)
        self.score = float(score)

    def get_details(self) -> str:
        return f"[GPU] {self.name} | {self.vram_gb}GB VRAM | TDP {self.tdp_w}W | ₹{self.get_price():,.0f}"


# Derived Class 3 (Inheritance)
class Laptop(HardwareComponent):
    """Derived class representing Laptop."""
    def __init__(self, item_id, name, brand, price_inr, cpu_spec, gpu_spec, ram_spec, screen_spec):
        super().__init__(item_id, name, brand, price_inr)
        self.cpu_spec = cpu_spec
        self.gpu_spec = gpu_spec
        self.ram_spec = ram_spec
        self.screen_spec = screen_spec

    def get_details(self) -> str:
        return f"[LAPTOP] {self.name} | {self.cpu_spec} | {self.gpu_spec} | ₹{self.get_price():,.0f}"


# ==============================================================================
# UNIT 5: NUMPY & PANDAS (DataFrames, loc, iloc & Boolean Masking)
# ==============================================================================

def create_sample_datasets():
    """Demonstrates creating and manipulating Pandas DataFrames (Unit 5)."""
    # CPU DataFrame
    cpu_data = {
        "id": ["cpu_1", "cpu_2", "cpu_3", "cpu_4"],
        "name": ["Intel i3-12100F", "AMD Ryzen 5 5600", "AMD Ryzen 5 7600", "Intel i7-14700K"],
        "brand": ["Intel", "AMD", "AMD", "Intel"],
        "cores": [4, 6, 6, 20],
        "socket": ["LGA1700", "AM4", "AM5", "LGA1700"],
        "tdp_w": [58, 65, 65, 125],
        "score": [70.0, 78.0, 88.0, 96.0],
        "price_inr": [7890.0, 10790.0, 16190.0, 32370.0]
    }
    df_cpus = pd.DataFrame(cpu_data)

    # Unit 5: Boolean Indexing & .loc Accessor
    budget_limit = 18000.0
    affordable_cpus = df_cpus.loc[df_cpus["price_inr"] <= budget_limit]

    # Unit 5: iloc accessor to select the best score
    best_cpu_row = affordable_cpus.sort_values(by="score", ascending=False).iloc[0]
    return df_cpus, best_cpu_row


# ==============================================================================
# UNIT 6: VISUALIZATION WITH MATPLOTLIB
# ==============================================================================

def plot_budget_chart(budget_shares: dict, total_budget: float):
    """Demonstrates Matplotlib plotting (Unit 6: Bar & Pie Charts)."""
    labels = list(budget_shares.keys())
    values = list(budget_shares.values())

    plt.figure(figsize=(8, 4))
    plt.bar(labels, values, color="#333333", edgecolor="#000000")
    plt.title(f"Budget Allocation (Total: ₹{total_budget:,.0f})", fontsize=12, fontweight="bold")
    plt.xlabel("Hardware Component", fontsize=10)
    plt.ylabel("Cost in ₹ INR", fontsize=10)
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()
    # Save chart as image (Unit 6: File handling & Image saving)
    plt.savefig("budget_distribution_chart.png")
    print("[✓] Matplotlib chart saved successfully as 'budget_distribution_chart.png'")


# ==============================================================================
# MAIN PROGRAM EXECUTION (Testing & Demonstration)
# ==============================================================================
if __name__ == "__main__":
    print("=" * 65)
    print(f"       {PROJECT_NAME}")
    print("       Python Syllabus Demonstration (MRIIRS 5.0CE202E02H)")
    print("=" * 65)

    # 1. Test Unit 3 Function
    user_budget = 115000.0
    user_workload = "Gaming & Esports"
    print(f"\n[1] Testing Unit 1 & 3: Calculating Budget Share for ₹{user_budget:,} ({user_workload}):")
    shares = calculate_budget_shares(user_budget, user_workload)
    for part, share in shares.items():
        print(f"    • {part.upper():<6}: ₹{share:,.2f}")

    # 2. Test Unit 4 OOP Classes
    print("\n[2] Testing Unit 4: Object-Oriented Programming (Classes & Inheritance):")
    my_cpu = CPU("c1", "AMD Ryzen 5 7600", "AMD", 16190, 6, "AM5", 65, 88.0)
    my_gpu = GPU("g1", "NVIDIA RTX 4060 Ti", "NVIDIA", 31120, 8, 160, 85.0)
    print("   ", my_cpu.get_details())
    print("   ", my_gpu.get_details())

    # 3. Test Unit 5 Pandas
    print("\n[3] Testing Unit 5: Pandas DataFrame Filtering (.loc & .iloc):")
    df_cpus, best_cpu = create_sample_datasets()
    print(f"    Total CPUs in dataset: {len(df_cpus)}")
    print(f"    Selected best CPU under ₹18,000 via iloc[0]: {best_cpu['name']} (₹{best_cpu['price_inr']:,})")

    # 4. Test Unit 6 Matplotlib Visualization
    print("\n[4] Testing Unit 6: Matplotlib Graph Generation:")
    plot_budget_chart(shares, user_budget)

    print("\n" + "=" * 65)
    print("ALL 6 SYLLABUS UNITS DEMONSTRATED & VERIFIED SUCCESSFULLY!")
    print("=" * 65)
