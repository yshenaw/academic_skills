# 机器学习、强化学习、优化与高维统计：硬核 Open Problems 手册（2026.12 核查版）

> **更新时间**：2026 年 12 月  
> **适用对象**：已有代表作、准备冲击领域标杆性理论成果的高年级博士生与主力研究员。

---

## 使用说明（开题前 2 周强制验真 SOP）

本手册刻意剔除了「容易被 AI 暴力扫榜的公开短题」与「模型过于模糊的抽象口号」。每道题均给出**形式化设定（Formal Setup）**、**2026 SOTA 精确上下界**与**精确数学命题（Exact Open Question）**。学生在正式投入前需完成 2 周验真：
1. **实时防撞车**：在 Google Scholar 按时间倒序核查锚定论文的 `Cited by`，确认近 3 个月无新预印本解决同一核心 gap；
2. **极简特例 / 下界探路**：先试最小特例（如 $H=1, S=2, r=2$）或尝试构造下界 hard instance；
3. **一页 Problem Pitch**：写清「Formal Setup + Known Bounds + Target Theorem + **现有 SOTA 证明具体卡在哪一行不等式**」。

---

## 一、12 道硬核大题总览表

| 编号 | 课题名称 | 核心产出形态 | 2026.12 查重状态 |
| :---: | :--- | :--- | :--- |
| **#1** | 光滑凸 GD 步长加速的精确最优指数 $\alpha^*$ | 精确指数上/下界 | ✅ 确认开放 |
| **#2** | 异质 Hessian（Heterogeneous Hessian）下 Muon vs. Adam / GD 的严格复杂度分离 | 精确几何与迭代复杂度分离 | ✅ 已避开齐次隐式偏置 |
| **#3** | 离散/掩码扩散模型（Discrete Diffusion）的精确查询复杂度与结构自适应 | 精确上下界（摆脱序列长度 $L$ 诅咒） | ✅ 避开连续扩散已结题区 |
| **#4** | $s$-Rectangular 及结构化非矩形 RMDP 的紧凑 LP/SDP 表示与二分边界 | 多面体表示 + 二分定理 | ✅ 确认开放 |
| **#5** | Model-Free RL 在 $O(SAH)$ 空间限制下的零 Burn-in / 空间-样本下界 | 零 burn-in 或空间下界 | ✅ 确认开放 |
| **#6** | Robust Constrained MDP (RCMDP) 的精确 Minimax 样本复杂度 | 紧上下界（生成/在线/离线） | ✅ 黄金窗口期 |
| **#7** | 纯在线多项式时间 Linear MDP 的零 Burn-in 样本复杂度 | 消除 $\text{poly}(d,H)$ 门槛 | ✅ 确认开放 |
| **#8** | 弱通信单条轨迹 Online Average-Reward CMDP 的零违反 Span 最优界 | Span 最优 + 严格零违反 | ⚠️ 有同期竞争，需紧盯 |
| **#9** | Online Conformal Prediction 多维精确不可行区域（Anytime / 漂移 / 多子群） | 精确可达速率区域 | ✅ 刚挂网 1 个月 |
| **#10** | Test-Time Search（BoN / Beam / MCTS）含噪 PRM 统一 Minimax 缩放律 | 信息论下界 + 相变图 | ✅ 刚刚起步 |
| **#11** | 常深度 Transformer GD 学 CoT 长度泛化的代数二分定理 | 优化 + 群/半群二分 | ✅ 确认开放 |
| **#12** | 异方差高阶张量 PCA 的条件数计算-统计相变 | Low-Degree/SQ 下界或新算法 | ✅ 确认开放 |

---

## 二、形式化问题定义与 2026 最新进展

### 板块 A：优化与大模型训练理论

