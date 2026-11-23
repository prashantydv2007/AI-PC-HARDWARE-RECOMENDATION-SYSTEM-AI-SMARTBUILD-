"""
visualizer.py
-------------
Syllabus Mapping:
- Unit 6 (Python): Visualization and Image Processing
  * Introduction to Matplotlib
  * Plotting various types of graphs (Pie charts, Bar charts, Donut charts)
  * Custom styling, labels, legends, and color palettes
"""

from typing import Dict, Any, List, Tuple
import matplotlib.pyplot as plt
import numpy as np

from src.models_oop import PCBuild, Laptop, Monitor, Keyboard, Mouse


def _format_inr_label(amount: float) -> str:
    """Format a number as ₹ with Indian grouping for chart labels."""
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


class HardwareVisualizer:
    """
    Renders professional Matplotlib charts for PC build analysis.
    Implements Unit 6 syllabus objectives for graphical presentation of data.
    All prices displayed in ₹ (INR).
    """

    # Custom modern color palette
    COLORS = {
        "CPU": "#3B82F6",         # Blue
        "GPU": "#10B981",         # Emerald Green
        "Motherboard": "#8B5CF6", # Purple
        "RAM": "#F59E0B",         # Amber
        "Storage": "#EC4899",     # Pink
        "PSU": "#6366F1",         # Indigo
        "Case": "#64748B"         # Slate
    }

    @classmethod
    def plot_budget_distribution(cls, build: PCBuild) -> plt.Figure:
        """
        Creates a Matplotlib Donut Chart visualizing the budget allocation across parts.
        All costs in ₹ INR.
        """
        labels = ["CPU", "GPU", "Motherboard", "RAM", "Storage", "PSU"]
        costs = [
            build.cpu.price_inr,
            build.gpu.price_inr,
            build.motherboard.price_inr,
            build.ram.price_inr,
            build.storage.price_inr,
            build.psu.price_inr
        ]
        colors = [cls.COLORS[l] for l in labels]

        if build.case:
            labels.append("Case")
            costs.append(build.case.price_inr)
            colors.append(cls.COLORS["Case"])

        fig, ax = plt.subplots(figsize=(6.5, 4.5), subplot_kw=dict(aspect="equal"))
        
        # Donut plot wedge creation
        wedges, texts, autotexts = ax.pie(
            costs,
            labels=labels,
            autopct=lambda pct: f"{_format_inr_label(pct * build.total_cost / 100)}\n({pct:.1f}%)" if pct > 4 else "",
            pctdistance=0.75,
            startangle=140,
            colors=colors,
            wedgeprops=dict(width=0.45, edgecolor="white", linewidth=2)
        )

        plt.setp(autotexts, size=8.5, weight="bold", color="white")
        plt.setp(texts, size=9.5)
        
        # Center circle text
        ax.text(0, 0, f"Total\n{_format_inr_label(build.total_cost)}", 
                ha="center", va="center", fontsize=12, fontweight="bold", color="#1E293B")
        
        ax.set_title("Budget Allocation by Component (₹ INR)", fontsize=13, fontweight="bold", pad=12)
        fig.tight_layout()
        return fig

    @classmethod
    def plot_performance_scores(cls, scores: Dict[str, float]) -> plt.Figure:
        """
        Creates a Matplotlib Bar Chart comparing performance indices (0-100 scale).
        """
        categories = list(scores.keys())
        values = list(scores.values())

        fig, ax = plt.subplots(figsize=(6.5, 3.8))
        bar_colors = ["#10B981", "#6366F1", "#F59E0B"]

        bars = ax.barh(categories, values, color=bar_colors, height=0.55, edgecolor="none")
        
        # Add numeric labels on bars
        for bar in bars:
            width = bar.get_width()
            ax.text(width + 1.5, bar.get_y() + bar.get_height() / 2,
                    f"{width:.1f}/100",
                    ha="left", va="center", fontsize=9.5, fontweight="bold", color="#334155")

        ax.set_xlim(0, 115)
        ax.set_xlabel("Performance Rating Index (0 - 100)", fontsize=10, fontweight="bold")
        ax.set_title("Predicted Workload Performance Scores", fontsize=13, fontweight="bold", pad=12)
        ax.grid(axis="x", linestyle="--", alpha=0.4)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        fig.tight_layout()
        return fig

    @classmethod
    def plot_power_budget(cls, build: PCBuild) -> plt.Figure:
        """
        Creates a Power Consumption vs PSU Capacity gauge/bar chart.
        """
        fig, ax = plt.subplots(figsize=(6.5, 3.2))

        categories = ["Estimated Draw", "Recommended PSU", "Selected PSU"]
        recommended_w = int(build.estimated_wattage * 1.25)
        wattages = [build.estimated_wattage, recommended_w, build.psu.wattage_w]
        colors = ["#EF4444", "#F59E0B", "#10B981"]

        bars = ax.bar(categories, wattages, color=colors, width=0.45)
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width() / 2, height + 15,
                    f"{height}W", ha="center", va="bottom", fontsize=10, fontweight="bold")

        ax.set_ylim(0, max(wattages) + 120)
        ax.set_ylabel("Power in Watts (W)", fontsize=10, fontweight="bold")
        ax.set_title("System Power Draw vs PSU Capacity", fontsize=13, fontweight="bold", pad=12)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.grid(axis="y", linestyle="--", alpha=0.4)

        fig.tight_layout()
        return fig

    # -------------------------------------------------------------------
    # NEW: Laptop Comparison Chart
    # -------------------------------------------------------------------
    @classmethod
    def plot_laptop_comparison(cls, laptops: List[Laptop]) -> plt.Figure:
        """
        Creates a grouped bar chart comparing laptop specs across multiple models.
        Compares: gaming_score, productivity_score, ml_score, ram_gb, weight_kg*10.
        """
        if not laptops:
            fig, ax = plt.subplots()
            ax.text(0.5, 0.5, "No laptops to compare", ha="center", va="center")
            return fig

        labels = [lp.name[:25] for lp in laptops]
        gaming = [lp.gaming_score for lp in laptops]
        productivity = [lp.productivity_score for lp in laptops]
        ml = [lp.ml_score for lp in laptops]

        x = np.arange(len(labels))
        width = 0.22

        fig, ax = plt.subplots(figsize=(max(8, len(laptops) * 3), 5))

        bars1 = ax.bar(x - width, gaming, width, label="Gaming Score", color="#EF4444")
        bars2 = ax.bar(x, productivity, width, label="Productivity Score", color="#3B82F6")
        bars3 = ax.bar(x + width, ml, width, label="ML/AI Score", color="#10B981")

        # Value labels
        for bars in [bars1, bars2, bars3]:
            for bar in bars:
                h = bar.get_height()
                ax.text(bar.get_x() + bar.get_width() / 2, h + 1,
                        f"{h:.0f}", ha="center", va="bottom", fontsize=8, fontweight="bold")

        ax.set_ylabel("Score (0 - 100)", fontsize=10, fontweight="bold")
        ax.set_title("Laptop Comparison — Performance Scores", fontsize=13, fontweight="bold", pad=12)
        ax.set_xticks(x)
        ax.set_xticklabels(labels, rotation=15, ha="right", fontsize=9)
        ax.legend(fontsize=9)
        ax.set_ylim(0, 115)
        ax.grid(axis="y", linestyle="--", alpha=0.4)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        # Add price annotation below each laptop name
        for i, lp in enumerate(laptops):
            ax.annotate(_format_inr_label(lp.price_inr), xy=(i, 0), xytext=(i, -8),
                        ha="center", fontsize=8, color="#64748B",
                        annotation_clip=False)

        fig.tight_layout()
        return fig

    # -------------------------------------------------------------------
    # NEW: Peripheral Budget Stacked Bar Chart
    # -------------------------------------------------------------------
    @classmethod
    def plot_peripheral_budget(cls, monitor=None, keyboard=None, mouse=None) -> plt.Figure:
        """
        Creates a stacked bar chart showing cost breakdown for peripherals.
        All prices in ₹ INR.
        """
        fig, ax = plt.subplots(figsize=(6.5, 4))

        labels = []
        costs = []
        colors_list = []

        color_map = {
            "Monitor": "#6366F1",
            "Keyboard": "#F59E0B",
            "Mouse": "#10B981"
        }

        if monitor:
            labels.append("Monitor")
            costs.append(monitor.price_inr)
            colors_list.append(color_map["Monitor"])
        if keyboard:
            labels.append("Keyboard")
            costs.append(keyboard.price_inr)
            colors_list.append(color_map["Keyboard"])
        if mouse:
            labels.append("Mouse")
            costs.append(mouse.price_inr)
            colors_list.append(color_map["Mouse"])

        if not costs:
            ax.text(0.5, 0.5, "No peripherals selected", ha="center", va="center")
            return fig

        # Stacked bar (single column)
        bottom = 0
        for i, (label, cost, color) in enumerate(zip(labels, costs, colors_list)):
            bar = ax.bar("Peripherals", cost, bottom=bottom, color=color, label=label, width=0.4)
            # Label inside bar
            ax.text(0, bottom + cost / 2,
                    f"{label}\n{_format_inr_label(cost)}",
                    ha="center", va="center", fontsize=9, fontweight="bold", color="white")
            bottom += cost

        total = sum(costs)
        ax.text(0, bottom + total * 0.03,
                f"Total: {_format_inr_label(total)}",
                ha="center", va="bottom", fontsize=11, fontweight="bold", color="#1E293B")

        ax.set_ylabel("Price (₹ INR)", fontsize=10, fontweight="bold")
        ax.set_title("Peripheral Budget Breakdown (₹ INR)", fontsize=13, fontweight="bold", pad=12)
        ax.legend(loc="upper right", fontsize=9)
        ax.set_ylim(0, total * 1.25)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.grid(axis="y", linestyle="--", alpha=0.4)

        fig.tight_layout()
        return fig
