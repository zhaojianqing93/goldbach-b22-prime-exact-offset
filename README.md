# Goldbach B22 Exact-Offset at Twice-Prime Targets (`L-goldbach-b22-prime-exact-offset-exceptional`) — Research Archive & Quantitative Barrier Audit

本仓库收录了针对 Goldbach 平台任务 **`L-goldbach-b22-prime-exact-offset-exceptional`**（`frontier-type2-dyadic-matrix` 路线，两倍素数目标 $n = 2p$ 的零偏移估计）的阶段性研究成果，包括：

1. **14 条已通过 Lean 4.36.0 零报错、零警告编译的核心化简与幂节省计数引理**（[`lean/B22PrimeExactOffsetExceptional.lean`](lean/B22PrimeExactOffsetExceptional.lean)）；
2. **核心等价诊断**：通过串联社区已核验模块，确认本题在逻辑上严格等价于在 $n = 2p$ 上逐点证明整个 B22 深次弧 Type-II 猜想 $\|F(2p)\| = o(2p)$；
3. **正向数学发现（平方根谱隙）**：数值实测发现无权误差矩阵 $E = K_1 - \mathrm{Main}_1$ 满足 $\|E\|_{\mathrm{op}} \approx 0.98\sqrt{C} \ll C / \log n$，并通过模 $p$ 特征奇偶相消严格解释了 $\sqrt{C}$ 谱隙的来源；
4. **10 条现有解析数论路线的定量封底总账**（[`HANDOFF.md`](HANDOFF.md) 及 [`scripts/`](scripts/) 下全部可复现脚本），供后续研究者直接复用、避坑或聚焦唯一正余量口子。

> **当前状态**：原渐近命题尚未证明。在信息论/对角线层面本题**未证死**（存在 $+0.06$ 指数余量与真实 $\sqrt{C}$ 谱隙），但在**所有现有已知解析工具**（含已证 GRH、DFI 1995、Bettin–Chandee 2018、`arXiv:2601.00292` 的 $X^{1/16}$ 改进、Fouvry–Radziwiłł $17/33$、Vaughan 拆素数、分散法、$\mathrm{Tr}(K^2)/\mathrm{Tr}(K^4)$、Schur $E^2$、圆法 $L^2$、模 $p$ 特征四阶矩）下均已定量封底。

---

## 1. 已验证的 Lean 4.36.0 引理资产

文件 [`lean/B22PrimeExactOffsetExceptional.lean`](lean/B22PrimeExactOffsetExceptional.lean)（基于 Lean 4.36.0 + Mathlib `fc4f59e5`）已零报错、零警告通过编译，包含以下 14 条可直接复用的引理：

- **积分核与自动退化**：
  - `norm_I_zero_le_one`：零偏移积分核 $\|I(n, 0)\| \le 1$；
  - `not_dvd_left_of_add_eq`、`not_dvd_right_of_add_eq`：在 $x+y=n$ 且 $r, s \in \mathrm{marks}(n)$（不整除 $n$）时，`offMark` 自动退化为 `goodMark`；
  - `gcd_le_two_of_twice_prime`、`gcd_eq_gcd_target`：在 $n = 2p$ 且 $x \ne p$ 时，$\gcd(x, y) = \gcd(x, 2p) \le 2$；
  - `not_close_self`、`not_largeGcd_self`：零偏移下 `close` 与 `largeGcd` 谓词恒假。
- **`near(n, r, s)` 项 $O(n^{21/32})$ 幂节省计数界**：
  - `linear_diophantine_card_le`、`coprime_of_prime_ne`、`card_near_partners_le`、`sum_near_diophantine_bound`。
- **`goodPhysical` 大平方因子补集 $\le n/Y$（$O(n^{47/48})$ 幂节省）计数界**：
  - `card_dvd_sq_le`、`card_has_large_square_le`、`sum_inv_sq_tail_le`、`card_has_large_square_real_le`。

---

## 2. 核心数学诊断与唯一正余量口子

### 2.1 为什么非零偏移已证毕，而零偏移等价于完整 B22 次弧
社区已核验模块 `B22PrimeDenseProductsExceptionalV3`（`Completion.lean`）、`B22PrimeDenseNonzeroEquivalence` 与 `B22PrimeNonzeroInteriorRecovery` 已解决 $n=2p$ 上的全部非零偏移，其关键在于 $h \ne 0$ 时 $I(n, h) = -\mathrm{major}(n, h)$，将求和完全化归到宽弧 $W(n)$。但在零偏移 $h = 0$ 处，$I(n, 0) = 1 - \mathrm{major}(n, 0)$ 多出常数项 $1$，因此本题严格等价于证明 $\|F(2p)\| = o(2p)$。

### 2.2 平方根谱隙与模 $p$ 特征奇偶相消
在最坏指数区 $r, s \sim R \sim n^{0.60}$、$C_1, C_2 \sim C \sim n^{0.40}$，将核心和写作矩阵二次型 $v_P^T K_\alpha v_P$（其中 $K_\alpha(r, s) = \sum_{C_1 r + C_2 s = 2p}\alpha(C_1)\alpha(C_2)$）：
- 数值实测（[`scripts/audit_full_scaling.py`](scripts/audit_full_scaling.py)、[`scripts/test_err_matrix.py`](scripts/test_err_matrix.py)）表明，无权误差矩阵 $E = K_1 - \mathrm{Main}_1$ 满足 $\|E\|_{\mathrm{op}} \approx 0.98\sqrt{C} \ll C/\log n$，只要能证明 $\|E\|_{\mathrm{op}} = o(C/\log n)$ 即可彻底绕开奇偶屏障。
- 模 $p$ 特征展开揭示了该谱隙的数学根源：因为 $r_1 + r_2 < p$，偶特征与奇特征的 $L^2$ 能量精确相等（$\sum_{\chi\text{ even}}|V(\chi)|^2 = \sum_{\chi\text{ odd}}|V(\chi)|^2$），从而在 $\chi(-1) = \pm 1$ 下精确抵消了 $|S_C(\chi)|^2$ 的均值 $C$，只剩方差项：
  $$v^T E v = \frac{1}{p-1}\sum_{\chi \ne \chi_0}\chi(-1)\big(|S_C(\chi)|^2 - C\big)|V(\chi)|^2$$

### 2.3 现有解析工具的封底边界
- Vaaler + 算子范数 + 三线性 Kloosterman 分数：Bettin–Chandee (2018) 严格覆盖 $\rho < 17/33 \approx 0.5152$；2026 年 `arXiv:2601.00292` 的 $X^{1/16}$ 改进推至 $\rho < 14/27 \approx 0.5185$；在剩余区间 $\rho \in [14/27, 0.6270]$ 仍有 $n^{+0.15}$ 至 $n^{+0.1845}$ 的刚性缺口。
- 全部 10 条路线的定量封底明细见 [`HANDOFF.md`](HANDOFF.md)。

---

## 3. 目录结构

| 路径 | 说明 |
|---|---|
| [`HANDOFF.md`](HANDOFF.md) | 完整封底总账、10 条路线定量核算表与后续突破口 |
| [`DESIGN.md`](DESIGN.md) | 早期结构拆解与 4 项精确化简笔记 |
| [`lean/B22PrimeExactOffsetExceptional.lean`](lean/B22PrimeExactOffsetExceptional.lean) | 14 条已通过 Lean 4.36.0 零报错编译的化简与计数引理 |
| [`scripts/`](scripts/) | 多胞体指数审计、Kloosterman 门槛核算、谱隙/Schur/迹法数值实验脚本 |
