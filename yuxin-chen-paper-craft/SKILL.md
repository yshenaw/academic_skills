---
name: yuxin-chen-paper-craft
description: >-
  All-in-one Yuxin Chen (UPenn) academic paper writing, experiment placement,
  and figure/diagram craft skill for theoretical ML, statistical estimation,
  online learning/game theory, and nonconvex optimization papers. Combines:
  (1) Yuxin Chen's pre-AI writing voice (15.8k section-tagged corpus + Logic
  Cards + Literature Summary Table + Proof Architecture + active We/our voice),
  (2) Yuxin Chen's 5-slot experiment insertion blueprint & synthetic/mechanism
  experiment design, (3) publication-grade data plots (Matplotlib rcParams) and
  3 conceptual/proof-architecture diagram archetypes (思路图), and (4) a
  self-contained local style linter (`scripts/style_lint.ps1`).
---

# Yuxin Chen Academic Writing, Experiments & Figures Compiler

> **Voice Identity (Measured across 5 Pre-AI papers, 47.4k words)**: Crisp, architectural, visually-anchored theoretical prose (`avg_word_len 5.03` target `< 5.20`, `sent_mean 23.3` target `20–26`, `CV 0.539` target `>= 0.45`, **compact paragraphs `~80` words**, active `we/our 18.8/1k` target `15–25/1k`, `passive 17.5%` target `< 21%`, low formal transitions `6.4%` target `< 8%`, **signature high parenthetical density `23.7%–30.7%`**, zero em-dashes, zero participial tails).

---

## Step 1: Load the Golden Corpus & Few-Shot Exemplars Once (Prefix-Cache Friendly)

Before drafting or rewriting, read BOTH files in `./resources/` once so the static prefix stays in KV cache across subsections:
1. [yuxin_chen_15k_corpus.txt](./resources/yuxin_chen_15k_corpus.txt) (~15.8k words, tagged by `[INTRO/SURPRISE]`, `[FORMULATION/METHOD]`, `[MAIN_RESULTS]`, `[PROOF_ARCH]`, `[NUMERICAL]` across 5 Pre-AI Yuxin Chen papers).
2. [yuxin_chen_exemplars.md](./resources/yuxin_chen_exemplars.md) (**12 concrete Few-Shot exemplars**: 3 paired `Logic Card → Prose` examples with strong active `We/our`, 2 authentic Yuxin Chen `Table 1` LaTeX templates, 4 verbatim figure captions + plot recipes, and 3 conceptual/proof-architecture diagram recipes).
- For runnable Matplotlib code generating Yuxin Chen-style 1×2 vector principle diagrams, see [plot_principle_diagrams_example.py](./scripts/plot_principle_diagrams_example.py).

---

## Part A: Writing Architecture, Progression & Prose Rules

### 1. The 4 Paragraph-Level "Feel" Rules
1. **High-Parenthetical Compactness (`70–95` words/para)**: Tuck secondary conditions, literature contrasts, and concrete special cases cleanly into parentheses `(e.g., when $r = O(1)$ and $\kappa = O(1)$)` so the main clause stays short and direct.
2. **Problem-First Results + Literature Summary Table (Table 1)**:
   - Include a crisp **Literature Comparison Table** near the end of `Introduction` or start of `Main Results` (`Prior theory vs. our theory`): rows = prior works + **This paper** (bold bottom row); columns = exact structural axes (`Feedback / Assumptions`, `Algorithm / Metric`, `Rate / Sample Complexity`, `Lower Bound / Tightness`, `Scope / Robustness`).
   - Right after each theorem, unpack its rate/optimality in plain English and point directly to the gap closed in Table 1.
