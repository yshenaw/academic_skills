# Yuxin Chen Few-Shot Exemplars Handbook (12 Concrete Templates)

Use these concrete exemplars alongside `yuxin_chen_15k_corpus.txt` to lock in Yuxin Chen's exact voice, active `We/our` agency, Literature Summary Tables, self-contained figure captions, and conceptual/proof diagrams.

---

## Part 1: Paired `Logic Card → Compiled Yuxin Chen Prose` (3 Exemplars)

### Exemplar 1: Intro Hook + Numerical Surprise (Active `We/our`, High Parentheticals)
**Input Logic Card:**
```yaml
[Section: Intro/Surprise]
H2: Random initialization? A numerical surprise
P1:
  hook_or_question: 非凸相恢复大家觉得必须先做谱初始化才能保证全局收敛，随机初始化会卡在鞍点
  chain: 我们直接在高斯设计下跑无正则梯度下降 + 纯随机初始化 → 画出相对 l2 误差随迭代的半对数曲线 → 发现经历短暂初始阶段后直接线性收敛到全局最优，而且维度 n 越大只是多花 O(log n) 步
  facts: n = 100, 200, 500, 800, 1000; m = 10n; step size \eta_t = 0.1; Fig. 1
```
**Compiled Yuxin Chen Prose:**
> \subsection{Random initialization? A numerical surprise}
> Conventional wisdom in nonconvex statistical estimation holds that vanilla gradient descent requires careful spectral initialization to avoid spurious saddle points (see, e.g.,~\cite{chen2015solving}). To test whether this precaution is truly necessary, we run unregularized gradient descent from a purely random Gaussian initial point under i.i.d.\ Gaussian measurements ($m = 10n$ and constant step size $\eta_t \equiv 0.1$).
>
> Figure~\ref{fig:intro-surprise} displays the resulting relative $\ell_2$ estimation error vs.\ iteration count on a semilogarithmic scale for problem dimensions ranging from $n = 100$ to $n = 1000$. The empirical behavior is striking. After a brief initial warm-up phase (whose duration grows only logarithmically with $n$), vanilla gradient descent enters a rapid linear convergence regime and reaches machine precision—without any spectral initialization or explicit regularization. This numerical surprise immediately raises a fundamental question: why does random initialization escape the saddle region so quickly, and what governs the exact duration of this initial stage?

*(Notice: `We/our` active agency, crisp parentheticals, zero AI hype adverbs, zero participial tails, ends with the exact question that launches the next section.)*

---

### Exemplar 2: Main Theorem Unpacking + Table 1 Anchoring
**Input Logic Card:**
```yaml
[Section: MainResults]
H2: Bridging convex and nonconvex guarantees
P1:
  hook_or_question: 前人对带噪鲁棒 PCA 的凸优化分析给出的误差界比实际差了 sqrt(n) 倍
  chain: 定理 1 给出我们的新凸优化误差界 → 证明了 L_cvx 的误差匹配 minimax 下界，把前人多余的维度因子全部去掉 → 如 Table 1 所示，我们在噪声、缺失和离群点同时存在下达到最优阶
  facts: Theorem 1, Table 1, \|\bm{L}_{\mathsf{cvx}} - \bm{L}^\star\|_{\mathrm{F}}, \sigma\sqrt{nr/p}
```
**Compiled Yuxin Chen Prose:**
> Theorem~\ref{thm:main-rpca} establishes that convex programming achieves an estimation error of order $\|\bm{L}_{\mathsf{cvx}} - \bm{L}^\star\|_{\mathrm{F}} \lesssim \sigma \sqrt{nr / p}$ (up to a logarithmic factor), provided that the noise level $\sigma$ is not excessively large. In words, we completely eliminate the extraneous $\sqrt{n}$ dimensionality factor that plagued prior convex analyses (see Table~\ref{tab:lit-comparison} for a detailed comparison). Moreover, we show that this upper bound matches the minimax lower bound up to constant factors, confirming that convex relaxation is statistically optimal even when dense noise, missing entries, and gross outliers coexist.

---