#### #1. 光滑凸梯度下降（GD）步长加速的精确最优指数 $\alpha^*$
* **Formal Setup**：
  设 $f: \mathbb{R}^d \to \mathbb{R}$ 为任意 $L$-光滑凸函数，初始点满足 $\|x_0 - x^*\|_2 \le R$。算法仅允许运行无动量纯梯度下降 $x_{t+1} = x_t - \eta_t \nabla f(x_t)$，其中 $\{\eta_t\}_{t=0}^{T-1} \subset \mathbb{R}_{\ge 0}$ 为**预先确定的非负步长序列**（允许依赖 $L, T$；在 anytime 版本中不得依赖 $T$）。定义最坏情况 last-iterate 次优度：
  $$\mathcal{E}(T) := \inf_{\{\eta_t\}_{t=0}^{T-1}} \sup_{f \in \mathcal{F}_L, \|x_0-x^*\| \le R} \big(f(x_T) - f(x^*)\big).$$
* **Known Bounds (2026 SOTA)**：
  * 上界：Silver stepsize schedule 给出 $\mathcal{E}(T) = O\big(L R^2 \cdot T^{-\log_2(1+\sqrt{2})}\big) \approx O(L R^2 T^{-1.2715})$；Anytime 版本由 Zhang–Lee–Du–Chen（COLT 2025, `arXiv:2411.17668`）证明达到 $O(L R^2 T^{-1.03})$。
  * 下界：Ma & Chen（`arXiv:2608.10418`, 2026.08）证明 $\mathcal{E}(T) = \Omega(L R^2 T^{-1.9319})$，严格慢于 Nesterov 动量加速的 $O(T^{-2})$。
* **Exact Open Question**：
  1. 确定精确指数 $\alpha^* := \sup\{\alpha > 0 : \mathcal{E}(T) = O(L R^2 T^{-\alpha})\} \in [1.2715, 1.9319]$：是否存在非递归分形步长序列严格突破 $1.2715$，还是 $\alpha^* = \log_2(1+\sqrt{2})$？
  2. 确定 anytime 约束下的精确最优指数 $\alpha^*_{\text{anytime}} \in [1.03, \alpha^*]$。

---

#### #2. 异质 Hessian（Heterogeneous Hessian）下 Muon vs. Adam 的全局复杂度严格分离定理
* **Formal Setup**：
  考虑矩阵变量优化问题 $\min_{W \in \mathbb{R}^{d_1 \times d_2}} f(W)$，其中目标函数 $f$ 的 Hessian 算子 $\mathcal{H}(W) = \nabla^2 f(W)$ 属于具有**异质谱结构（heterogeneous Hessian）**的函数类 $\mathcal{F}_{\text{het}}$（例如：带 Kronecker / 近似块对角异质曲率 $\mathcal{H} \approx \sum_k A_k \otimes B_k$、强各向异性头部-尾部谱、以及特征基与坐标轴不对齐的旋转/非对角耦合）。对比三种一阶优化器在最优调参下的**全局（trajectory-level）迭代与随机样本复杂度**：
  * **GD**（欧氏 $\ell_2$ 几何）；
  * **SignGD / Adam**（逐坐标 $\ell_\infty$ 对角预条件）；
  * **Muon**（矩阵谱范数 / Schatten-$\infty$ 几何，$W_{t+1} = W_t - \eta \, \mathrm{Polar}(G_t)$）。
* **Known Bounds (2026 SOTA)**：
  * **结构与局部视角**：Shen et al.（`arXiv:2505.23737`）首次分析了 Muon 利用低秩与近似块对角 Hessian 的收敛性；Wang et al.（2026.06, *Why Muon Outperforms Adam: A Curvature Perspective*）与 Wu et al.（2026.08, *Spectral Allocation*）分别从局部二阶方向锐度（NDS）与动量谱分配角度给出了**局部/单步**解释，但缺乏全局轨迹级上下界分离；
  * **特定线性模型与随机收敛**：Ma–Huang–Chi–Chen（`arXiv:2601.13474`）在矩阵分解与线性 Transformer 上证出条件数无关收敛；Chang et al.（`arXiv:2509.15816`）给出方差缩减版 Muon-MVR2 的 $\tilde{O}(T^{-1/3})$ 速率；Sato et al.（`arXiv:2507.01598`）分析了 critical batch size；
  * **已做掉（避坑）**：Gronich & Vardi（ICML 2026, `arXiv:2602.16340`）已证光滑齐次网络上 Muon 渐近收敛至 spectral-norm max-margin KKT 点。