3. **Zero "In this section, we first..." Boilerplate**: Transition between sections by carrying forward the exact technical question left open by the previous section.
4. **Theorem & Lemma Writing Blueprint (5 Rules)**:
   - **3-Sentence Cadence (`Fix/Let → Suppose/Assume → Then ...`)**: Sentence 1 anchors the model/ground truth; Sentence 2 states minimal quantitative regime conditions (`Instate Assumptions ...` / `Suppose that ...`); Sentence 3 delivers the exact conclusion in display math.
   - **Hide Ugly Constants**: Never clutter theorem statements with numerical constants like `1024 c_3^2`; use `for some sufficiently large (resp. small) constant $C>0$ (resp. $c>0$)` or $\lesssim / \gtrsim$ so the dominant rate stands out.
   - **Sans-Serif Title Tag & `subequations`**: Tag major theorems with `\begin{theorem}[\textsf{...}]` and align multi-part/multi-norm guarantees inside `\begin{subequations}\begin{align}...\end{align}\end{subequations}`.
   - **Explicit Scaling on Display**: Always show the exact explicit rate (`t^{-1/8}\log\log t`, `\sigma\sqrt{nr/p}`), never hide it behind black-box symbols (`there exists \epsilon_t \to 0`).
   - **Mandatory Post-Theorem Unpacking**: Immediately follow `\end{theorem}` with 1–2 crisp paragraphs covering *(i) In words*, *(ii) Contrast with Table 1*, and *(iii) Optimality / Tightness*.
5. **Proof Architecture Feel**: Dedicate a clean section titled **`Architecture of the proof`** or **`A peek at our technical approach`** broken into numbered modular H2s (`Step 1: ...`, `Step 2: ...`, `Step 3: ...`), explaining *why* naive proof techniques fail before introducing the core trick. Push routine algebra to the appendix.

### 2. Logic Card Template (Flow-to-Prose — 1 Subsection = 2–4 Cards)
```yaml
[Section: Intro/Surprise / Formulation / MainResults / ProofArch / Numerical]
H2: <question-driven or architectural step title>
P1:
  hook_or_question: <the theory-practice gap, numerical surprise, or proof bottleneck>
  chain: <2–4 rough logical steps in exact order, Chinese or English>
  facts: <rates, sample/iteration complexity, regimes, figure/table ref, \cite{}, \ref{}>
  fig_trigger: <optional: if inserting a surprise/mechanism plot here, state its 1-sentence visual punchline>
```
- **Rewriting a Heavy AI Draft (De-Shelling)**: Never paraphrase sentence-by-sentence. Mentally strip the draft to an **Atomic Fact Sheet** (only models, rates, proof steps, numbers, citations), then re-draft cleanly in Yuxin Chen's voice.

### 3. The 5 Hard Red Lines (Never Violate)
1. **Plain English (`avg_word_len < 5.20`) & Active `We/our` Agency (`15–25/1k`)**: Avoid inflated AI nominalizations (`facilitates`, `considerations`, `operational scaffolding`, `substantially`, `consistently`). Keep active author agency (`We construct`, `We prove`, `our theory`, `we establish`) rather than overusing inanimate subjects (`This paper settles...`, `The barrier stems from...`).
2. **Zero 2026 AI Structural Tics**:
   - **0 em-dashes** (`—`, `---`, `--` as appositives). Use parentheses, commas, or two sentences.
   - **0 participial tails** (`, forcing ...`, `, making ...`, `, leading to ...`, `, enabling ...`, `, achieving ...`, `, thereby ...`). Split into crisp sentences.
   - **0 hype adverbs & clichés**: `Crucially`, `Notably`, `Importantly`, `Fundamentally`, `Critically`, `Seamlessly`, `Delve`, `Realm`, `Leveraging`, `Unlocks`, `Circumvent`, `Streamlined`, `Rather than` / `Not merely` reflexes.
3. **Low Bureaucratic Transitions (`< 8%`), High Parentheticals (`20–30%`)**: Cut `Moreover,`, `Furthermore,`, `Additionally,`, `Consequently,`. Use crisp structural signposts (`Step 1`, `In words,`, `More concretely,`) and parenthetical clarifications.
4. **Compact Paragraphs & Strong Sentence Contrast**: Target **70–95 words/paragraph** with natural variation (`ParaCV >= 0.45`) and sentence-length contrast (`CV >= 0.45`).
5. **100% Technical Fidelity**: Preserve every rate, assumption, symbol, figure reference, `\cite{}`, and `\ref{}`. Never invent numbers or citations.

---

## Part B: When & How to Insert Experiments (Yuxin Chen's 5-Slot Blueprint)

Never exile all figures to a late `Numerical Experiments` section. Embed experiments directly where the reader needs visual proof:

