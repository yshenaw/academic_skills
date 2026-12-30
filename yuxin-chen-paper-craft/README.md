# Yuxin Chen Paper Craft Skill (`yuxin-chen-paper-craft`)

A self-contained Agent Skill for drafting and polishing theoretical ML, statistical estimation, online learning / game theory, and nonconvex optimization papers in **Yuxin Chen's (UPenn)** style—covering prose, Literature Comparison Tables, 5-slot experiment placement, Matplotlib data plots, and conceptual/proof-architecture diagrams (思路图).

## Contents
- `SKILL.md` — Complete writing, experiment placement, figure craft, and diagram instructions.
- `resources/yuxin_chen_15k_corpus.txt` — 15.8k-word Pre-AI golden corpus extracted from 5 Yuxin Chen papers and tagged by `[INTRO/SURPRISE]`, `[FORMULATION/METHOD]`, `[MAIN_RESULTS]`, `[PROOF_ARCH]`, and `[NUMERICAL]`.
- `resources/yuxin_chen_exemplars.md` — 12 concrete Few-Shot exemplars (3 paired Logic Card → Prose, 2 authentic Table 1 LaTeX templates, 4 verbatim figure captions + plot recipes, and 3 conceptual/proof diagram recipes).
- `resources/diagram_refs/` — 5 original Yuxin Chen conceptual diagram PDFs (`incoherence_ball.pdf`, `Unregularized_convergence.pdf`, `LOO_illustration.pdf`, `loo_revised.pdf`, `independence_region_2D.pdf`) as multimodal visual Few-Shot references.
- `resources/yuxin_true_intuition_example.html` — Ready-to-open pure vector SVG example applying Yuxin Chen's axis-free visual grammar to a 1×3 intuition triptych.
- `scripts/plot_principle_diagrams_example.py` — Ready-to-run Matplotlib script generating 1×2 vector PDF diagrams.
- `scripts/style_lint.ps1` — Deterministic local PowerShell linter (checks word length, sentence rhythm, active `We/our` agency, 0 em-dashes, 0 participial tails, 0 AI hype adverbs; automatically strips LaTeX `table`/`figure`/`equation` environments).

## Installation
Unzip `yuxin-chen-paper-craft.zip` into your agent's skills directory:
- **Antigravity**: `~/.gemini/config/skills/yuxin-chen-paper-craft/` (Windows: `C:\Users\<you>\.gemini\config\skills\yuxin-chen-paper-craft\`)
- **Claude Code / Cursor / Codex**: Copy the `yuxin-chen-paper-craft/` folder into your global or project `.claude/skills/` (or `.cursor/skills/`) directory.

## Quick Usage
1. Ask your agent to load `yuxin-chen-paper-craft` and give it a rough **Logic Card** (Chinese or English bullets) for 1 subsection (2–4 paragraphs), or paste an existing draft to de-shell and rewrite.
2. Run the local linter on any drafted `.tex` file:
   ```powershell
   powershell -ExecutionPolicy Bypass -File ".\scripts\style_lint.ps1" -Path "path\to\intro.tex" -Profile yuxin
   ```
