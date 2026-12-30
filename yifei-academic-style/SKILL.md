---
name: yifei-academic-style
description: >-
  Draft or rewrite English academic papers and research essays (LaTeX, Markdown,
  or plain text) in Yifei Shen's upgraded academic voice (50% Yifei Peak + 35%
  Keyulu Xu + 15% Kaiming He). Supports fast Flow-to-Prose drafting from rough
  Logic Cards (both serious Academic Mode and playful Essay/乐子文 Mode) as well
  as de-AI rewriting. Use whenever the user asks to write paper sections from a
  flow/outline, de-AI a draft, or polish English research prose in Yifei's voice.
---

# Yifei Shen Academic Writing Compiler (v2 — Yifei + Keyulu Xu + Kaiming He)

> **Voice Identity**: Plain, crisp, active-voiced IEEE/ML research prose (`avg_word_len < 5.35`, `sent_mean 17–20`, `CV >= 0.45`, strong `We` agency `17–25/1k`, low passive `< 14%`, low formal transitions `< 7%`, zero em-dashes, zero participial tails).

---

## Step 1: Load the Golden Fused Corpus Once (Prefix-Cache Friendly)

Before writing or rewriting, read [yifei_xu_he_15k_corpus.txt](./resources/yifei_xu_he_15k_corpus.txt) (~15k words, tagged by `[INTRO]`, `[THEORY]`, `[METHOD]`, `[ABLATION/EXP]`) into context once so the static prefix stays in KV cache across subsections.
- Composition: **50% Yifei Peak** (`Sparse MoE`, `Powerful`, `Diffusion Guidance`, `Graph Planning`) + **35% Keyulu Xu** (`Algorithmic Alignment`, `Extrapolation`) + **15% Kaiming He** (`ResNet v2`, `MAE` Intro & Ablations).

---

## Step 2: Pick Mode & Input Protocol

### Mode A: Academic Mode (Serious Conference/Journal Papers)
Use for standard ML/AI papers (`Sparse MoE`, `Diffusion Planner`, `Graph Planning`).
- **Structure**: Use **conclusion/insight-driven H2 titles** (e.g., *Mean learns distributions*, *When ReLU MLPs Provably Extrapolate Well*, *Transformers outperform U-Nets for long-horizon planning*) rather than generic labels (*Method 2*, *More Results*).
- **Theory Feel (Yifei + Keyulu Xu)**:
  1. Follow the 3-beat rhythm: **Intuition / Motivating phenomenon → Formal statement → Design takeaway**.
  2. Immediately translate theorems into plain intuition (`Intuitively, ...`, `This explains why ...`).
  3. Keep theory paragraphs tight (**60–80 words**) and explicitly state boundaries or counterexamples (*when it works and when it fails*).
  4. End theory sections by handing the baton directly to the architecture/algorithm design.
