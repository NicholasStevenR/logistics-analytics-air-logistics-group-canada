"""
airlogistics_project1_analytics.py
Incoterms Distribution & FCA Trend Analysis
Employer: Air Logistics Group Canada
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"

def main():
    rng = np.random.default_rng(1280)
    months = np.arange(1, 25); xlabels = [f"M{i}" for i in range(1, 25)]
    incoterms = ['FOB', 'CIF', 'DAP', 'FCA', 'EXW', 'CPT']
    shares = [30, 28, 20, 14, 5, 3]
    colors_pie = [NAVY, TEAL, AMBER, RED, SLATE, "#78909C"]
    fca_trend = np.linspace(12.5, 23.0, 24) + rng.normal(0, 0.50, 24)
    fca_trend = np.clip(fca_trend, 12.5-3, 23.0+3)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
    fig.patch.set_facecolor(LGREY); ax1.set_facecolor("white"); ax2.set_facecolor("white")
    wedges, texts, autotexts = ax1.pie(shares, labels=incoterms, colors=colors_pie, autopct="%1.0f%%", startangle=140,
        textprops={"fontsize": 8}, wedgeprops={"linewidth": 0.5, "edgecolor": "white"})
    for at in autotexts: at.set_fontsize(7)
    ax1.set_title("Incoterms Distribution -- Air Logistics Group Canada", fontsize=10, color=NAVY, fontweight="bold")
    fca_idx = incoterms.index("FCA") if "FCA" in incoterms else 0
    ax1.annotate(f"FCA: {shares[fca_idx]}%  (growing)", xy=(0, 0), xytext=(0.0, -1.35),
        textcoords="data", fontsize=7, color=AMBER, ha="center")
    ax2.plot(months, fca_trend, color=AMBER, linewidth=2, marker="o", markersize=3, label="FCA Share (%)")
    ax2.axhline(fca_trend[0], color=SLATE, linestyle="--", linewidth=1, label=f"Start {fca_trend[0]:.1f}%")
    ax2.set_title("FCA Share Trend -- 24 Months", fontsize=10, color=NAVY, fontweight="bold")
    ax2.set_xlabel("Month", fontsize=8); ax2.set_ylabel("FCA Share (%)", fontsize=8)
    ax2.set_xticks(months[::2]); ax2.set_xticklabels(xlabels[::2], fontsize=7); ax2.legend(fontsize=7)
    ax2.annotate(f"Start M1: {fca_trend[0]:.1f}%", xy=(months[0], fca_trend[0]),
        xytext=(months[0]+1, fca_trend[0]+1.2), fontsize=7, color=TEAL, arrowprops=dict(arrowstyle="-", color=TEAL))
    ax2.annotate(f"End M24: {fca_trend[23]:.1f}%", xy=(months[23], fca_trend[23]),
        xytext=(months[23]-5, fca_trend[23]+1.2), fontsize=7, color=NAVY, arrowprops=dict(arrowstyle="-", color=NAVY))
    fig.tight_layout(pad=1.5)
    fig.savefig("airlogistics_project1_chart.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    print("Saved: airlogistics_project1_chart.png")

if __name__ == "__main__":
    main()