### Exemplar 3: Architecture of the Proof (`Step 1 / Step 2 / Step 3` + Why Naive Fails)
**Input Logic Card:**
```yaml
[Section: ProofArch]
H2: Architecture of the proof
P1:
  hook_or_question: 直接分析凸优化解 L_cvx 很难，因为没有显式闭式解且 KKT 条件难以直接构造精准对偶证书
  chain: 我们换一条路：先构造一个虚拟的非凸梯度下降序列 L_ncvx → Step 1 用 leave-one-out 证明非凸序列达到最优 l_inf 界 → Step 2 证明非凸不动点几乎满足凸问题的 KKT 条件 → Step 3 推出 L_cvx 和 L_ncvx 距离远小于估计误差
  facts: Fig. 3 (convex-nonconvex proximity), Leave-one-out sequence
```
**Compiled Yuxin Chen Prose:**
> \section{Architecture of the proof}
> Directly analyzing the convex estimator $\bm{L}_{\mathsf{cvx}}$ is notoriously difficult, because it lacks a closed-form expression and standard dual-certificate constructions yield loose bounds under random noise. Instead, we bridge convex and nonconvex optimization through a three-step program:
> \begin{itemize}
>   \item \textbf{Step 1: Fine-grained analysis of a fictitious nonconvex estimator.} We introduce an auxiliary nonconvex gradient descent sequence (never actually run in practice) and use a leave-one-out argument to establish tight $\ell_\infty$ and $\ell_{2,\infty}$ error bounds for its limit $\bm{L}_{\mathsf{ncvx}}$.
>   \item \textbf{Step 2: Approximate KKT optimality.} Leveraging the sharp entrywise control from Step~1, we prove that $\bm{L}_{\mathsf{ncvx}}$ satisfies the optimality (KKT) conditions of the convex program up to a vanishing residual.
>   \item \textbf{Step 3: Proximity between convex and nonconvex solutions.} We conclude that $\|\bm{L}_{\mathsf{cvx}} - \bm{L}_{\mathsf{ncvx}}\|_{\mathrm{F}}$ is orders of magnitude smaller than the statistical error itself (as illustrated empirically in Figure~\ref{fig:cvx-ncvx}), so all statistical guarantees of $\bm{L}_{\mathsf{ncvx}}$ transfer directly to $\bm{L}_{\mathsf{cvx}}$.
> \end{itemize}

---

## Part 2: Authentic Yuxin Chen Literature Comparison Tables (2 LaTeX Exemplars)

### Exemplar 4: Side-by-Side `Prior theory | Our theory` Table (from `1711.10467` Table 2)
```latex
\begin{table}[t]
\centering
\caption{Prior theory vs.\ our theory for vanilla gradient descent (with spectral initialization).}
\label{tab:prior-vs-ours}
\small
\begin{tabular}{l|ccc|ccc}
\toprule
& \multicolumn{3}{c|}{\textbf{Prior theory}} & \multicolumn{3}{c}{\textbf{Our theory}} \\
\textbf{Problem} & Sample comp. & Iter.\ comp. & Step size & Sample comp. & Iter.\ comp. & Step size \\
\midrule
Phase retrieval & $O(n\log n)$ & $O(n\log\frac{1}{\varepsilon})$ & $O(1/n)$ & $O(n\log n)$ & $O(\log\frac{1}{\varepsilon})$ & $O(1)$ \\
Matrix completion & $O(nr^2\log n)$ & $O(nr\log\frac{1}{\varepsilon})$ & $O(1/n)$ & $O(nr^3\log^3 n)$ & $O(\log\frac{1}{\varepsilon})$ & $O(1)$ \\
\bottomrule
\end{tabular}
\end{table}
```

### Exemplar 5: Multi-Axis Literature Summary Table (Game Theory / Online Learning / Theory ML)
```latex
\begin{table}[t]
\centering
\caption{Comparison of prior literature and our results on repeated competitive two-action games.}
\label{tab:lit-comparison}
\small
\begin{tabular}{lccccc}
\toprule
\textbf{Work / Algorithm} & \textbf{Feedback} & \textbf{Adversarial Regret} & \textbf{Last-Iterate} & \textbf{Rate / Lower Bound} & \textbf{Robustness} \\
\midrule
MWU / Hedge~\cite{freund1999} & Full payoff & $O(\sqrt{T})$ & Cycles (\texttimes) & N/A & N/A \\
Optimistic MWU~\cite{daskalakis2018} & Past actions & $O(\sqrt{T})$ & Converges (\checkmark) & $O(1/t)$ & Exact feedback \\
Muthukumar et al.~\cite{mps} & Counts + $t$ & $O(\sqrt{T})$ & Conjectured \texttimes & Open & N/A \\
\midrule
\textbf{This paper (Upper)} & \textbf{Counts + $t$} & $\bm{O(\sqrt{T})}$ & \textbf{a.s.\ (\checkmark)} & $\bm{O(t^{-1/8}\log\log t)}$ & \textbf{Bounded errors} \\
\textbf{This paper (Lower)} & \textbf{Exact counts + $t$} & $\bm{O(\sqrt{T})}$ & — & $\bm{\Omega(t^{-1/8}\log\log t)}$ \textbf{i.o.} & \textbf{Exact counts} \\
\bottomrule
\end{tabular}
\end{table}
```