* **Exact Open Question**：
  1. **全局严格分离定理（上界 vs. 下界）**：针对具有异质非对角/块耦合 Hessian 的明确函数类 $\mathcal{F}_{\text{het}}$（如矩阵二次/广义线性或近似块对角非凸类），**证明 Muon 的全局迭代复杂度上界严格小一个关于条件数 $\kappa$ 或维度 $\text{poly}(d_1, d_2)$ 的多项式因子于任意调参的 Adam / SignGD 的严格下界**；同时刻画反面——在什么「轴对齐对角异质」结构下 Adam 严格优于 Muon，给出两者的精确 Hessian 几何分界线；
  2. **异质 Hessian + 异质随机噪声下的信息论下界**：在同时存在块异质曲率与逐神经元异质随机噪声时，严格证明纯 Muon 与纯 Adam 各自存在不可避免的复杂度下界（从理论上刻画 NAMO / AdaMuon 类混合预条件器的最优性边界）。

---

### 板块 B：生成模型与扩散采样理论

#### #3. 离散/掩码扩散模型（Discrete / Masked Diffusion）的精确查询复杂度与结构自适应
> **重要避坑说明**：连续 $\mathbb{R}^d$ 高斯扩散模型在 forward KL 下的标准查询复杂度已于 2026 年 12 月刚被 Wang & Zhang（`arXiv:2612.27482`）与 Xun & Price（NeurIPS 2026, `arXiv:2604.10857`）基本 settle 到 $\tilde{\Theta}(\sqrt{d} + d(E/\delta)^2)$（见第三节避坑表）。**连续扩散标准下界已不建议作为主力选题**，真正的大空缺在**离散/掩码扩散模型**与**非高斯 Flow Matching 下界**。

* **Formal Setup**：
  设目标分布 $p_{\text{data}}$ 定义在离散乘积空间 $\mathcal{V}^L$ 上（词表大小 $|\mathcal{V}|$，序列长度 $L$）。前向过程为连续时间马尔可夫链（CTMC，如均匀转移或 Absorbing/Masked 扩散），算法可访问带 $L^2$ 估计误差 $E$ 的 concrete score（转移率比值）oracle，目标是用最少 oracle 查询次数 $N$ 生成样本 $\hat{X}$，使 $\mathrm{TV}(\mathrm{Law}(\hat{X}), p_{\text{data}}) \le \varepsilon$ 或 $\mathrm{KL}(p_{\text{data}} \| \mathrm{Law}(\hat{X})) \le \delta^2$。
* **Known Bounds (2026 SOTA)**：
  现有离散扩散（$\tau$-leaping、uniformization）及离散 Flow Matching 的上界对序列长度 $L$ 普遍呈线性或近线性依赖 $\tilde{O}(L / \varepsilon)$，缺乏紧信息论查询下界，且尚未建立类似连续扩散 `arXiv:2501.12982` 的**内在结构自适应**理论。
* **Exact Open Question**：
  1. **一般离散分布的精确查询下界**：给定 concrete score oracle 误差 $E$，达到 $\delta^2$-KL 或 $\varepsilon$-TV 误差所需的 minimax 查询次数对 $(L, |\mathcal{V}|, E, \delta)$ 的精确阶数是什么（是否同样呈现 $\tilde{\Theta}(\sqrt{L} + L(E/\delta)^2)$ 相变）？
  2. **内在结构自适应**：当 $p_{\text{data}}$ 具有低树宽（treewidth $k \ll L$）或低内在熵维度时，标准 Masked Diffusion 采样器能否自动摆脱环境序列长度 $L$，达到仅依赖 $k$ 的步数复杂度？

