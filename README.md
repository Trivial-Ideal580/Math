# Math

一些数学问题与结果。

本仓库用于归档独立完成的数学研究：每个成果占一个子目录，包含可阅读的论文、可复现的验证材料，以及如实标注的验证边界。

## 成果

| 方向 | 目录 | 内容 | 验证状态 |
|---|---|---|---|
| 有限循环群上的非局部分离约束变分问题 | [cyclic-separation](cyclic-separation/) | 中英文论文（30 个编号结果、各 25 页）、Lean 4 局部命题审计、精确有理区间证书、小实例数值核验 | 论文证明完整；Lean 内核检验 21 条局部结论、4 条一般命题仅登记；证书与 CI 通过 |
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

仓库根目录只放仓库级说明和 GitHub Actions 配置。工作流必须位于 `.github/workflows/`，因此各成果的 CI 作业在根目录统一声明，并以对应子目录为工作目录。

## 验证标注

本仓库区分四种证据：

- **论文证明**：手写数学论证，经过内部检查但不等同于同行评审。
- **Lean 内核检验**：机器检查的定理，逐条列在 `audit/coverage.md`。
- **精确证书**：如区间算术与有理数计算，验证的是显式编码的表达式。
- **数值实验**：用于发现现象和交叉验证，不构成证明。

每个项目的 README 都会明确说明哪些结论超出了形式化或证书覆盖的范围。

## 持续集成

根目录的 [`verify.yml`](.github/workflows/verify.yml) 在每次推送和拉取请求时运行：

- `certificate`：校验 `cyclic-separation` 的 `SHA256SUMS`，运行区间证书与源检查；
- `flow-checks`：校验 `flow-research` 的 `SHA256SUMS`，运行六阶 BCH 与符号检查；
- `lean`：构建 `cyclic-separation` 的 Lean 工程并检查公理依赖；
- `flow-lean`：构建 `flow-research` 的 Lean 工程并检查公理依赖。

两个 Lean 工程都会在 CI 中构建；各项目 README 仍分别说明形式化覆盖的边界。

新增成果时，在同一个工作流中增加对应作业，并把工作目录指向该成果的子目录。

## 使用

~~~sh
git clone https://github.com/Trivial-Ideal580/Math.git
cd Math/cyclic-separation
~~~

然后按该目录 README 的说明阅读论文、构建 Lean 审计或复现计算。

## 作者与许可

作者：Trivial-Ideal580。本仓库尚未声明开源许可证；如需引用或再利用，请先联系作者。