| Slot & Location | Experiment / Figure Role | When to Insert |
| :--- | :--- | :--- |
| **1. Intro (Before Any Theorem)** | **Numerical Surprise / Theory-Practice Gap** | Your main claim disproves a conjecture, breaks conventional wisdom, or closes a theory-practice gap. Insert **1–2 minimal synthetic plots inside Intro** before stating theorems. |
| **2. Immediately After Main Results** | **Multi-Norm Scaling & Phase-Transition Check** | Verify the exact predicted slope (log-log or vs. $\sqrt{n}$ / $t^{-\alpha}$) or sharp recovery threshold right beside the theorem. |
| **3. Inside Proof Architecture** *(Signature!)* | **Lemma-Level Mechanism Verification** | Plot the **exact intermediate quantity** in your proof (e.g., incoherence measure, $(\alpha_t, \beta_t)$ dynamics, leave-one-out distance, convex-nonconvex proximity, rescaled deviation envelope) right next to the lemma/induction hypothesis. |
| **4. Late `Numerical Experiments` (Optional)** | **Distributional Calibration & Estimator Comparison** | Systematic Q-Q plots (200 trials vs. $\mathcal{N}(0,1)$), empirical CI coverage, or head-to-head estimator comparisons. |
| **5. Inside `Discussions` (End)** | **Beyond-Assumption Robustness Check** | 1 compact plot showing the phenomenon survives when a key theoretical assumption (e.g., Gaussian design, exact counts) is relaxed. |

### 6 Experiment Design Rules
1. **Canonical Clean Synthetic Setup**: Pick standard dimensions ($n \in \{500, 1000\}$, $r \in \{5, 10\}$, $\sigma = 10^{-3}$, constant $\eta_t \equiv 0.1$) and set tuning parameters directly by the theoretical formula—zero hyperparameter grid clutter.
2. **Plot Intermediate Theoretical Quantities**: Track optimization vs. statistical error together, signal vs. orthogonal components, incoherence/LOO gaps, or rescaled deviations.
3. **Overlay Multiple Norms**: Plot $\|\cdot\|_{\mathrm{F}}$, $\|\cdot\|$, $\|\cdot\|_{2,\infty}$, $\|\cdot\|_\infty$ on the same axes when proving stronger norm guarantees.
4. **Linearize Theory via Axes**: Linear/multi-stage convergence → **Semilog-Y**; power-law scaling → **Log-Log** (with dashed theoretical reference slope); $O(\sigma\sqrt{n})$ → **X-axis = $\sqrt{n}$**; recovery threshold → **Success rate vs. $p$**; normality → **Q-Q plot**.
5. **Clean Monte Carlo Protocol**: Average curves over **20–50 independent trials**; run **200 independent trials** for Q-Q / distributional checks.
6. **Natural Theoretical Baselines**: Compare spectral vs. random init, convex vs. nonconvex, exact vs. perturbed feedback, or standard no-regret vs. proposed algorithm.

---

## Part C: Publication-Grade Data Plots & Conceptual Proof Diagrams (思路图)

### 1. Data Plots & Self-Contained Captions
- **Layout**: **1×2 or 1×3 horizontal strips** (`6.5–6.75 in × 2.1–2.5 in`), white background, thin dashed gridlines, Computer Modern math font (`mathtext.fontset="cm"`), exact LaTeX notation on axes, colorblind-safe Okabe-Ito lines (`#0072B2`, `#D55E00`, `#009E73`, `#222222`, `#7F7F7F`), exported as vector PDF (`pdf.fonttype = 42`).
- **2-Sentence Caption Formula**:
  - *Sentence 1*: `(a) [Exact math quantity] vs. [X-axis], and (b) [Quantity 2] vs. [X-axis], plotted semilogarithmically / in a log-log plot.`
  - *Sentence 2*: `The results are reported for [all exact parameters], averaged over [N] independent trials.`

```python
import matplotlib.pyplot as plt
plt.rcParams.update({
    "font.family": "serif", "mathtext.fontset": "cm", "font.size": 9,
    "axes.titlesize": 9.5, "axes.labelsize": 9, "xtick.labelsize": 8,
    "ytick.labelsize": 8, "legend.fontsize": 8, "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "grid.alpha": 0.28,
    "grid.linestyle": "--", "lines.linewidth": 1.8, "lines.markersize": 4.5,
    "pdf.fonttype": 42, "ps.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.03,
})
```

