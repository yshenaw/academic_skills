# Yifei Academic Style v2 — 课题组学术写作 Skill & Gem/GPT 通用包

这套写作包融合了 **50% Yifei 巅峰期**（`Sparse MoE`、`Powerful`、`Diffusion Guidance`、`Graph Planning`）+ **35% Keyulu Xu**（`Algorithmic Alignment`、`Extrapolation`）+ **15% Kaiming He**（`ResNet v2`、`MAE` Intro/Ablations），支持：
- **Academic Mode**（正经顶会论文：结论式 H2 小标题 + Theory Feel + Ablation Feel）
- **Essay / 乐子文 Mode**（随笔/反直觉技术报告：冷面克制大白话 + FAQ/Limitations）
- **Logic Card → 段落直出**（先由人写 3 行粗糙逻辑链，再让 AI 一次性编译成自然英文）
- **Paper Audit 审稿体检**（按 Yifei + Keyulu Xu + Kaiming He 四维视角，精准诊断还缺哪 3 个一剑封喉的消融/外推实验，以及章间 Flow 卡顿点）

---

## 目录结构
```text
yifei-academic-style/
├── SKILL.md                              # Agent Skill 主入口（Antigravity / Claude Code / Codex / Cursor）
├── resources/
│   └── yifei_xu_he_15k_corpus.txt        # 17.4k 词三合一纯净参考语料
├── scripts/
│   ├── style_lint.py                     # 跨平台本地体检脚本 (macOS/Linux/Windows)
│   └── style_lint.ps1                    # Windows PowerShell 本地体检脚本
└── gem_gpt/
    └── system_instructions.md            # Gemini Gem / ChatGPT Custom GPT 专用指令 (<5.4k 字符)
```

---

## 三种使用方法（任选其一，30 秒配好）

### 方式 1：作为 Agent Skill 使用（Antigravity / Claude Code / Codex / Cursor）
把整个 `yifei-academic-style/` 文件夹复制到你的 Skills 目录即可：
- **Antigravity**：`~/.gemini/config/skills/yifei-academic-style/`（或项目内 `.agent/skills/yifei-academic-style/`）
- **Claude Code**：`~/.claude/skills/yifei-academic-style/`
- **Codex / Cursor**：放到对应全局或项目 skills 目录

### 方式 2：配置成 Gemini Gem（网页版推荐）
1. 打开 Gemini → **Gem 管理器** → **新建 Gem**（名称如 `Yifei Academic Compiler`）。
2. 复制 `gem_gpt/system_instructions.md` 全部内容贴到 **指令（Instructions）**。
3. 上传 `resources/yifei_xu_he_15k_corpus.txt` 到 **知识（Knowledge）**，保存即可。

### 方式 3：配置成 ChatGPT Custom GPT
1. 打开 ChatGPT → **Explore GPTs** → **+ Create** → **Configure**。
2. 复制 `gem_gpt/system_instructions.md` 贴到 **Instructions**。
3. 上传 `resources/yifei_xu_he_15k_corpus.txt` 到 **Knowledge**；关闭 Web Search / Image Generation，保存（Only me）即可。

---

## 推荐写法（最快、最像真学者）
不要只丢给 AI 一个标题让它瞎写！每写 1 个小节（2–4 段），花 1 分钟写粗糙的中英混杂 **Logic Card**：

```yaml
用 yifei-academic-style 写这个 subsection：
[Mode: Academic] [Section: Ablation]
H2: Transformers outperform U-Nets for long-horizon planning
P1:
  point: 现有 diffusion planner 默认沿用图像里的 1D U-Net，但在长程规划任务上 Transformer 明显更好
  chain: 1. 我们在相同参数与训练设定下对比 1D U-Net 和 Transformer -> 2. Transformer 在长程任务上全面胜出 -> 3. 原因是全局注意力更适合长程 credit assignment，而 U-Net 局部感受野受限
  facts: Maze2D +8.2%, AntMaze +5.4%, horizon H=32, Figure \ref{fig:backbone_ablation}
```

写完后顺手跑一下本地体检（全绿即过，只修标出来的红线句）：
```bash
python3 yifei-academic-style/scripts/style_lint.py draft.tex
```

---

## 论文审稿体检（Paper Audit：缺什么实验 + 轻量理论构思 + Flow 诊断）
初稿完成后，直接把 `.tex` 丢给 Skill / Gem / GPT，发一句：
> **“按 Yifei + Keyulu Xu + Kaiming He 的 Paper Audit 标准帮我审一下这篇论文：还缺哪 3–4 个最关键的消融/诊断实验、适合配什么轻量理论，以及 section 递进哪里卡顿？”**

它会自动按 7 个维度输出一剑封喉的建议：
1. **减法消融**（Kaiming He）— 能不能砍一半或只放入口？
2. **严格公平预算**（Yifei）— 训练/推理/KV/参数有没有藏着不对称开销？
3. **机理自证闭环**（Yifei + Keyulu Xu）— Method 里讲的机制有没有直接测出来（probe/可视化/玩具实验）？
4. **外推饱和与失败解剖**（Keyulu Xu）— 往外推何时饱和/崩溃？输掉的 task 是什么？
5. **尺度趋势与真实硬件账**（Kaiming He + 现代系统）— 变大还灵吗？FLOPs 真变成 wall-clock 加速了吗？
6. **章间递进体检** — Related Work 是否打断悬念、章尾是否用瓶颈接棒、实验小标题是否全用结论句。
7. **轻量理论构思**（Yifei + Keyulu Xu）— 借用经典轻数学透镜，设计 **1 个负面反例命题（基线为何失败）+ 1 个正面充分性定理（我们为何有效）**，3–5 行极简玩具设定，落脚到工程设计指南。