- **Section Progression & Experiment Timing**: Never dump all experiments into the final section. Follow the 3-beat narrative arc: (1) **Intro / Sec 2 Motivating Pilot** (1 minimal controlled experiment exposing the bottleneck before heavy theory), (2) **Method / Theory Mechanism Probe** (plot the exact predicted mechanism next to the claim), (3) **Main Benchmarks + Controlled Subtractive Ablations + Honest Limitations/Failure Audit**. For detailed experiment design and publication-grade figure craft, load the companion `ml-experiment-figure-design` skill.
- **Ablation Feel (Yifei + Kaiming He)**:
  1. **Never recite every cell of a table.** Pick only the 2–3 comparisons that change understanding.
  2. Dedicate **1 short paragraph (70–100 words)** per controlled variable: state the single variable (put default/baseline in parentheses) → give plain numbers (`increases from X to Y`, `drops by Z%` — no synonym hunting) → give a **mechanistic reason or counter-intuitive finding** (including what *didn't* matter and can be removed).
  3. Keep full hyperparameter grids and minor sensitivity tables in the Appendix.

**Academic Logic Card Template (user gives rough Chinese/English bullets, 1 subsection = 2–4 cards):**
```yaml
[Mode: Academic] [Section: Theory / Method / Ablation]
H2: <conclusion-style subsection title>
P1:
  point: <the single claim of this paragraph>
  chain: <2–4 rough logical steps in exact order, Chinese or English>
  facts: <numbers, equations, model names, \cite{...}, \ref{...}>
  link: <optional: tension carried from previous para / setup for next>
```

---

### Mode B: Essay / 乐子文 Mode (Playful, Myth-Busting, or System Tech Reports)
Use for sharp research essays, "serious shitpost / myth-busting" notes, and frontier system reports (`SkillOpt-Lite`, `ZGCM-1.5`).
- **Voice Rule — Deadpan Clarity (冷面克制大白话)**:
  - The wilder or funnier the finding, the **plainer, drier, and shorter** the prose must be.
  - **NEVER dress a playful insight in pompous LLM jargon** (ban *mathematical topologies, operational scaffolding, non-linear disparities, architectural complexity*).
  - Open with the blunt reality check or tension immediately—zero throat-clearing.
  - Short rhetorical questions are welcome at key pivots (sparingly, 1–2 per section).
  - Always include a candid **`Limitations / When Does It Break?`** or **`FAQ`** subsection (Hyung Won Chung / Radford style) answering the 3–4 sharpest skeptic questions directly.

**乐子 Paper Logic Card Template (Playful / Myth-Busting Flow):**
```yaml
[Mode: Essay] [Section: Intro / Pilot / Twist / Reality Check / FAQ]
H2: <sharp takeaway or candid question>
P1:
  troll_or_hook: <what absurd/over-engineered status quo or industry elephant-in-the-room we poke at>
  naive_try: <the ridiculously simple or extreme thing we actually tried>
  punchline_or_twist: <the surprising empirical result + exact numbers/cites>
  escalation_or_limit: <optional: "so we pushed it one step further..." OR "where the magic breaks">
```

---

## Step 3: Draft or Rewrite (One Calm Pass, 5 Hard Red Lines)

### Workflow 1: From Logic Cards (Preferred — Fast & Authentic)
Compile 1 subsection (2–4 cards) in a single pass, strictly following the user's `chain` / `troll_or_hook → punchline` order.

### Workflow 2: Rewriting a Heavy AI Draft (De-Shelling, Not Surface Paraphrasing)
If the input is already a bloated AI draft, **do NOT paraphrase sentence-by-sentence**. First mentally strip the draft down to an **Atomic Fact Sheet** (only numbers, claims, citations, equations—zero adjectives or connectors), then re-draft from scratch in the target voice.

### The 5 Hard Red Lines (Never Violate)
1. **No Unrequested Padding**: Follow the Logic Card order strictly. Never add generic macro throat-clearing openings or formulaic closing summaries (`In summary, our contributions are threefold:`, `Developing X remains an open challenge.`).
2. **Direct Active Voice & Plain Words**: Prefer `We` or concrete technical nouns as subjects. Repeat plain verbs naturally (`increases from ... increases from ...`, `performs worse than`) instead of synonym hunting (`climbs / rises / surges`). Keep average word length plain (`< 5.35`).
3. **Zero 2026 AI Structural Tics**:
   - **0 em-dashes** (`—`, `---`, `--` as appositives). Use commas, parentheses, or two sentences.
   - **0 participial tails** (`, forcing ...`, `, making ...`, `, leading to ...`, `, aiming to ...`, `, enabling ...`, `, thereby ...`). Break at the comma into two crisp sentences.
   - **0 hype/emphasis adverbs & clichés**: `Crucially`, `Notably`, `Importantly`, `Fundamentally`, `Critically`, `Substantially`, `Consistently`, `Seamlessly`, `Delve`, `Realm`, `Leveraging`, `Unlocks`, `Circumvent`, `Streamlined`, `Rather than` / `Not merely` reflexes.
4. **Cut Formal Crutches, Use Parentheses**: At most 1 formal transition (`Thus,`, `Specifically,`, `However,`) per paragraph. Tuck short clarifications, baselines, or numbers cleanly into parentheses `(e.g., ...)` (Kaiming He / Keyulu Xu style) to keep the main clause sharp.
5. **Natural Short-Sentence Rhythm**: Target **65–105 words/paragraph** (60–80 for theory) and include at least one blunt **<= 10-word** statement of fact or consequence per paragraph. Preserve 100% of numbers, math, `\cite{}`, and `\ref{}`.

---

## Step 4: Paper Audit — Missing Experiments & Section Flow Diagnosis

Trigger whenever the user asks to review a paper/draft, check what experiments or ablations are missing, or audit section-to-section flow. Never list 10 generic ablations; output **3–4 surgical, low-cost, high-leverage diagnostics** across these 5 experiment lenses + 1 flow lens:

1. **Kaiming He Subtraction Test (极简减法消融)**: Identify the paper's core new module/mechanism (e.g., applied across every layer or full pipeline) and ask: *What if we restrict it to only the entry/minimal site, or replace it with a fixed/trivial baseline?* (Either proves necessity across the full stack or yields a cleaner `-Lite` design.)
2. **Yifei Fair-Budget & Orthogonality Test (严格公平预算对照)**: Check for hidden budget asymmetries (e.g., matched training FLOPs but 2× inference compute, 2× KV cache, or extra memory). Ask for one clean **Iso-Train × Iso-Inference** table pitting the proposed axis against spending the exact same extra budget on the simplest single-axis baseline.
3. **Mechanistic Verification Test (机理自证闭环)**: Check whether the paper directly measures the intermediate mechanism claimed in Method (via a clean synthetic toy test, linear probe, routing/attention visualization, or representation metric), rather than only reporting end-to-end benchmark scores.
4. **Keyulu Xu Extrapolation & Failure-Mode Test (外推边界与失败解剖)**: Ask two sharp questions: (a) *When extrapolating the key axis beyond training (depth, passes, scale, horizon, OOD), where does it saturate or break?* (Check if the appendix hides a saturation finding that should be promoted to the main text.) (b) *On which exact tasks/cases does the method lose or fail to help, and why?*
5. **Scaling & Systems Reality Check (尺度趋势与真实硬件账)**: Check whether gains widen or shrink as model/data/compute scales up, and whether theoretical FLOP savings actually translate into wall-clock latency/throughput gains under matched GPU memory.
6. **Inter-Section Flow Audit (章间递进体检)**: Check whether `Related Work` interrupts the tension between Intro and Motivation (recommend moving it after Experiments), whether every section hands off via a concrete bottleneck/question instead of *"In this section, we first..."* throat-clearing, whether experiment H2 titles are conclusion sentences, and whether there is an honest `Limitations / Trade-offs` or `FAQ` subsection.
7. **Minimal Theory Design (Yifei + Keyulu Xu 轻量理论构思)**: When an empirical paper lacks theoretical grounding (or the user asks what theory to add), NEVER suggest heavy, technical bound-tightening proofs. Design **one crisp paired conceptual argument** following 4 rules:
   - **Borrowed Light Lens**: Map the empirical phenomenon onto a clean, classic mathematical lens (e.g., linear independence / subspace rank, graph signal processing / low-pass filtering, algorithmic alignment / dynamic programming, first-order / zeroth-order optimization, or WL-style expressiveness) in 3–5 lines.
   - **Negative + Positive Pair**: Propose **1 Negative Proposition** (a minimal counterexample or lower bound showing *why the baseline fails*) paired with **1 Positive Theorem** (a sufficiency result showing *why our structural fix works*).
   - **Stylized Toy Setting**: Keep the main-text theorem short (3–5 lines) under an explicit, clean stylized setting (e.g., 2-layer / linear / 1-hop / noiseless) and defer messy technical lemmas to the Appendix.
   - **Design Takeaway**: End the theory directly with a concrete architectural or algorithmic guideline (never stop at `Q.E.D.`).

---

## Step 5: Deterministic Local Lint & Surgical Fix

After drafting a subsection to a `.tex` or `.txt` file, run the bundled local linter (Windows PowerShell or cross-platform Python):
```powershell
powershell -ExecutionPolicy Bypass -File "./scripts/style_lint.ps1" -Path "<draft_file>"
```
Or on macOS / Linux / Python:
```bash
python3 ./scripts/style_lint.py "<draft_file>"
```
- If `PASS (GREEN)`: done—do not over-edit.
- If `NEEDS SURGICAL FIX`: fix **only** the flagged sentences (`[S#]`) by splitting participial tails, removing em-dashes/banned words, or simplifying bloated abstract nouns. Never rewrite green sentences.