---

### 板块 C：RL 样本复杂度与 RMDP 数学规划结构

#### #4. $s$-Rectangular 及结构化非矩形多面体 RMDP 的紧凑 LP/SDP 表示与二分边界
* **Formal Setup**：
  考虑固定折扣因子 $\gamma \in (0,1)$ 的有限状态-动作 Robust MDP $(\mathcal{S}, \mathcal{A}, \gamma, r, \mathcal{P})$，其中不确定集 $\mathcal{P}$ 由有理线性不等式（多面体）刻画（如 $\ell_1, \ell_\infty$, 区间或 Wasserstein 球）。记最优鲁棒值函数为 $V^*(s) = \sup_{\pi} \inf_{P \in \mathcal{P}} V^{\pi, P}(s)$。
* **Known Bounds (2026 SOTA)**：
  `arXiv:2610.02131`（2026.10）证明：对固定 $\gamma$ 的 **$(s,a)$-rectangular** 有理多面体 RMDP，存在单一多项式规模有理 LP 精确恢复 $V^*$ 与全部最优平稳策略，且 Robust Policy Iteration 强多项式收敛。一般非矩形 RMDP 已知 NP-hard。
* **Exact Open Question**：
  1. **$s$-Rectangular 多面体 RMDP**：当 $\mathcal{P} = \prod_{s \in \mathcal{S}} \mathcal{P}_s$（此时最优策略须随机化）且 $\gamma$ 固定时，**是否存在单一多项式规模的紧凑 LP/凸规划表示**？Robust Policy Iteration 是否仍为强多项式时间？
  2. **非矩形 RMDP / RCMDP 的精确二分定理（Dichotomy）**：对带有结构化跨状态耦合的多面体不确定集（如低秩因子扰动、树宽受限耦合图、或附加安全约束的 RCMDP），刻画 **存在多项式规模紧凑 LP/SDP 表示 vs. 严格 NP-hard** 的精确结构边界。

---

#### #5. Model-Free RL 在 $O(SAH)$ 空间限制下的零 Burn-in 存在性 / 空间-样本下界
* **Formal Setup**：
  考虑 Episodic 非齐次 Tabular MDP（状态数 $S$、动作数 $A$、时域 $H$、总回合数 $K$，每回合奖励和 $\in [0, H]$）。要求在线交互算法的**工作内存严格受限于 $O(SAH)$ 字**（禁止存储 $O(S^2 A H)$ 的经验转移张量）。考察累积 regret $\mathrm{Regret}(K) = \sum_{k=1}^K (V_1^*(s_1) - V_1^{\pi_k}(s_1))$。
* **Known Bounds (2026 SOTA)**：
  * Model-Based（Zhang–Chen–Lee–Du, JACM, `arXiv:2307.13586`）：$O(S^2 A H)$ 空间，已实现**对所有 $K \ge 1$ 零 burn-in** 的 $\tilde{O}(\min\{\sqrt{SAH^3 K}, HK\})$；
  * Model-Free：Li–Shi–Chen–Chi 将 burn-in 压至 $SA\cdot\text{poly}(H)$；Average-Reward 生成模型下 2026 年底新文（Zurek & Chen `arXiv:2612.02786` 等）在 $\tilde{O}(SA)$ 空间做到渐近最优 $\tilde{O}(SAH/\varepsilon^2)$，**但仍带高阶 burn-in 项**（如 $S^{14/3}A^{4/3}H^{4/3}/\varepsilon^{4/3}$）。
