---
name: ml-figure-design
description: >-
  Publication-grade figure planning and visual craft guide for ML, AI systems,
  evaluation, benchmark, and theoretical ML papers. Fuses Keyulu Xu (counterexample
  visuals, computation-graph alignment, 3-color OOD extrapolation), Bo Li
  (LLaVA-OneVision concrete-to-abstract & upgrade stacks, LMMs-Eval trilemma,
  Video-MMMU cognitive ladders), Kaiming He (Baseline vs. Ours contrast, crisp
  ablation strips), Yifei Shen (instance routing & closed-loop visuals), and
  Yuxin Chen (publication Matplotlib vector styling & proof diagrams). Use
  whenever deciding when to draw a figure, choosing a figure archetype, writing
  captions, or generating publication-ready vector SVG/PDF plots.
---

# ML & AI Paper Figure Design Guide (Keyulu Xu + Bo Li + Kaiming He + Yifei + Yuxin Chen)

> **Core Principle**: Never draw bloated 15-box engineering pipelines with crossing arrows. Every figure must compress **one central insight** into a visual symbol a reader grasps in 3 seconds—and wants to screenshot for their slides.

---

## Step 1: When Should You Draw a Figure? (3 Golden Rules)

1. **Draw Method Figures ONLY When There Is Visual Contrast (`Baseline vs. Ours`)**
   - Never draw an isolated `Input -> Module A -> Module B -> Output` pipeline.
   - Always pair **(a) why the existing approach breaks or bottlenecks** next to **(b) our minimal structural change** (highlighting only the 1–2 changed pathways).
2. **Draw Information Flow / Structure / Geometry — Do NOT Force Diagrams for Pure Loss Terms**
   - **Must draw**: Multi-stream routing, graph/tree message passing, spectral/geometric alignment, train-vs-inference execution differences, trilemma trade-offs, cognitive task taxonomies.
   - **Do NOT force a box diagram**: Adding a scalar regularizer, tweaking an LR schedule, or weighting a loss. Use a **4-line Algorithm box** or a **1×3 ablation curve strip** instead.
3. **Plan a 3–4 Figure Narrative Arc Upfront**
   - **Fig 1 (Page 1–2 Teaser / Surprise)**: One immediate cognitive hook—a Pareto frontier, a Trilemma, or a "simple beats complex" numerical surprise (`Sparse MoE` Fig 1, `LMMs-Eval` Fig 1).
   - **Fig 2 (Core Method / Mechanism)**: Concrete instance + contrast (`Baseline vs. Ours` or `Concrete Instantiation <-> Unified Form`).
   - **Fig 3 (Mechanism / Ablation Strip)**: `1×3` or `1×4` horizontal vector data plot proving *why* it works (probes, routing weights, scaling curves, 3-color OOD extrapolation).
   - **Fig 4 (Closed-Loop Visual, Optional)**: Return to concrete examples visually confirming Fig 2's claimed mechanism (`Sparse MoE` Fig 3 CUB-DG router overlay).

---

## Step 2: Pick the Right Figure Archetype by Paper Genre

### Genre A: Method, Theory & Mechanism Papers (Keyulu Xu + Kaiming He + Yifei + Yuxin Chen)
1. **Counterexample Visual (`GIN` — Keyulu Xu)**
   - Instead of abstract blocks, draw minimal colored node/multiset/vector counterexamples showing side-by-side where the baseline collapses (`Mean` / `Max` / single-stream) and where our method separates them (`Sum` / asymmetric two-stream).
2. **Computation-Graph & Formula Alignment (`Algorithmic Alignment` / `Invariant DG`)**
   - Place the **algorithm/causal graph** on the left and the **neural computation graph / loss terms** on the right in 1-to-1 alignment so the reader immediately sees *why* the architecture matches the problem structure.
3. **3-Color OOD / Extrapolation Plot (`Extrapolation` — Keyulu Xu)**
   - Strictly 3 restrained colors: **Gray = ground truth**, **Blue = in-distribution (ID)**, **Black = out-of-distribution (OOD)**—making linear collapse or saturation unmistakable without even reading the legend.
4. **Concrete-Instance Routing & Closed-Loop Visual (`Sparse MoE` — Yifei + Bo Li)**
   - Feed actual concrete pieces (image patches, 3 lines of code, 1 short trajectory) through the router/module instead of generic `[Token Embedding]` boxes, then close the loop in Experiments with a heatmap/overlay on real samples.
5. **Geometric Good-Region & Trajectory Triptych (`Yuxin Chen` 思路图)**
   - For optimization/theory proofs: `1×3` panels showing `(a) Good Region` (translucent shaded ball/strip) -> `(b) Naive Escape` -> `(c) Coupled/Regularized Trajectory Staying Inside`.

