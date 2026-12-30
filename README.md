# Academic Skills for Paper Writing

Curated agent skills, reference corpora, and Gemini Gem / ChatGPT Custom GPT bundles for academic paper writing, de-AI refinement, and pre-submission paper auditing.

## Available Skills

### [`yifei-academic-style/`](./yifei-academic-style/)
Yifei Shen's upgraded academic writing compiler & paper auditor (**50% Yifei Peak + 35% Keyulu Xu + 15% Kaiming He**):
- **Academic Mode**: Conclusion-style H2 titles, Theory Feel (Intuition → Formal Statement → Design Takeaway), and Ablation Feel (1 controlled variable per short paragraph, mechanistic attribution).
- **Essay / 乐子文 Mode**: Deadpan Clarity for playful / myth-busting research essays and system tech reports (`Limitations` / `FAQ`).
- **Logic Card → Prose Compilation**: Write 2–4 rough bullet points per paragraph and compile directly into crisp, active-voiced English (`avg_word_len < 5.35`, zero em-dashes, zero participial tails).
- **7-Lens Paper Audit**: Checks missing ablations (Kaiming Subtraction, Fair-Budget Orthogonality, Mechanistic Verification, Keyulu Extrapolation & Failures, Scaling & Systems Reality), Inter-Section Flow, and Minimal Theory Design (Yifei + Keyulu Xu paired Negative + Positive theorems).
- **Local Style Linter**: Cross-platform [`style_lint.py`](./yifei-academic-style/scripts/style_lint.py) & Windows [`style_lint.ps1`](./yifei-academic-style/scripts/style_lint.ps1).

### [`ml-figure-design/`](./ml-figure-design/)
Publication-grade figure planning & visual craft guide fusing **Keyulu Xu + Bo Li + Kaiming He + Yifei Shen + Yuxin Chen**:
- **8 Master Figure Archetypes** routed by paper genre: Counterexample Visuals (`GIN`), Computation-Graph Alignment (`Algorithmic Alignment`), 3-Color OOD Extrapolation, Concrete-Instance Routing (`Sparse MoE`), Geometric Proof Triptychs (`Yuxin Chen`), Concrete↔Abstract & Upgrade Stacks (`LLaVA-OneVision`), Trilemma Breakthroughs (`LMMs-Eval`), and Cognitive Ladders (`Video-MMMU`).
- **5 Visual Craft Iron Laws** + Bold-Conclusion Caption formula + [`plot_template.py`](./ml-figure-design/scripts/plot_template.py) for vector PDF Matplotlib plots.

## Quick Start

1. **Agent Skill (Antigravity / Claude Code / Codex / Cursor)**:
   Copy [`yifei-academic-style/`](./yifei-academic-style/) into your skills directory (e.g., `~/.gemini/config/skills/yifei-academic-style/` or `~/.claude/skills/yifei-academic-style/`).
2. **Gemini Gem / ChatGPT Custom GPT**:
   Paste [`yifei-academic-style/gem_gpt/system_instructions.md`](./yifei-academic-style/gem_gpt/system_instructions.md) into **Instructions** and upload [`yifei-academic-style/resources/yifei_xu_he_15k_corpus.txt`](./yifei-academic-style/resources/yifei_xu_he_15k_corpus.txt) into **Knowledge**.

See [`yifei-academic-style/README.md`](./yifei-academic-style/README.md) for detailed instructions and Logic Card examples.