---

## Part 3: Verbatim Yuxin Chen Figure Captions & Plot Recipes (4 Exemplars)

### Exemplar 6: Intro Semilog Numerical Surprise (`1803.07726` Fig 1–2)
- **What to plot**: `(a)` Relative error vs. iteration $t$ across $n \in \{100, 200, 500, 800, 1000\}$ on semilog-Y; `(b)` Signal-to-noise ratio $|\langle \bm{x}^t, \bm{x}^\natural \rangle| / \|\bm{x}^t_\perp\|_2$ on semilog-Y.
- **Verbatim Yuxin Chen Caption Style**:
  > `(a) The ratio $|\langle\bm{x}^{t},\bm{x}^{\natural}\rangle| / \|\bm{x}_{\perp}^{t}\|_{2}$, and (b) the size $|\langle\bm{x}^{t},\bm{x}^{\natural}\rangle|$ of the signal component and the $\ell_{2}$ error vs.~iteration count, both plotted on semilogarithmic scales. The results are shown for $n=100,200,500,800,1000$ with $m=10n$, $\eta_{t}\equiv 0.1$, and $\|\bm{x}^{\natural}\|_{2}=1$.`

### Exemplar 7: Main Results Multi-Norm Log-Log Scaling (`2001.05484` & `1711.10467`)
- **What to plot**: Overlay $\|\cdot\|_{\mathrm{F}}$, $\|\cdot\|$, $\|\cdot\|_{2,\infty}$, and $\|\cdot\|_\infty$ vs. noise $\sigma$ (or SNR) in a log-log plot, plus a dashed theoretical reference slope.
- **Verbatim Yuxin Chen Caption Style**:
  > `The relative estimation error of $\bm{L}_{\mathsf{cvx}}$ measured by both $\|\cdot\|_{\infty}$ (i.e.~$\|\bm{L}_{\mathsf{cvx}}-\bm{L}^{\star}\|_{\infty}/\|\bm{L}^{\star}\|_{\infty}$) and $\|\cdot\|$ (i.e.~$\|\bm{L}_{\mathsf{cvx}}-\bm{L}^{\star}\|/\|\bm{L}^{\star}\|$) vs.~the standard deviation $\sigma$ of the noise in a log-log plot. The results are reported for $n=1000$, $r=5$, $p=0.2$, $\rho_{s}=0.1$, $\lambda=5\sigma\sqrt{np}$, averaged over 50 independent trials.`

### Exemplar 8: Lemma-Level Mechanism Plot — Convex/Nonconvex Equivalence or LOO Gap (`1906.04159` & `2001.05484`)
- **What to plot**: Overlay estimation error $\|\bm{L}_{\mathsf{cvx}} - \bm{L}^\star\|$, $\|\bm{L}_{\mathsf{ncvx}} - \bm{L}^\star\|$, AND their mutual distance $\|\bm{L}_{\mathsf{cvx}} - \bm{L}_{\mathsf{ncvx}}\|$ on the same log-log plot so the reader visually sees the proximity gap is 1–2 orders of magnitude smaller.
- **Verbatim Yuxin Chen Caption Style**:
  > `(a) The relative estimation errors of both $\bm{L}_{\mathsf{cvx}}$ and $\bm{L}_{\mathsf{ncvx}}$ and the relative distance between them vs.~the standard deviation $\sigma$ of the noise. (b) The corresponding quantities for the sparse component $\bm{S}_{\mathsf{cvx}}$ and $\bm{S}_{\mathsf{ncvx}}$. The results are averaged over 50 independent trials for $n=1000$, $r=5$, $p=0.2$.`

### Exemplar 9: Statistical Inference Calibration — 200-Trial Q-Q Plots (`1906.04159`)
- **What to plot**: 1×3 strip of Q-Q plots comparing empirical quantiles of standardized test statistics $T_{12}, T_{13}, T_{14}$ against $\mathcal{N}(0,1)$ with a $45^\circ$ dashed red reference line.
- **Verbatim Yuxin Chen Caption Style**:
  > `Q-Q (quantile-quantile) plots of $T_{12}$, $T_{13}$ and $T_{14}$ vs.~the standard normal distribution in (a), (b) and (c), respectively. The results are reported over 200 independent trials for $r=5$, $p=0.4$ and $\sigma = 10^{-3}$.`

---

## Part 4: Conceptual & Proof-Architecture Diagram Recipes (3 Exemplars)

