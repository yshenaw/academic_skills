#!/usr/bin/env python3
"""Publication-grade Matplotlib template (Okabe-Ito palette, vector PDF, CM math)."""
import matplotlib.pyplot as plt
import numpy as np

PALETTE = {
    "primary": "#0072B2",  # Deep blue (ours / main)
    "accent":  "#D55E00",  # Vermilion (contrast / baseline / ideal)
    "aux":     "#009E73",  # Teal green (auxiliary / third curve)
    "dark":    "#222222",  # Near-black (OOD / reference)
    "muted":   "#8C8C8C",  # Gray (ground truth / standard block)
}


def apply_pub_style():
    plt.rcParams.update({
        "font.family": "serif",
        "mathtext.fontset": "cm",
        "font.size": 9,
        "axes.titlesize": 9.5,
        "axes.labelsize": 9,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "legend.fontsize": 8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.alpha": 0.25,
        "grid.linestyle": "--",
        "lines.linewidth": 1.8,
        "lines.markersize": 4.5,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.03,
    })


if __name__ == "__main__":
    apply_pub_style()
    fig, axes = plt.subplots(1, 3, figsize=(6.75, 2.2))
    x = np.linspace(0, 1, 200)
    axes[0].plot(x, (1 - x) ** 2, color=PALETTE["primary"], label="Ours")
    axes[0].plot(x, 1 - x, "--", color=PALETTE["muted"], label="Baseline")
    axes[0].set_title("(a) Scaling")
    axes[0].legend(frameon=False)
    for ax in axes:
        ax.set_xlabel(r"$\lambda$")
    fig.savefig("demo_strip.pdf")
    print("Saved demo_strip.pdf")
