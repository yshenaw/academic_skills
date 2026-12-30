# Yuxin Chen Paper Craft Skill (`yuxin-chen-paper-craft`)

A self-contained Agent Skill for drafting and polishing theoretical ML, statistical estimation, online learning / game theory, and nonconvex optimization papers in **Yuxin Chen's (UPenn)** style—covering prose, Literature Comparison Tables, 5-slot experiment placement, Matplotlib data plots, and conceptual/proof-architecture diagrams (思路图).

## Contents
- `SKILL.md` — Complete writing, experiment placement, figure craft, and diagram instructions.
- `resources/yuxin_chen_15k_corpus.txt` — 15.8k-word Pre-AI golden corpus extracted from 5 Yuxin Chen papers and tagged by `[INTRO/SURPRISE]`, `[FORMULATION/METHOD]`, `[MAIN_RESULTS]`, `[PROOF_ARCH]`, and `[NUMERICAL]`.
- `resources/yuxin_chen_exemplars.md` — 14 concrete Few-Shot exemplars (Logic Card → Prose, Table 1 LaTeX templates, verbatim captions, diagram recipes, and Theorem templates).
- `resources/diagram_refs/` — **12 original Yuxin Chen figure & diagram PDFs** spanning all 7 visual families (geometric regions/trajectories, colored-tile matrices, growing-epoch chevron timelines, layered graphs, zoom-in phase portraits, semilog/log-log curves, and Q-Q calibration plots) as multimodal visual Few-Shot references.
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