* **Exact Open Question**：
  在严格 $O(SAH)$ 内存限制下，**是否存在算法对所有 $K \ge 1$ 达到 $\tilde{O}(\min\{\sqrt{SAH^3 K}, HK\})$（零 burn-in）？或者证明空间-样本权衡下界**：任何工作内存 $o(S^2 A H)$ 的算法在 $K = O(SA \cdot H^c)$ 区间内必然付出严格次优的 regret？

---

#### #6. Robust Constrained MDP (RCMDP) 的精确 Minimax 样本复杂度
* **Formal Setup**：
  考虑有限时域（或无限时域折扣）MDP，转移核位于以名义核 $P_0$ 为中心、半径为 $\rho$ 的 $f$-散度不确定集 $\mathcal{U}_\rho(P_0)$ 中，同时存在 $I$ 个代价函数 $c_i$ 需满足最坏情况安全约束 $\inf_{P \in \mathcal{U}_\rho(P_0)} V_{c_i}^{\pi, P} \ge b_i$（Slater 严格可行松弛量为 $\zeta > 0$）。注意：即使在 $(s,a)$-rectangular 下，最优策略也可能需要历史/剩余预算状态增强。
* **Known Bounds (2026 SOTA)**：
  Ganguly & Ghosh（`arXiv:2511.07486`, 2025.11）给出了**首篇**有限样本界：在生成模型下，允许 $\varepsilon$ 约束违反时达到 $\tilde{O}(SA H^5 / \varepsilon^2)$。无约束的生成模型 $s$-rectangular RMDP 已被 Li–Wang–Si（`arXiv:2505.12202`）压至 $\tilde{O}(SA/((1-\gamma)^4\varepsilon^2))$。
* **Exact Open Question**：
  1. 在生成模型下，确立 RCMDP 在宽松可行（$\varepsilon$ 违反）与**严格零违反**两种设置下，关于 $(S, A, H, \varepsilon, \zeta, \rho)$ 的**匹配 minimax 上下界**（消除 $H^5$ 中的多余因子并刻画精确 $\zeta, \rho$ 依赖）；
  2. 建立 **Online 交互**或 **Offline 单策略覆盖** 下 RCMDP 的首个紧样本复杂度界。

---

#### #7. 纯在线多项式时间 Linear MDP 的零 Burn-in 样本复杂度
* **Formal Setup**：
  考虑特征维度 $d$、时域 $H$ 的标准 Episodic Linear MDP（$\mathbb{P}_h(s'|s,a) = \langle \phi(s,a), \mu_h(s')\rangle$，$\|\phi(s,a)\|_2 \le 1$）。算法仅能进行**纯在线交互**（无离线数据集热启动），且每步计算量必须为 $\text{poly}(d, H, K)$。
* **Known Bounds (2026 SOTA)**：
  方差加权回归（LSVI-UCB++ 及后续变体）渐近逼近 $\tilde{O}(d\sqrt{H^3 K})$，但普遍要求 $K \ge \text{poly}(d, H)$ 的高阶 burn-in 门槛（由协方差矩阵估计与椭圆势能控制导致）；2025–2026 已有工作借助 Hybrid RL（离线热启动）绕开 burn-in，但纯在线情形仍未解决。
* **Exact Open Question**：
  在**纯在线 + 多项式时间**限制下，设计对所有 $K \ge 1$ 零 burn-in（或仅需 $O(dH)$ 门槛）达到 $\tilde{O}(\min\{d\sqrt{H^3 K}, HK\})$ 的算法；或者证明在多项式时间约束下存在不可消除的 $\text{poly}(d, H)$ burn-in 下界。

---

#### #8. 弱通信单条轨迹 Online Average-Reward CMDP 的零违反 Span 最优界
* **Formal Setup**：
  考虑无限时域无折扣 Average-Reward CMDP，仅假设弱通信（weakly communicating），最优偏置函数 span 满足 $sp(h^*) \le H_{\text{span}}$（不假设强遍历性或混合时间上界 $t_{\text{mix}}$），存在满足 Slater 常数 $\zeta > 0$ 的严格可行策略。算法在**单条连续轨迹**上在线交互 $T$ 步（无重置、无生成模型）。