### 2. Conceptual & Proof-Architecture Diagrams (思路图 / Intuition Diagrams) — Yuxin Chen's REAL Visual DNA

Before drawing any conceptual or proof-architecture diagram, **visually inspect the 5 original Yuxin Chen reference PDFs bundled in `./resources/diagram_refs/`** (`incoherence_ball.pdf`, `Unregularized_convergence.pdf`, `LOO_illustration.pdf`, `loo_revised.pdf`, `independence_region_2D.pdf`) and follow his exact Keynote/Illustrator/TikZ minimalist visual grammar:

1. **ZERO Axes, ZERO Ticks, ZERO Frame Borders, ZERO English Sentences Inside the Figure**:
   - Float pure geometric shapes directly on a clean white canvas.
   - Put **only 3–5 giant, bold serif LaTeX math symbols** per panel ($\bm{x}^\natural, \bm{x}^0, \bm{x}^1, \{\bm{x}^t\}, \{\bm{x}^{t,(l)}\}, \bm{a}_l, p(t,c), \Delta c, \Delta p$). All verbal explanation belongs in the LaTeX `\caption{...}`.
2. **Exact Yuxin Chen Color & Texture Palette**:
   - **Good / feasible region**: **45° diagonal light-blue hatched stripes (`#9DC3E6`)** (or soft periwinkle `#A9C4E4`) bounded by **thick dashed sky-blue circles or lines (`#5B9BD5`)**.
   - **Original iterate trajectory**: **chunky dashed orange arrows (`#ED7D31`)** starting from a solid orange dot.
   - **Auxiliary / perturbed / forbidden trajectory**: **chunky dashed crimson-red arrows (`#C00000`)** starting from a solid crimson dot.
   - **Optimum / equilibrium**: one **large solid black dot** (`#000000`) + giant bold LaTeX symbol ($\bm{x}^\natural$ or $\bm{p}^\star$).
   - **Matrices, datasets, or count tables** (`loo_revised.pdf`): **clean square color tiles** with white gaps (warm orange shades `#FBE5D6 / #F4B183 / #ED7D31 / #C55A11`, sky-blue `#5B9BD5` for highlighted vectors/bands, pale gray `#EDEDED` + one **bold red `#FF0000` strikethrough/slice line**).
3. **3 Signature Archetypes**:
   - **Archetype 1 — Good-Region & Escape/Lock-In (`incoherence_ball.pdf`, `Unregularized_convergence.pdf`)**: Concentric dashed sky-blue circles + hatched good region around black dot $\bm{x}^\natural$; chunky dashed orange/crimson arrows stepping in or escaping.
   - **Archetype 2 — Coupled Trajectories (`LOO_illustration.pdf`)**: Diagonal hatched corridor + two chunky dashed trajectories (orange original + crimson auxiliary) hugging tightly together inside the corridor.
   - **Archetype 3 — Colored-Tile Matrix / Lookup-Table Slice (`loo_revised.pdf`)**: Square tile grid for matrix/table + bold red slice/drop line highlighting the exact row/column analyzed.
- **Tooling**: Export crisp vector PDF/SVG via **TikZ, Keynote/Illustrator/Figma, SVG, or axis-free Matplotlib** (see `./resources/yuxin_true_intuition_example.html` and `./scripts/plot_principle_diagrams_example.py`). Never use raster AI image generators for math diagrams.

---

## Step 4: Local Deterministic Style Lint & Surgical Fix

After drafting a subsection to a `.tex` or `.txt` file, run the bundled linter (strips `table`/`figure`/`equation` environments automatically):
```powershell
powershell -ExecutionPolicy Bypass -File "./scripts/style_lint.ps1" -Path "<draft_file.tex>" -Profile yuxin
```
- If `PASS (GREEN)` and no `[WARN]`: done—do not over-edit.
- If `NEEDS SURGICAL FIX`: fix **only** the flagged sentences (`[S#]`). If `[WARN] Low active We/our agency` triggers, convert 2–3 inanimate-subject sentences to active `We ... / our ...` phrasing.