### Exemplar 10: Geometric Good-Region & Trajectory Triptych (`1711.10467` Fig 3)
- **Layout**: `1×3` vector panels (`figsize=(6.8, 2.2)`):
  - `(a)` Draw a circle (`\ell_2` ball around $\bm{x}^\star$) intersected with a shaded parallel strip (`alpha=0.18`, incoherence region $|\bm{a}_j^\top(\bm{x}-\bm{x}^\star)| \lesssim \sqrt{\log n}$).
  - `(b)` Draw arrow $\bm{x}^0 \to \bm{x}^1$ staying inside the circle but escaping the shaded strip (red `×` + label `loses local smoothness`).
  - `(c)` Draw smooth trajectory $\bm{x}^0 \to \bm{x}^1 \to \cdots \to \bm{x}^\star$ locked strictly inside the shaded intersection.

### Exemplar 11: Auxiliary / Leave-One-Out Sequence Coupling (`1711.10467` Fig 5 & `1803.07726` Fig 7)
- **Layout**: `1×2` (or `1×4`) vector panels:
  - **Left**: Stack clean sample blocks $\{\bm{a}_1, \dots, \bm{a}_m\}$ → $\{\bm{x}^t\}$ next to $\{\bm{a}_1, \dots, \cancel{\bm{a}_l}, \dots, \bm{a}_m\}$ → $\{\bm{x}^{t,(l)}\}$ (dropped sample crossed out in red `#D55E00`).
  - **Right**: Draw shaded good region; solid blue trajectory $\{\bm{x}^t\}$ hugged tightly by dashed teal trajectory $\{\bm{x}^{t,(l)}\}$; annotate tiny double-headed arrow $\|\bm{x}^t - \bm{x}^{t,(l)}\|_2 \ll \text{radius}$ + `independent of a_l ⇒ stays inside`.

### Exemplar 12: Smoothness / Multi-Stage Bound Collision Schematic (`1803.07726` `analysis_loo` & Game-Theory Lower Bound)
- **Layout**: `1×2` vector panels (see full runnable code in `./scripts/plot_principle_diagrams_example.py`):
  - **Left**: Plot the constraint cone/band (e.g., regret-induced variation band on $p(t,c)$ or Stage 1 / Stage 2 vertical regime dividers) and mark the forbidden violation with a red dashed curve + `×`.
  - **Right**: Overlay the random fluctuation window (e.g., shaded gray LIL band $\Delta c \asymp \sqrt{t\log\log t}$) with a vermilion double-headed arrow highlighting the forced lower-bound gap $\Omega(t^{-1/8}\log\log t)$.

---

## Part 5: Authentic Yuxin Chen Theorem Statements (2 LaTeX Exemplars)

### Exemplar 13: Multi-Guarantee Upper Bound Theorem (`[\textsf{...}]` + `subequations` + hidden constants)
```latex
\begin{theorem}[\textsf{Optimal regret and last-iterate convergence from action counts alone}]
\label{thm:upper-bound}
Fix any repeated competitive two-action game with a unique mixed-strategy Nash equilibrium $(p^\star, q^\star)$, and fix any pre-specified count-error bound $E \ge 0$.
There exists a pair of deterministic count tables $(f, g)$ (observing only the round $t$ and the opponent's cumulative action counts up to error at most $E$) such that the following two guarantees hold simultaneously:
\begin{subequations}
\begin{align}
  \mathrm{Regret}_T(f) &\le C \sqrt{T} \quad \text{against any opposing action sequence, for all } T \ge 1; \label{eq:thm-regret} \\
  |p_t - p^\star| + |q_t - q^\star| &\le C' \, t^{-1/8}\log\log t \quad \text{for all sufficiently large } t, \text{ almost surely,} \label{eq:thm-rate}
\end{align}
\end{subequations}
where $C, C' > 0$ are constants depending only on the game payoffs and $E$.
\end{theorem}
```

### Exemplar 14: Sharp Matching Lower Bound Theorem (`Fix/Consider → Suppose → Then`)
```latex
\begin{theorem}[\textsf{Matching almost-sure lower bound under exact counts}]
\label{thm:lower-bound}
Consider the same setting as Theorem~\ref{thm:upper-bound} with exact action counts ($E = 0$).
Suppose that a pair of deterministic count tables $(f, g)$ guarantees $\mathrm{Regret}_T \le C\sqrt{T}$ against any opposing action sequence for some constant $C > 0$.
Then there exists a constant $c > 0$ (depending only on $C$ and the game) such that, almost surely,
\[
  |p_t - p^\star| + |q_t - q^\star| \;\ge\; c \, t^{-1/8}\log\log t \qquad \text{infinitely often.}
\]
\end{theorem}
```