* **Known Bounds (2026 SOTA)**：
  * **Generative Model**：Wei–Li–Yang（ICLR 2026, `arXiv:2509.16586`）已证明严格可行 minimax 样本复杂度为 $\tilde{\Theta}(SA(B+H)/(\varepsilon^2\zeta^2))$；
  * **Online**：`arXiv:2602.08000` 做了 Unichain 设定下的 $\tilde{O}(\sqrt{T})$ regret 与 violation；另有 2026 弱通信 primal-dual 进展。
* **Exact Open Question**：
  在弱通信单条轨迹在线交互下，设计算法同时实现**严格零违反（或无正负抵消的 $O(1)$ 累计正违反）**与**仅依赖 $H_{\text{span}}$（彻底摆脱直径 $D$ 与混合时间 $t_{\text{mix}}$）的 minimax 紧 regret 界**。

---

### 板块 D：在线不确定性量化、LLM 推理与高维统计

#### #9. Online Conformal Prediction 的多维精确不可行区域（Anytime / 漂移 / 多子群）
* **Formal Setup**：
  序贯数据流 $(X_t, Y_t)_{t=1}^T$，在线算法每步输出预测集 $\hat{C}_t(X_t)$，目标是名义覆盖率 $1-\alpha$。记长期时间平均覆盖误差 $\mathrm{Err}_{\text{lt}}(T) = \big|\frac{1}{T}\sum_{t=1}^T (\mathbb{I}\{Y_t \notin \hat{C}_t(X_t)\} - \alpha)\big|$（对任意对抗序列），训练条件覆盖误差 $\mathrm{Err}_{\text{tc}}(T) = \big(\frac{1}{T}\sum_{t=1}^T (\mathbb{P}(Y_t \notin \hat{C}_t(X_t) \mid \mathcal{F}_{t-1}) - \alpha)^2\big)^{1/2}$。
* **Known Bounds (2026 SOTA)**：
  Liang–Ren–Chen（2026.12, *Tradeoff between long-term and training-conditional coverage in online conformal prediction*）证明：当 $\mathrm{Err}_{\text{lt}}(T) = O(T^{-a_{\text{lt}}})$（对抗序列）且 $\mathrm{Err}_{\text{tc}}(T) = O(T^{-a_{\text{tc}}})$（i.i.d. 序列）时，精确可达区域为 $a_{\text{tc}} \le 1/2$ 且 $a_{\text{lt}} + a_{\text{tc}} \le 1$，并提出达到该边界的 BarrierCP 算法。
* **Exact Open Question**：
  1. **Anytime 边界**：当算法不知道总时域 $T$ 时，是否仍存在算法同时触及 $a_{\text{lt}} + a_{\text{tc}} = 1$ 的任意点，还是存在严格的 anytime 速率损失？
  2. **三维不可行区域**：将 i.i.d. 替换为**有限总变差分布漂移 $V_T$**，或要求对 $G$ 个**重叠子群体同时满足组条件覆盖（Multicalibration）**，刻画 $(a_{\text{lt}}, a_{\text{tc}}, V_T, G)$ 的精确 minimax 可达速率区域与不可行边界。

---

#### #10. Test-Time Search（BoN / Beam / MCTS）在含噪 PRM 下的统一 Minimax 缩放律
* **Formal Setup**：
  给定问题 $x$、基础自回归策略 $\pi_0(\cdot \mid x)$、推理步数 $H$、终态验证器 $r^*(x, y_{1:H}) \in \{0,1\}$，以及带估计/校准误差 $\sup_{h} |\hat{r}_h(x, y_{1:h}) - V_h^{\pi_0}(x, y_{1:h})| \le \delta_{\text{PRM}}$ 的过程奖励模型（PRM）。记前缀级覆盖系数为 $C^\star(x)$。在固定总生成 token / 节点扩展预算 $B$ 下，比较所有测试时搜索算法（Best-of-$N$、Beam Search、MCTS、回溯搜索）输出的解的次优度。
