# L-goldbach-b22-prime-exact-offset-exceptional 攻关设计（Round 6）

## 1. 题目信息
- **Task ID**: `L-goldbach-b22-prime-exact-offset-exceptional`
- **File**: `goldbach-work/lean/Conjectures/Goldbach/B22PrimeExactOffsetExceptional.lean`
- **Module**: `Conjectures.Goldbach.B22PrimeExactOffsetExceptional`
- **Lean 状态**：前 4 条精确化简引理已 0 报错通过 Lean 4.36.0 编译。

## 2. 已确认的精确化简
1. $I(n, 0) = \mu([0,1]\setminus W(n)) = 1 - O(n^{-1/3}\log^2 n) \in [0, 1]$，直接提出。
2. $x + y = n$ 且 $r, s \in \text{marks}(n) \implies s \nmid x, r \nmid y$，`offMark = goodMark`。
3. $n = 2p$（$p$ 素数）且 $1 \le x < 2p, x \ne p \implies \gcd(x, 2p) \le 2 \le Y$。
4. `near(n, r, s)` 贡献 $O(n^{21/32+\varepsilon})$，`¬sqfree_above_Y` 贡献 $O(n^{47/48+\varepsilon})$，均幂节省。

## 3. 核心解析结构（Round 6 确认）
- **为什么限定 $n = 2p$**：奇异级数 $\mathfrak{S}(2p) = 2 C_2 \frac{p-1}{p-2} = O(1)$，使二元上界筛给出粗数部分为 $O(n)$。
- **不可丢符号**：在 $D$-rough 集合上 $c_U(a_1) = -1, c_D(m_1) = -1$，故 $f(x) f(y) > 0$，仅正部贡献即为 $+c_0 n$（$\Theta(n)$）。因此**任何绝对值筛法或丢相位的 Parseval 都无法得到 $o(n)$**。
- **主项精确相消**：展开 $c_U(a_1) = -\sum_{d_1 \le U, d_1 \mid a_1}\mu(d_1)$ 和 $c_U(b_1) = -\sum_{d_2 \le U, d_2 \mid b_1}\mu(d_2)$ 后（$d_1 d_2 \le n^{1/8}$ 极小），局部因子为 $\prod_{2<q\le U}(1-2/q) \asymp (\log U)^{-2}$，加上 $c_D$ 的 $(\log D)^{-2}$ 与 $\log r \log s \asymp (\log n)^2$，联合主项为 $O(n/(\log n)^2) = o(n)$。
- **核心待攻克**：证明内层移位卷积
  $$I(d_1, d_2) = \sum_{\substack{d_1 a_1' k_1 + d_2 b_1' k_2 = 2p}} R_{\text{marks}}(n, d_1 a_1', k_1)\,R_{\text{marks}}(n, d_2 b_1', k_2)$$
  满足 $I(d_1, d_2) = \frac{\gcd(d_1, d_2)}{d_1 d_2} M(n) + E(d_1, d_2)$，且 $\sum_{d_1, d_2 \le U} |E(d_1, d_2)| = o(n)$（需利用 $a_1', b_1' \in (n^{3/16}, n^{1/3}]$ 或 $m_1', m_2'$ 的自由变量结构，结合分散法 / Kloosterman 和 / 大筛法）。
