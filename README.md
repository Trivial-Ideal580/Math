# Math

一些数学问题与结果。

本仓库用于归档独立完成的数学研究：每个成果占一个子目录，包含可阅读的论文、可复现的验证材料，以及如实标注的验证边界。

## 成果

| 方向 | 目录 | 内容 | 验证状态 |
|---|---|---|---|
| 有限循环群上的非局部分离约束变分问题 | [cyclic-separation](cyclic-separation/) | 中英文论文（30 个编号结果、各 25 页）、Lean 4 局部命题审计、精确有理区间证书、小实例数值核验 | 论文证明完整；Lean 内核检验 21 条（7 条实质不等式链、2 条一步估计、12 条代数恒等式或化简）、4 条一般命题仅登记；证书与 CI 通过 |
| 向量场流的非交换性与 Lie 代数结构 | [flow-research](flow-research/) | 中英文论文（16 / 19 页）、独立审查报告（5 页）、精确 BCH 与矩证书、随机分裂实验、Lean 4 审计与验证日志 | 论文证明完整；精确 Python 检查通过；Lean 六条声明内核验证通过 |

## 仓库结构

每个成果遵循同一布局：

```
<project>/
├── README.md          项目做了什么、取得了什么成果、如何复现
├── README.zh.md       中文说明
├── Makefile           构建与检查入口
├── paper/             论文 PDF 与 LaTeX 源码
├── lean/              可选：Lean 形式化工程
├── scripts/           证书、检查与数值脚本
├── audit/             验证报告与执行记录
├── data/ figures/     可选：数据与实验图
├── requirements*.txt  可选：运行依赖
└── SHA256SUMS         目录内全部文件的校验和
```

仓库根目录只放仓库级说明、许可文件（`LICENSE`、`LICENSE-papers.md`）和 GitHub Actions 配置。工作流必须位于 `.github/workflows/`，因此各成果的 CI 作业在根目录统一声明，并以对应子目录为工作目录。

## 验证标注

本仓库区分四种证据：

- **论文证明**：手写数学论证，经过内部检查但不等同于同行评审。
- **Lean 内核检验**：机器检查的定理，逐条列在 `audit/coverage.md`。
- **精确证书**：如区间算术与有理数计算，验证的是显式编码的表达式。
- **数值实验**：用于发现现象和交叉验证，不构成证明。

每个项目的 README 都会明确说明哪些结论超出了形式化或证书覆盖的范围。

## 持续集成

根目录的 [`verify.yml`](.github/workflows/verify.yml) 在每次推送和拉取请求时运行五个作业：

- `sources`：扫描两个 Lean 工程，禁止 `sorry` / `admit` / `axiom` 声明 / `native_decide`；
- `certificate`：校验 `cyclic-separation` 的 `SHA256SUMS`，运行区间证书、源检查与小实例数值核验；
- `flow-checks`：校验 `flow-research` 的 `SHA256SUMS`，运行六阶 BCH 与符号检查；
- `lean`：构建 `cyclic-separation` 的 Lean 工程，并逐条断言 `#print axioms` 的输出只含三条标准公理；
- `flow-lean`：构建 `flow-research` 的 Lean 工程，同样断言六条声明的公理集。

公理断言是刻意加的：`lake build` 成功并不能排除 `sorryAx`，只有检查打印出来的公理依赖才能。
所有 Action 都按 commit SHA 固定，避免上游 tag 被移动。

两个 Lean 工程都会在 CI 中构建；各项目 README 仍分别说明形式化覆盖的边界。

新增成果时，在同一个工作流中增加对应作业，并把工作目录指向该成果的子目录。

## 使用

~~~sh
git clone https://github.com/Trivial-Ideal580/Math.git
cd Math/cyclic-separation
~~~

然后按该目录 README 的说明阅读论文、构建 Lean 审计或复现计算。

## 作者与许可

作者：Trivial-Ideal580。

**本仓库整体按 MIT 发布**（见 [LICENSE](LICENSE)）：代码、Lean 源码、脚本、构建与 CI 配置、
`audit/` 报告与文档，都可以自由使用、修改、再分发。

**论文单独授权**：各成果目录下 `paper/` 里的 LaTeX 源码与编译出的 PDF 不适用 MIT，
而是按 **CC BY 4.0**（见 [LICENSE-papers.md](LICENSE-papers.md)）——可以转载、改编、
商用，但必须保留署名并注明修改。这是仓库里唯一的许可例外；两者冲突时以
`LICENSE-papers.md` 为准。

分开的原因是两者诉求不同：代码希望零摩擦复用，论文希望被引用时保留归属。

引用时请注明作者与来源仓库。仓库内的两份稿件按匿名稿保留：作者身份以本仓库与上述许可
为准，如需正式署名版本（署名行、日期、单位）可以开 issue。

