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

### [`yuxin-chen-paper-craft/`](./yuxin-chen-paper-craft/)
All-in-one **Yuxin Chen (UPenn)** writing, theorem, experiment, and diagram compiler for statistical theory, nonconvex optimization, online learning / game theory, and theoretical ML:
- **15.8k Pre-AI Golden Corpus + 14 Concrete Few-Shot Exemplars**: Tagged by `[INTRO/SURPRISE]`, `[FORMULATION/METHOD]`, `[MAIN_RESULTS]`, `[PROOF_ARCH]`, and `[NUMERICAL]` across 5 Yuxin Chen papers, paired with Logic Card → Prose examples, authentic `Prior theory vs. our theory` Table 1 templates, and verbatim captions.
- **Theorem & Proof Architecture Blueprint**: 5-rule Yuxin Chen Theorem formatting (`[\textsf{...}]` + `Fix/Suppose/Then` + `subequations` + hidden constants + post-theorem unpacking) and `Step 1 / Step 2 / Step 3` proof architecture.
- **5-Slot Experiment Placement & Matplotlib Craft**: Intro Numerical Surprise, Main Results multi-norm/phase-transition plots, Lemma-level mechanism plots, 200-trial Q-Q calibration, and Discussion robustness checks.
- **Authentic Intuition Diagrams (思路图) with Visual Refs**: Bundles 5 original Yuxin Chen conceptual diagram PDFs ([`resources/diagram_refs/`](./yuxin-chen-paper-craft/resources/diagram_refs/)) capturing his axis-free, diagonal-hatched blue, chunky dashed orange/crimson arrow visual DNA.
- **Local Style Linter**: [`style_lint.ps1`](./yuxin-chen-paper-craft/scripts/style_lint.ps1) (strips LaTeX `table`/`figure`/`equation` environments automatically and checks active `We/our` agency).

## Quick Start

1. **Agent Skill (Antigravity / Claude Code / Codex / Cursor)**:
   Copy the desired skill folder (e.g., [`yifei-academic-style/`](./yifei-academic-style/) or [`yuxin-chen-paper-craft/`](./yuxin-chen-paper-craft/)) into your skills directory (e.g., `~/.gemini/config/skills/` or `~/.claude/skills/`).
2. **Gemini Gem / ChatGPT Custom GPT**:
   Paste `SKILL.md` (or `gem_gpt/system_instructions.md`) into **Instructions** and upload the `resources/` corpus files into **Knowledge**.

See each skill's `README.md` for detailed instructions and Logic Card examples.