### Genre B: Foundation Models, Systems, Eval & Benchmarks (Bo Li's 3 Flagship Archetypes)
6. **Concrete Instantiation <-> Unified General Form & Upgrade Stack (`LLaVA-OneVision` — Bo Li)**
   - **Architecture Fig**: Left side shows concrete multi-scenario inputs (Single-Image / Multi-Image / Video -> Encoder -> LLM); right side abstracts the exact same flow into a clean **General Form**.
   - **Mechanism Upgrade Fig**: Stack **Bottom = Original scheme** directly below **Top = Upgraded scheme** (e.g., Original AnyRes vs. Higher AnyRes) so the structural delta is visible at a glance.
7. **Trilemma / Trade-Off Breakthrough (`LMMs-Eval` — Bo Li)**
   - Anchor a clean geometric triangle on 3 conflicting desiderata (e.g., *Wide Coverage × Low Cost × Zero Contamination*) and attach each of your framework's core modules directly to the edge/vertex it resolves. Ideal for evaluation, infra, and agent-harness papers.
8. **Cognitive Ladder + Real Example Strip (`Video-MMMU` — Bo Li)**
   - For benchmark/capability papers: arrange evaluation levels as an ascending **3-step ladder** (e.g., *Perception -> Comprehension -> Adaptation*), pairing every step with 1 real visual/text example and a clear delta metric (e.g., $\Delta_{\text{knowledge}}$).

---

## Step 3: The 5 Visual Craft Iron Laws (Color & Typography Spec)

1. **Modern Low-Saturation Academic Palette (Never Saturated Default Colors)**:
   - Fold standard blocks (`LayerNorm`, `Dropout`, `FFN`) into neutral slate gray (`#F8FAFC` fill, `#CBD5E1` border).
   - **For Conceptual / Method Diagrams** (Bo Li / Kaiming He / modern ICLR-NeurIPS aesthetic): use at most **2 muted academic accents** on pure white `#FFFFFF` with charcoal text `#1E293B` (never harsh `#000000`):
     - Primary Slate Blue: `#2B5B84` (soft tint `#EBF3FA`)
     - Accent Terracotta: `#C85A32` (soft tint `#FDF1EC`)
     - Optional Auxiliary Sage: `#3A8E7C`
   - **For Multi-Curve Data Plots**: high-contrast colorblind-safe Okabe-Ito (`#0072B2`, `#D55E00`, `#009E73`, `#1E293B`, `#8C8C8C`) paired with distinct linestyles (`-`, `--`, `:`). Zero gradients, zero 3D shadows.
2. **Strict Dual-Font Typography (Zero Font Clash)**:
   - **All UI labels, panel titles, badges, axis labels**: clean modern sans-serif (`Helvetica Neue` / `Inter` / `Arial`, SemiBold `13–14px` titles, Medium `10–11px` labels).
   - **All mathematical variables & equations**: serif italic (`Times New Roman` / `STIX Two` / Computer Modern), always using **real sub/superscripts** (`<tspan baseline-shift="sub/super">` in SVG or `$x_i^2$` in LaTeX/Matplotlib)—never raw underscores (`λ_K`) or misaligned Unicode subscripts.
3. **Visual Graphic, NOT a Text Flowchart (Zero Prose Sentences Inside Figures!)**:
   - **Hard Ban**: Never put explanatory sentences, bullet lists, or "Key Insight / Takeaway" paragraphs inside a figure—all prose belongs strictly in `\caption{}`.
   - **Use Visual Primitives**: Replace text boxes with real visual icons/thumbnails (waveforms, image patches, document icons, colored embedding vector bars, geometric trapezoid layers, clean graph nodes). Keep every in-figure text label to **1–3 words or a single math symbol** ($G$, $x_1$, $\tilde{\bm{L}}$).
4. **One Idea Per Panel (`1×2` or `1×3` Horizontal Strips)**: Split complex stories into `(a)`, `(b)`, `(c)` reading left-to-right along your narrative chain (`Problem -> Mechanism -> Gain`).
5. **Bold-Conclusion Self-Contained Captions**:
   - **Sentence 1 (Bold takeaway)**: `\textbf{One-sentence core conclusion that stands alone.}`
   - **Sentence 2–3**: Explain `(a)`, `(b)`, `(c)` and list exact experimental settings (model scale, dataset, trials) so the figure is understandable without reading the body text.

---

## Step 4: Tooling & Export Protocol

- **All Data Plots, Curves, Heatmaps & Spectral Plots**: Always generate via **Python Matplotlib** using `./scripts/plot_template.py` and export **vector PDF** (`pdf.fonttype = 42`, Computer Modern math, `3.25 in` single-column / `6.75 in` full-width).
- **Method Contrast & Conceptual Diagrams**: Generate a clean **vector SVG or TikZ** layout skeleton first (exact coordinates, crisp alignment, exact math labels), then polish in **Figma / Illustrator / PowerPoint (export vector PDF)** if needed.
- **Never** use raster AI image generators for mathematical or architectural diagrams with text/equations.
