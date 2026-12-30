"""
Yuxin Chen-Style Principle Diagrams for:
"Last-Iterate Convergence with Optimal Regret from Action Counts Alone"

Generates two publication-grade 1x2 vector PDFs (+ PNG previews):
  1. fig_upper_bound_mechanism.pdf  (Count-drift signaling + Coupled strategy convergence)
  2. fig_lower_bound_mechanism.pdf  (Regret-induced smoothness + Smoothness x LIL collision)
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon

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
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.04,
})

BLUE = "#0072B2"
RED  = "#D55E00"
TEAL = "#009E73"
GRAY = "#7F7F7F"


def draw_upper_bound(out_prefix="fig_upper_bound_mechanism"):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.55))

    # --- Panel (a): Count-Drift Signaling ---
    t = np.linspace(0.05, 10, 300)
    band = 0.25 * np.sqrt(t)
    drift = 0.62 * (t ** 0.58)
    ax1.fill_between(t, -band, band, color=GRAY, alpha=0.16, label=r"Natural swings $\pm O(\sqrt{t\log\log t})$")
    ax1.plot(t, band, "--", color=GRAY, lw=0.9)
    ax1.plot(t, -band, "--", color=GRAY, lw=0.9)
    ax1.axhline(0, color="#aaaaaa", lw=0.8)
    for ep, lbl in [(2.2, "Epoch 1"), (5.3, "Epoch 2"), (9.0, "Epoch 3")]:
        ax1.axvline(ep, color="#cccccc", ls="--", lw=0.9)
    ax1.plot(t, drift, color=BLUE, lw=2.0, label=r"Count drift $D_t = N_t - t/2$")
    ax1.scatter([2.2, 5.3], [0.62 * 2.2**0.58, 0.62 * 5.3**0.58], color=BLUE, s=18, zorder=5)
    ax1.scatter([9.0], [0.62 * 9.0**0.58], color=RED, s=24, zorder=5)
    ax1.annotate("", xy=(9.0, 0.62 * 9.0**0.58 - 0.05), xytext=(9.0, 0.25 * np.sqrt(9.0) + 0.05),
                 arrowprops=dict(arrowstyle="<->", color=RED, lw=1.5))
    ax1.text(8.7, 1.45, "Readable drift\nsignal", color=RED, ha="right", va="center", fontsize=8, fontweight="bold")
    ax1.text(0.4, -1.05, r"Total tilt cost $\leq O(\sqrt{T})$ regret", color=RED, fontsize=8,
             bbox=dict(boxstyle="round,pad=0.25", fc="#FFF4EC", ec=RED, lw=0.8))
    ax1.set_title("(a) Signaling via Count Drift", fontweight="bold")
    ax1.set_xlabel(r"Round $t$")
    ax1.set_ylabel(r"Cumulative drift $D_t$")
    ax1.set_xticks([]); ax1.set_yticks([0])

    # --- Panel (b): Coupled Strategy Convergence ---
    theta = np.linspace(0, 2 * np.pi, 200)
    ax2.axhline(0.5, color="#cccccc", ls="--", lw=0.9)
    ax2.axvline(0.5, color="#cccccc", ls="--", lw=0.9)
    ax2.add_patch(Circle((0.5, 0.5), 0.26, fc=BLUE, alpha=0.08, ec=BLUE, ls="--", lw=0.9))
    ax2.add_patch(Circle((0.5, 0.5), 0.13, fc=BLUE, alpha=0.14, ec=BLUE, ls="--", lw=1.0))
    ax2.plot(0.5 + 0.38 * np.cos(theta), 0.5 + 0.36 * np.sin(theta), "--", color=GRAY, lw=1.3, label="MWU (cycles)")

    s = np.linspace(0, 4.2 * np.pi, 300)
    r_exact = 0.42 * np.exp(-0.26 * s)
    r_err   = 0.39 * np.exp(-0.25 * s)
    ax2.plot(0.5 + r_exact * np.cos(s + 2.3), 0.5 + r_exact * np.sin(s + 2.3), color=BLUE, lw=1.9, label="Exact counts")
    ax2.plot(0.5 + r_err * np.cos(s + 2.2),   0.5 + r_err * np.sin(s + 2.2),   "--", color=TEAL, lw=1.5, label="Bounded error")
    ax2.scatter([0.5], [0.5], marker="*", s=70, color=RED, zorder=6)
    ax2.text(0.53, 0.54, r"Nash $(\frac{1}{2}, \frac{1}{2})$", color=RED, fontsize=8, fontweight="bold")
    ax2.text(0.5, 0.18, r"Radius $O(t^{-1/8}\log\log t)$", color=BLUE, ha="center", fontsize=8)
    ax2.set_xlim(0.02, 0.98); ax2.set_ylim(0.02, 0.98)
    ax2.set_xticks([0, 0.5, 1]); ax2.set_yticks([0, 0.5, 1])
    ax2.set_aspect("equal")
    ax2.set_title("(b) Coupled Convergence in $(p_t, q_t)$", fontweight="bold")
    ax2.set_xlabel(r"Player 1 strategy $p_t$")
    ax2.set_ylabel(r"Player 2 strategy $q_t$")
    ax2.legend(frameon=False, loc="upper right", fontsize=7.2)

    plt.tight_layout()
    fig.savefig(f"{out_prefix}.pdf")
    fig.savefig(f"{out_prefix}.png", dpi=300)
    plt.close(fig)


def draw_lower_bound(out_prefix="fig_lower_bound_mechanism"):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.55))

    # --- Panel (a): Regret-Induced Smoothness ---
    c = np.linspace(-3, 3, 250)
    p_smooth = 0.5 + 0.16 * np.tanh(0.45 * c)
    cone_hi = 0.5 + 0.095 * np.abs(c)
    cone_lo = 0.5 - 0.095 * np.abs(c)
    ax1.axhline(0.5, color="#bbbbbb", ls="--", lw=0.9)
    ax1.fill_between(c, cone_lo, cone_hi, color=BLUE, alpha=0.11, label="Allowed variation band")
    ax1.plot(c, cone_hi, "--", color=BLUE, lw=0.8)
    ax1.plot(c, cone_lo, "--", color=BLUE, lw=0.8)
    ax1.plot(c, p_smooth, color=BLUE, lw=2.0, label=r"Smooth table $p(t,c)$")

    c_jump = np.linspace(0, 1.8, 80)
    p_jump = 0.5 + 0.34 * (1 - np.exp(-2.8 * c_jump))
    ax1.plot(c_jump, p_jump, "--", color=RED, lw=1.8)
    ax1.text(0.55, 0.77, r"$\times$", color=RED, fontsize=13, fontweight="bold", ha="center")
    ax1.text(1.55, 0.87, "Sharp jump\n" + r"$\Rightarrow$ breaks $O(\sqrt{T})$ regret",
             color=RED, fontsize=7.5, ha="center", va="center",
             bbox=dict(boxstyle="round,pad=0.2", fc="#FFF4EC", ec=RED, lw=0.8))
    ax1.set_title(r"(a) $O(\sqrt{T})$ Regret Forces Table Smoothness", fontweight="bold")
    ax1.set_xlabel(r"Opponent cumulative count $c$")
    ax1.set_ylabel(r"Table strategy $p(t,c)$")
    ax1.set_xlim(-3, 3); ax1.set_ylim(0.15, 0.98)
    ax1.set_xticks([]); ax1.set_yticks([0.5])

    # --- Panel (b): Smoothness x LIL Collision ---
    ax2.axvspan(-1.35, 1.35, color=GRAY, alpha=0.14)
    ax2.axvline(-1.35, color=GRAY, ls="--", lw=0.9)
    ax2.axvline(1.35,  color=GRAY, ls="--", lw=0.9)
    ax2.axhline(0.5, color="#bbbbbb", ls="--", lw=0.9)
    p_curve = 0.5 + 0.24 * np.tanh(0.55 * c)
    ax2.plot(c, p_curve, color=BLUE, lw=2.0)
    y_edge = 0.5 + 0.24 * np.tanh(0.55 * 1.35)
    ax2.scatter([1.35], [y_edge], color=RED, s=24, zorder=5)
    ax2.annotate("", xy=(-1.35, 0.24), xytext=(1.35, 0.24),
                 arrowprops=dict(arrowstyle="<->", color="#222222", lw=1.3))
    ax2.text(0, 0.17, r"LIL swings $\Delta c \asymp \sqrt{t\log\log t}$", ha="center", fontsize=8)
    ax2.annotate("", xy=(1.65, 0.5), xytext=(1.65, y_edge),
                 arrowprops=dict(arrowstyle="<->", color=RED, lw=1.6))
    ax2.text(1.78, 0.5 + (y_edge - 0.5) / 2, "Forced gap\n" + r"$\Omega(t^{-1/8}\log\log t)$",
             color=RED, va="center", fontsize=7.8, fontweight="bold")
    ax2.text(0, 0.90, "Visited i.o. a.s. (LIL)", color=GRAY, ha="center", fontsize=7.8)
    ax2.set_title(r"(b) Smoothness $\times$ LIL Swings Collision", fontweight="bold")
    ax2.set_xlabel(r"Opponent cumulative count $c$")
    ax2.set_ylabel(r"Table strategy $p(t,c)$")
    ax2.set_xlim(-3, 3.2); ax2.set_ylim(0.12, 0.98)
    ax2.set_xticks([0]); ax2.set_xticklabels([r"$t/2$"]); ax2.set_yticks([0.5])

    plt.tight_layout()
    fig.savefig(f"{out_prefix}.pdf")
    fig.savefig(f"{out_prefix}.png", dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    draw_upper_bound()
    draw_lower_bound()
    print("Generated both Yuxin Chen style principle diagrams (PDF + PNG).")