* **Known Bounds (2026 SOTA)**：
  He–Huang–Cheng–Chen–Liang（NeurIPS 2026, `arXiv:2609.38672`）证明普通 Beam Search 每个前缀需要 $\Omega(C^\star(x)^2)$ 样本，而置信度过滤的 CF-Beam 降为近线性 $\tilde{O}(C^\star(x))$。
* **Exact Open Question**：
  在固定计算预算 $B$ 与 PRM 误差 $\delta_{\text{PRM}}$ 下，建立**所有测试时搜索策略的统一信息论 minimax 下界**，并给出精确相变边界：**在什么 $(C^\star, H, \delta_{\text{PRM}})$ 区域内，带 PRM 的树搜索（Beam / MCTS）严格指数级优于 Best-of-$N$；而在什么 $\delta_{\text{PRM}}$ 阈值以上，PRM 误差累积会反噬导致任何树搜索都不如 Best-of-$N$？**

---

#### #11. 常深度 Transformer 通过梯度下降学习 CoT 长度泛化的代数二分定理
* **Formal Setup**：
  给定有限群或有限半群 $(G, \circ)$，状态追踪任务定义为输入序列 $(g_1, \dots, g_L) \in G^L$，要求以 Chain-of-Thought 形式逐步输出前缀乘积 $s_t = g_1 \circ \dots \circ g_t$（$t = 1, \dots, L$）。使用常数层数（$O(1)$-depth）因果 Transformer，仅在长度 $\le L_0$ 的数据上通过标准梯度下降（或带递归自训练）训练，测试其在 $L \gg L_0$ 上的精确准确率。
* **Known Bounds (2026 SOTA)**：
  Huang–Wen–Singh–Chi–Chen（NeurIPS 2025, `arXiv:2511.07378`）首次给出优化保证，证明常深度 Transformer 靠 GD + 递归自训练可学习 $\mathsf{NC}^1$-complete 状态追踪问题并实现长度泛化。
* **Exact Open Question**：
  **建立有限群/半群上的精确代数二分定理（Algebraic Dichotomy）**：对一般有限半群 $G$（区分交换群、可解群、非可解群如 $S_5$、非群半群），给出标准 GD 训练下「自发涌现 Attention Concentration 并外推至任意长度 $L \gg L_0$」的**充要代数条件**，以及对反面类别的严格优化/外推下界。

---

#### #12. 异方差高阶张量 PCA 的条件数无关计算-统计相变
* **Formal Setup**：
  观测三阶对称低秩张量 $T = \sum_{i=1}^r \sigma_i u_i^{\otimes 3} + E \in \mathbb{R}^{d\times d\times d}$，其中 $\{u_i\}_{i=1}^r$ 正交，信号奇异值满足病态条件数 $\kappa := \sigma_1 / \sigma_r \gg 1$，噪声 $E$ 具有未知的**条目级异方差（heteroskedastic）**方差结构 $\mathrm{Var}(E_{ijk}) = \tau_{ijk}^2$。
* **Known Bounds (2026 SOTA)**：
  * 矩阵情况（二阶）：Zhou & Chen（*Annals of Statistics*, 2025, 53(1): 91–116）通过 Deflated-HeteroPCA 彻底消除了条件数诅咒 $\kappa$，达到条件数无关的 $\ell_2$ 与 $\ell_{2,\infty}$ minimax 最优率；
  * 张量情况：已有异方差张量聚类（HHC）与异方差 CP 分解（Ritscher & Llosa-Vite, `arXiv:2610.00498`），但高阶张量本身存在 $d^{3/2}$ 统计-计算 gap，病态条件数 $\kappa$ 在多项式时间下的精确代价未知。
