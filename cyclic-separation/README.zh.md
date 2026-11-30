# 循环分离约束变分问题

[![Verify](https://github.com/Trivial-Ideal580/Math/actions/workflows/verify.yml/badge.svg)](https://github.com/Trivial-Ideal580/Math/actions/workflows/verify.yml)

本目录包含完整的中英文论文、Lean 4 局部命题审计、精确区间证书、数值核验脚本和审计记录。

研究对象是有限循环群上的离散变分问题

$$
C_{N,s}(p)=\min_{|u_{i+s}-u_i|\ge1}\sum_i |u_{i+1}-u_i|^p ,
$$

其中 $u:\mathbb Z/N\mathbb Z\to\mathbb R$， $1\le s\le N/2$， $p\gt 0$。相邻的标签差被 $p$ 次幂惩罚，而相距 $s$ 的标签必须至少相差 $1$。约束是非局部且有方向的，标签允许重复；分离加在一族边上，变差量在另一族边上。

## 这个项目做了什么

论文回答四个问题。

1. 对每个 $N$、每个非零步长 $s$ 和每个 $p\gt 0$，精确最小值 $C_{N,s}(p)$ 是多少，所有极小元是什么？
2. 答案如何随 $p$ 变化？凹指数和线性指数惩罚大量小跳跃，凸指数倾向于摊平变差，二者之间可能出现真正的相变。
3. 当 $N\to\infty$、有理比值 $s/N\to\alpha$ 时，极限连续问题是什么？答案同时取决于指数范围和算术对齐。
4. 有限问题的计算复杂度如何？能否在多项式时间内算出最小值，算术模型是什么？

方法上综合了：把步长 $s$ 的间隙与相邻增量联系起来的差分恒等式；凸指数下的符号腔与 KKT 系统；凹指数下的随机取整；三扇区情形 $N=3m,\ s=m$ 的标量严格凸约化；带胞元问题和链问题的 $\Gamma$ 收敛；以及分块动态规划。

## 取得的成果

- **对径情形（定理 2.1）**：若 $N=2s$，则对一切 $p\gt 0$ 有 $C_{N,s}(p)=2$，全部极小元为两段长度 $s$ 的常值块，取值相差 $1$。
- **一致界与大步长（定理 2.2，推论 2.3）**：对径值是下界，离开对径步长时存在显式间隙。若 $N/3\le s \lt N/2$，则 $0 \lt p \le 1$ 时 $C_{N,s}(p)=2+2^p$；渐近为 $N/s+O_p(1)$（ $0 \lt p \le 1$）与 $N/s^p+O_p(1)$（ $p\gt 1$）。
- **凹指数（定理 3.1）**： $0 \lt p \le 1$ 时，对任意可行向量做公共随机取整仍可行且不增能量。因此 $C_{N,s}(p)$ 等于整点配置上 $\sum_j c_j(z)j^p$ 的最小值。 $p \lt 1$ 时全部极小元都是整点的； $p=1$ 时极小集是各符号腔凸包的并。
- **凸指数（定理 3.2）**： $p\gt 1$ 时，每个符号腔和每组独立活跃约束通过有限 KKT 系统唯一确定一个候选，最小候选能量即 $C_{N,s}(p)$，每个腔至多一个极小元。 $p=2$ 时能量为 $\mathbf 1^\top G_I^{-1}\mathbf 1$，最小值与极小坐标均为有理数。
- **三扇区相变（定理 5.1、5.3，推论 5.2、5.4）**： $N=3m,\ s=m,\ p\gt 1$ 时 $C_{3m,m}(p)=\min\lbrace 4,B_m(p)\rbrace$，其中 $B_m$ 是严格凸标量问题。单次变号相 $S_m=\lbrace p\gt 1:B_m(p) \lt 4\rbrace$ 非空当且仅当 $m\ge39555$，此时它是一个开区间且恰有两个边界指数。极限临界指数 $p_{\ast}\approx1.28326222$，证书把切换点定位在 $39553.2944 \lt M(h_0) \lt 39553.2955$。
- **连续极限（定理 6.1、6.2）**： $p=1$ 时 $\Gamma$ 极限是全变差； $0 \lt p \lt 1$ 时是原子跳跃能量 $\sum_t|u(t+)-u(t-)|^p$； $p\gt 1$ 时是有向界面能量，边权为腔标签之间的转移代价，且 $C_{qm,am}(p)\downarrow D$，误差 $O(m^{1-p})$。 $0 \lt p \le 1$ 时成立精确复制 $C_{qm,am}(p)=C_{q,a}(p)$。
- **非对齐与缺陷情形（第 7 节）**：单侧有理与无理极限、局部凹性转变、固定缺陷界面能量、精确单位缺陷分支，以及任意网格序列的逃逸判据，补全了对齐情形之外的图像。
- **算法（定理 8.1、8.3、8.4）**： $0 \lt p \le 1$ 时，在给定权 $j^p$ 的前提下，分块动态规划用 $N^{O(1)}$ 次实数运算求出最小值与一个极小元，指数与 $p,s$ 无关； $p=1$ 时位复杂度也是多项式。 $p\gt 1$ 时每个极小元的方向变化数不超过 $K_p$，故只需比较 $O_p(N^{K_p})$ 个凸问题， $p=2$ 时位复杂度为多项式。

中英文稿均含 30 个编号结果（15 个定理、7 个命题、8 个推论），标签和顺序一一对应，各 25 页。

## 验证范围

Lean 已证明局部代数引理、平移对称性、四顶点二次对径特例，以及阈值中的整数比较步骤；四条更一般的主张仅登记为 `Prop` 定义。

**全文并未在 Lean 中整体形式化。** 构建成功不等于验证了一般对径定理、随机取整、标量相约化、区间证书的解析约化、任何 Gamma 收敛定理或复杂度定理。详见 [coverage](audit/coverage.md) 与 [validation](audit/validation.md)。

Python 区间证书使用精确有理算术与外向取整的十进制初等函数，是与 Lean 分离的验证层。小实例数值优化属于探索性验证。

## 目录内容

| 路径 | 内容 |
|---|---|
| `paper/` | 中英文 PDF 与 LaTeX 源码 |
| `lean/` | Lean 4.19.0 工程：`LocalAudit.lean`、`Claims.lean`、`AxiomAudit.lean` |
| `scripts/` | 区间证书、源检查、小实例核验 |
| `audit/` | 覆盖表、验证报告、构建与证书日志 |
| `SHA256SUMS` | 本目录全部文件的 SHA-256 |

本目录是 [Math 仓库](https://github.com/Trivial-Ideal580/Math) 中的 `cyclic-separation` 成果。GitHub Actions 工作流必须放在仓库根目录，因此对应的 `../.github/workflows/verify.yml` 以本目录为工作目录，分别运行证书和 Lean 构建。

## 构建与复现

论文（需 XeLaTeX、AMS 宏包、fontspec、PGFPlots、Latin Modern Roman、Noto Serif CJK SC），在本目录执行：

~~~sh
make papers
~~~

Lean 审计（固定 Lean 4.19.0 与 Mathlib v4.19.0）：

~~~sh
cd lean
lake exe cache get Mathlib/Tactic/Linarith.lean Mathlib/Tactic/NormNum.lean Mathlib/Tactic/Ring.lean Mathlib/Tactic/Positivity.lean Mathlib/Data/Real/Basic.lean Mathlib/Analysis/SpecialFunctions/Pow/Real.lean
lake build
~~~

计算复现：

~~~sh
python3 scripts/threshold_certificate.py
python3 scripts/check_sources.py
python3 -m pip install -r requirements-numerics.txt
python3 scripts/verify_small.py
sha256sum -c SHA256SUMS
~~~

在 Windows 上运行源检查前请设置 `PYTHONUTF8=1`，否则默认 GBK 编码无法读取 UTF-8 的 LaTeX 源文件。

## 说明

区间证书验证的是脚本中显式编码的区间表达式；把这些表达式与解析导数对应起来依赖论文中的推导。小实例检查是数值证据而非证明。

许可：仓库整体采用 MIT，唯一例外是 `paper/` 下的论文，按 CC BY 4.0 单独授权。作者身份在仓库层面声明，不出现在论文标题页。详见根目录的 `LICENSE` 与 `LICENSE-papers.md`。
