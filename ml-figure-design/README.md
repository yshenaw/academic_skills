# ML & AI Paper Figure Design Skill

Publication-grade figure planning and visual craft guide fusing **Keyulu Xu**, **Bo Li**, **Kaiming He**, **Yifei Shen**, and **Yuxin Chen**.

## What This Skill Solves
1. **When to draw a figure** (and when to use a 4-line algorithm box or ablation curve instead of a bloated pipeline diagram).
2. **8 Master Figure Archetypes** routed by paper genre:
   - *Theory / Method / Mechanism*: Counterexample Visual (`GIN`), Computation-Graph Alignment (`Algorithmic Alignment` / `Invariant DG`), 3-Color OOD Extrapolation (`Extrapolation`), Concrete-Instance Routing (`Sparse MoE`), Geometric Proof Triptych (`Yuxin Chen`).
   - *Foundation Models / Systems / Eval / Benchmarks*: Concrete↔Abstract & Upgrade Stack (`LLaVA-OneVision`), Trilemma Breakthrough (`LMMs-Eval`), Cognitive Ladder + Real Examples (`Video-MMMU`).
3. **5 Visual Craft Iron Laws** (Okabe-Ito 2-accent palette, white background, 100% LaTeX symbol fidelity, bold-conclusion captions).
4. **Ready-to-Run Matplotlib Template**: [`scripts/plot_template.py`](./scripts/plot_template.py) for vector PDF publication plots.

## Usage
- **Agent Skill**: Copy `ml-figure-design/` into `~/.gemini/config/skills/` or `~/.claude/skills/`.
- **Gemini Gem / ChatGPT Custom GPT**: Paste [`gem_gpt/system_instructions.md`](./gem_gpt/system_instructions.md) into Instructions.
- **Example Prompt**:
  > *"Using `ml-figure-design`, audit the figures in my draft `.tex`, tell me which 3–4 figures will make the narrative strongest, and generate a vector SVG / Matplotlib script for Figure 2."*
