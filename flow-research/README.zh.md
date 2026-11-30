# 向量场流的非交换性

[![Verify](https://github.com/Trivial-Ideal580/Math/actions/workflows/verify.yml/badge.svg)](https://github.com/Trivial-Ideal580/Math/actions/workflows/verify.yml)

本目录归档一个关于向量场流交换性的研究项目：中英文两份论文、一份独立审查报告，以及精确符号计算、数值实验与 Lean 审计源码。

## 这个项目做了什么

交换两个向量场的流会留下位移，而位移有三个不同的量级问题。项目把它拆成三个定量问题：

1. **固定两个时间**：比较 $Q_tP_s$ 与 $P_sQ_t$ 的终点，用两个导数界给出尖锐传播因子；
2. **固定总时间**：要求所有低阶位移严格归零，把预算集中在指定的中心方向，求最少脉冲段数、最短时间与最大位移；
3. **固定宏观时间**：大量随机微回路累积后剩下什么，给出偏差、方差、中心极限与扩散极限。

核心模型是 $\mathbb R^{k+2}$ 上的无漂移控制系统

$$
X=\partial_x,\qquad Y=\sum_{j=0}^{k}\frac{x^j}{j!}\partial_{z_j},\qquad
\dot q=uX+vY,\qquad q(0)=0,
$$

预算为 $H=\int|u|$、 $V=\int|v|$。低阶闭合指 $x(T)=z_0(T)=\cdots=z_{k-1}(T)=0$，只留下中心位移 $z_k(T)$。把竖直控制按 $x$ 的取值合并成有符号测度，低阶闭合就变成低次矩消失，最高矩给出 $z_k$；最优脉冲因此化为 Chebyshev 多项式支撑点上的矩问题。自由三阶层用闭合面积与三阶矩分类；BCH 系数用自由李代数的 Lyndon 基核对；剪切族的最优阶条件恰好是 Gaussian 求积；随机排序用条件矩、鞅论与 Markov 极限处理。

## 取得的成果

- **尖锐传播因子（定理 3.1）**：在包含全部中间轨道的凸域上，记导数界为 $L_X,L_Y$、括号上界为 $M$，则
  $\displaystyle D\le M E_{L_X}(|s|)E_{L_Y}(|t|),\qquad E_L(a)=\int_0^a e^{Lu}\thinspace du .$
  系数对每一对非负导数界都最优；当 $s,t\to0$ 且 $st\ne0$ 时 $D/|st|\to\lVert[X,Y]\rVert_{C^0(K)}$。若两场局部 $C^{1,1}$，回路位移满足
  $C(p)=p+stB(p)+O(|st|(|s|+|t|))$。
- **最优脉冲与最短时间（定理 4.1）**：所有低阶闭合轨道满足
  $\displaystyle |z_k(T)|\le\frac{VH^k}{k!\thinspace 2^{3k-1}},$
  且每对正预算都可取等。任一非零纯中心位移至少需要 $2(k+1)$ 段单轴脉冲，取等轨道恰用这么多段。在 $|u|+|v|\le1$ 下达到 $|z_k|=d$ 的最短时间为
  $\displaystyle T_{\min}(d)=\left(\frac{k!\thinspace 2^{3k-1}(k+1)^{k+1}|d|}{k^k}\right)^{\frac{1}{k+1}} .$
- **近等号刚性（定理 4.2）**：对总变差不超过 $1$、低于 $k$ 阶的矩全为零、缺口 $\delta=1-\int T_k\thinspace d\nu$ 的测度，到 Chebyshev 极值测度 $\nu_{\ast}$ 的有界 Lipschitz 距离满足
  $\displaystyle \lVert\nu-\nu_{\ast}\rVert_{\mathrm{BL}}\le \delta+\frac{\pi}{\sqrt 2\thinspace k}\left(1+\sum_{i=0}^k\lVert L_i'\rVert_\infty\right)\sqrt{\delta}.$
  对每个固定 $k\ge2$，指数 $1/2$ 最优； $k=1$ 时为线性界 $\lVert\nu-\nu_{\ast}\rVert_{\rm BL}\le\delta$。
- **六阶 BCH 全表**：两套独立算法（张量对数与指数微分递推）在 $1$ 至 $6$ 阶的全部 $126$ 个词坐标上逐项一致，化为 $23$ 个 Lyndon 坐标后残差为零。系数表在 `data/bch.csv`。
- **流词接触判据（定理 6.1）**：固定 $q\ge2$ 与点 $p$，以下等价：所有长度 $2$ 到 $q$ 的李单项式在 $p$ 处消失；每个固定流词的终点与“先走总 $X$、再走总 $Y$”的终点在各段时间的原点处有相同的 $q$-jet。逐阶检查 Lyndon 基即可。
- **自由三阶层（定理 6.2）**：要求一、二阶为零、三阶对数为 $m[X,[X,Y]]+n[Y,[Y,X]]$ 且 $(m,n)\ne(0,0)$ 时，最少段数为六（ $mn\ne0$）或八（ $mn=0$）。
- **剪切族最优阶（定理 6.3）**：对 $X=\partial_x$、 $Y=f(x)\partial_z$，总水平时间 $h$、竖直脉冲 $b_ih$ 位于相对高度 $c_i$，达到整体 $p$ 阶的局部条件为 $\sum b_ic_i^j=1/(j+1)$（ $0\le j \lt p$）。最高阶为 $2m$，且唯一由 $[0,1]$ 上的 Gaussian 求积节点与权重达到。
- **随机排序的方差与中心极限（定理 7.1）**：对独立公平排序，终点竖直误差满足
  $\displaystyle \mathbb E E_n=\frac{h^2}{12}\left(f'(T)-f'(0)\right)+O(h^3),\qquad \operatorname{Var}E_n=\frac{h^2}{4}\sum_{i=0}^{n-1}\left(f(x_{i+1})-f(x_i)\right)^2,$
  并有 $h^{-3/2}(E_n-\mathbb E E_n)\Rightarrow N\left(0,\frac14\int_0^T f'(x)^2\thinspace dx\right)$。
- **微回路 Markov 极限（定理 7.2）**：在平坦环面上取同阶闭环、独立选型并以条件概率 $\frac{1\pm ab_i}{2}$ 选取正反方向，宏观步长 $\Delta=a^2$ 时步链在 $D([0,T],\mathbb T^d)$ 中依分布收敛到生成元
  $L=\sum_i p_i\left(b_iW_i+\frac12W_i^2\right)$ 的连续扩散，终点弱误差为 $O(\varepsilon)$。
- **纯中心扩散预算（推论 7.3）**：若每个随机回路精确闭合低阶坐标、预算不超过 $\varepsilon H,\varepsilon V$，则在时间步 $\varepsilon^{2(k+1)}$ 下中心过程收敛到方差率为 $\mathbb E\xi^2$ 的布朗运动，且
  $\displaystyle \mathbb E\xi^2\le D_k^2,\qquad D_k=\frac{VH^k}{k!\thinspace 2^{3k-1}} .$
  正预算下取等当且仅当端点分布为 $\mathbb P(\xi=\pm D_k)=\frac12$。
- **最坏近等号常数（定理 9.1）**：对每个固定 $k\ge2$，存在正实代数数 $\beta_k$ 使最坏 BL 距离满足 $B_k(d)=\beta_k\sqrt d+o(\sqrt d)$；对 $0\le d\le1$，至多 $k+3$ 个原子的测度即可达到上确界。显式 $\beta_k$ 仍待计算。

## 验证与证据等级

审查报告把材料分成四类，并明确不保留未证明的 D 类条目：

- **A 类**：有解析证明，可使用标准定理；
- **B 类**：有严格界的有限精确计算证书（有理或符号算术）；
- **C 类**：可复现的浮点实验；
- **E 类**：项目边界，列出未覆盖的问题。

已经运行并记录的结果：

- 精确检查： $126$ 个词的链矩阵系数全部匹配；Chebyshev 端点恒等式 $k=1,\ldots,14$； $k=4$ 内部节点扰动的缺口恒等式 $2h^2$；六段三阶公式与八段纯词。
- 数值实验：每个步长 $20{,}000$ 条路径，固定种子 $314159$；矩阵例子中 Lie 误差除以 $h^2$ 约为 $0.5000003$，Strang 误差除以 $h^3$ 约为 $0.1666667$。
- 论文：中文 $16$ 页、英文 $19$ 页、审查报告 $5$ 页，报告中记录两份论文的 $28$ 个标签对应。

**Lean 审计已通过内核验证。** `lean/Audit.lean` 包含 `rectangle`、`moment_certificate`、`quadratic_residual`、`degree_two_extremizer`、`fair_of_centered`、`six_pulse_moments` 六个声明，没有 `sorry` 或自定义公理。在 Lean 4.19.0 与 mathlib v4.19.0 下，`lake build Audit` 与 `lake env lean Audit.lean` 均成功退出（警告按错误处理），六条声明仅依赖 `propext`、`Classical.choice` 与 `Quot.sound`。运行记录见 [`lean/verification.log`](lean/verification.log)，依赖版本固定在 [`lean/lake-manifest.json`](lean/lake-manifest.json)。连续控制、过程收敛与全阶稳定性不在六条证书范围内。详见 [`lean/README.md`](lean/README.md)。

论文中的解析结论是手写证明；审查报告是项目自审，包含独立复算、反例与查新记录，**不是外部同行评审**，也不主张优先权。

## 目录内容

| 路径 | 内容 |
|---|---|
| `paper/flows-zh.tex` / `paper/flows-zh.pdf` | 中文论文（16 页）：摘要、六阶 BCH 全表、相图与参考文献 |
| `paper/flows-en.tex` / `paper/flows-en.pdf` | 英文论文（19 页），与中文稿共享定理标签与数据 |
| `paper/flows-audit.tex` / `paper/flows-audit.pdf` | A–E 分级、独立复算、反例、查新记录与局限性（5 页） |
| `scripts/bch.py` | 张量对数与微分递推两套精确 BCH 生成，及 Lyndon 基转换 |
| `scripts/review_checks.py` | 独立链矩阵词检验、Chebyshev 与矩证书、六段/八段恒等式 |
| `scripts/experiments.py` | 随机分裂、稳定性与矩阵误差实验，生成 CSV 与图 |
| `data/` | 有理 BCH 系数与数值结果 |
| `figures/` | 实验图（PDF 与 PNG） |
| `lean/` | Lean 4.19.0 审计源码、mathlib 版本固定与说明 |
| `lean/verification.log` | Lean 构建与公理输出记录 |
| `audit/verification.txt` | 已记录的执行结果与环境 |

## 复现

需要 Python 3.12 与 `requirements.txt` 中的版本。在本目录执行：

```sh
python -m pip install -r requirements.txt
make checks          # 精确检查：bch.py + review_checks.py
make experiments     # 随机分裂与矩阵实验，重写 data/ 与 figures/
make pdf             # 需要 XeLaTeX 与相关字体
```

`make checks` 中的 `review_checks.py` 依赖 SymPy；`make experiments` 需要 NumPy、SciPy、Matplotlib，并固定 `OPENBLAS_NUM_THREADS=1`。CSV 保留未舍入的浮点结果，图由脚本重新生成。

论文使用 XeLaTeX，依赖 fontspec、amsmath、amssymb、amsthm、booktabs、geometry、TikZ、hyperref，以及 Noto Serif CJK SC 与 Latin Modern Roman；每个 TeX 文件自包含参考文献与图。

## 说明

`audit/verification.txt` 记录的是作者环境中的运行结果；换用其他库版本时，浮点末位可能不同。

许可：仓库整体采用 MIT，唯一例外是 `paper/` 下的论文，按 CC BY 4.0 单独授权。作者身份在仓库层面声明，不出现在论文标题页。详见根目录的 `LICENSE` 与 `LICENSE-papers.md`。