* **Exact Open Question**：
  在三阶及以上异方差低秩张量 PCA 中，**多项式时间算法能否在 $\sigma_r \gtrsim d^{3/4}$ 附近实现与条件数 $\kappa$ 无关的最优子空间估计**？还是在高阶张量中，条件数 $\kappa$ 会触发本质的统计-计算相变——即用 Low-Degree Polynomial / SQ 框架证明任何多项式时间算法都不可避免地付出 $\text{poly}(\kappa)$ 的信噪比门槛？

---

## 三、2024–2026 已被解决 / 已被抢发的避坑清单

以下问题在近两年已被解决或刚出现决定性突破，**请勿再按旧命题开题**：

1. **连续 $\mathbb{R}^d$ Diffusion 采样的标准 Score-Oracle 查询复杂度（Forward KL）** → Xun & Price（NeurIPS 2026, `arXiv:2604.10857`）给出 $\tilde{\Omega}(\sqrt{d})$ 下界，**Wang & Zhang（2026.12, `arXiv:2612.27482`）刚刚将其彻底 settle 到 $\tilde{\Theta}(\sqrt{d} + d(E/\delta)^2)$**。
2. **Muon 在光滑齐次神经网络上的渐近隐式偏置** → 已由 Gronich & Vardi（ICML 2026, `arXiv:2602.16340`）证明收敛至 spectral-norm max-margin KKT 点。
3. **Anytime Acceleration of Gradient Descent 存在性**（Kornowski & Shamir, COLT 2024）→ 已由 Zhang–Lee–Du–Chen（COLT 2025, `arXiv:2411.17668`）肯定解决（$O(T^{-1.03})$）。
4. **Is Interaction Necessary for Order-Optimal 1-bit Mean Estimation?**（Lau & Scarlett, COLT 2026）→ 已被后续工作否定解决（非自适应随机量化器即可达阶最优）。
5. **Generative Model 下的 $s$-Rectangular 散度 RMDP 样本复杂度** → 已由 Li–Wang–Si（`arXiv:2505.12202`）压至近最优 $\tilde{O}(SA/((1-\gamma)^4\varepsilon^2))$。
6. **Generative Model 下的 Average-Reward CMDP 样本复杂度** → 已由 Wei–Li–Yang（ICLR 2026, `arXiv:2509.16586`）settle 至 $\tilde{\Theta}(SA(B+H)/(\varepsilon^2\zeta^2))$。
7. **固定折扣因子 $(s,a)$-Rectangular 多面体 RMDP 的单 LP 表示与强多项式算法** → 已由 `arXiv:2610.02131`（2026.10）解决。

---

## 四、推荐长期追踪的高信噪比信息源

* **OR / 数学规划 / MDP 开放问题库**：
  * [Open Problems in Operations Research (Pranav Nuti et al., MOR 132 题库)](https://pranav-nuti.github.io/open-problems-in-or/)
  * [ORAH: Open Problems in Operations Research](https://orah-or.github.io/open-problems/)
  * [Richard Weber's Unsolved Problems in OR (Cambridge)](https://www.statslab.cam.ac.uk/~rrw1/opn/index.html)
* **高维统计 / 概率 / 逆问题开放问题合集**：
  * [Randomstrasse101 (ETH Zürich, Afonso S. Bandeira 等)](https://randomstrasse101.math.ethz.ch/)
  * *High-Dimensional Statistics: Reflections on Progress and Open Problems*（[arXiv:2605.05076](https://arxiv.org/abs/2605.05076), 2026）
  * *Phasebook: A Survey of Selected Open Problems in Phase Retrieval*（[arXiv:2505.15351](https://arxiv.org/abs/2505.15351), 2025）
* **顶刊 Discussion / Review 频道**：*JRSS-B* Read Papers、*The Annals of Statistics* Discussion Papers、*Statistical Science*、*Mathematics of Operations Research*、*Foundations and Trends in Machine Learning / Optimization*。
