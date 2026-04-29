"""
airlogistics_project2_analytics.py
HS Classification & Duty Rate Analysis
Employer: Air Logistics Group Canada
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"

def main():
    rng = np.random.default_rng(1281)
    hs_chapters = ['Ch.85', 'Ch.84', 'Ch.88', 'Ch.90', 'Ch.38', 'Ch.73', 'Ch.39', 'Ch.29']
    volumes = [2800, 2200, 1100, 780, 560, 380, 250, 130]
    mfn_rates = [6.5, 5.5, 0.0, 6.5, 6.5, 6.5, 6.5, 0.0]
    total_vol = 8200
    colors_bar = [NAVY, TEAL, AMBER, RED, SLATE, "#78909C", "#5C6BC0", "#26A69A"]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
    fig.patch.set_facecolor(LGREY); ax1.set_facecolor("white"); ax2.set_facecolor("white")
    x = np.arange(len(hs_chapters))
    bars = ax1.bar(x, volumes, color=colors_bar, alpha=0.85)
    ax1.set_title("HS Classification Volume -- Air Logistics Group Canada", fontsize=10, color=NAVY, fontweight="bold")
    ax1.set_xlabel("HS Chapter", fontsize=8); ax1.set_ylabel("Shipment Volume", fontsize=8)
    ax1.set_xticks(x); ax1.set_xticklabels(hs_chapters, fontsize=7, rotation=15)
    for bar, vol in zip(bars, volumes):
        ax1.text(bar.get_x()+bar.get_width()/2, bar.get_height()+22, str(vol), ha="center", fontsize=6, color=NAVY)
    ax1.annotate(f"Total: {total_vol:,}", xy=(0.97, 0.95), xycoords="axes fraction", fontsize=8, color=NAVY, ha="right", fontweight="bold")
    ax2.bar(x, mfn_rates, color=AMBER, alpha=0.80)
    ax2.set_title("MFN Duty Rates by HS Chapter", fontsize=10, color=NAVY, fontweight="bold")
    ax2.set_xlabel("HS Chapter", fontsize=8); ax2.set_ylabel("MFN Rate (%)", fontsize=8)
    ax2.set_xticks(x); ax2.set_xticklabels(hs_chapters, fontsize=7, rotation=15); ax2.set_ylim(0, 10.5)
    for i, rate in enumerate(mfn_rates):
        ax2.text(i, rate+0.3, f"{rate}%", ha="center", fontsize=7, color=NAVY)
    ax2.axhline(sum(mfn_rates)/len(mfn_rates), color=SLATE, linestyle="--", linewidth=1, label=f"Avg {sum(mfn_rates)/len(mfn_rates):.1f}%")
    ax2.legend(fontsize=7)
    fig.tight_layout(pad=1.5)
    fig.savefig("airlogistics_project2_chart.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    print("Saved: airlogistics_project2_chart.png")

if __name__ == "__main__":
    main()
