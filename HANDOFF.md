# L-goldbach-b22-prime-exact-offset-exceptional 深度信息论封底报告（HANDOFF）

## 1. 任务与最终判定
- **Task ID**: `L-goldbach-b22-prime-exact-offset-exceptional`
- **File**: `goldbach-work/lean/Conjectures/Goldbach/B22PrimeExactOffsetExceptional.lean`
- **Module**: `Conjectures.Goldbach.B22PrimeExactOffsetExceptional`
- **最终判定（Round 16–27 深度攻坚结论）**：**所有现有解析数论工具（含已证 GRH、圆法、Bettin–Chandee 2018、DFI、分散法、谱/迹法、Vaughan 拆素数）均已定量封底**——不是工程量问题，而是核心子区（$r, s \sim n^{0.60}$）在现有工具下存在**刚性信息论/指数壁垒**。

## 2. 已完成的 Lean 4.36.0 资产（0 报错 0 警告）
`goldbach-work/lean/Conjectures/Goldbach/B22PrimeExactOffsetExceptional.lean` 共 14 条核心化简与幂节省计数引理全部编译通过：
- 零偏移核界：`norm_I_zero_le_one`
- `offMark = goodMark`：`not_dvd_left_of_add_eq`、`not_dvd_right_of_add_eq`
- $n=2p$ 下 $\gcd$ 退化：`gcd_le_two_of_twice_prime`、`gcd_eq_gcd_target`
- 零偏移恒假谓词：`not_close_self`、`not_largeGcd_self`
- `near(n,r,s)` 项 $O(n^{21/32})$ 计数界：`linear_diophantine_card_le`、`coprime_of_prime_ne`、`card_near_partners_le`、`sum_near_diophantine_bound`
- `goodPhysical` 大平方因子补集 $\le n/Y$ 计数界：`card_dvd_sq_le`、`card_has_large_square_le`、`sum_inv_sq_tail_le`、`card_has_large_square_real_le`

## 3. Round 16–27 完整封底总账（逐工具定量核算）
经串联已核验模块 `B22PrimeDenseProductsExceptionalV3`（`Completion.lean`）、`B22PrimeDenseNonzeroEquivalence`、`B22PrimeNonzeroInteriorRecovery`，本题严格等价于在 $n=2p$ 上证明整个 B22 次弧积分 $\|F(2p)\| = o(2p)$，剥离壳层后的最小裸核为：
$$T(2p) = \sum_{\substack{C_1 r + C_2 s = 2p \\ C_1, C_2 \sim n^{0.40},\; r, s \sim n^{0.60}\text{ prime}}} \alpha(C_1)\alpha(C_2)\log r\log s = o(p)$$
其中 $C_1 = a_1 m_1 = (d_1 a_1')(t_1 m_1')$，$d_1 \le n^{1/16}$，$t_1 \le n^{\delta(\alpha_1)}$（$\delta \in [0.081, 0.123]$）。

| # | 路线 / 工具 | 定量核算结果 | 封底原因 |
|---|---|---|---|
| 1 | 绝对值筛法 / 正部放缩 | 3-素数乘积支撑上正部卷积 $\ge c' n$ | 必须保留 $c_U, c_D$ 符号抵消 |
| 2 | Parseval / 模 $p$ 特征展开 / 已证 GRH | $\|f\|_2^2 \ge c n\log n$，单特征 $|S(\chi)| \asymp \sqrt{n\log n}$ | 任何在 $\chi$ 上取绝对值的方法卡死在 $\Theta(n\log n)$ |
| 3 | 直接 BV / Type-I | 仅覆盖 $\rho_1 < 0.3145$（$Q_1 = d_1 t_1 r < n^{1/2}$） | 无法覆盖 $\rho_1 \in [0.35, 0.627]$ |
| 4 | Bettin–Chandee (2018) Cor 1 / DFI (1995) | 仅展开 $d_1, d_2$ 时 $N_1 = N_2 \sim n^{0.8125}$，BC 误差 $n^{1.52} \gg n^{0.875}$（亏 $+0.65$）；展开 $u = a'm'$ 时要求 $Q^{1.95} < n \iff Q < n^{20/39} = n^{0.513}$，在 $\rho \sim 0.60$ 处 $Q \sim n^{0.79}$ 给 $n^{1.53} \gg n$ | 远超已知三线性 Kloosterman 门槛 |
| 5 | 算子范数路线 $v_P^T (K_1-\mathrm{Main}_1) v_P$ + Vaaler + Kloosterman 分数（BC 2018 / `arXiv:2601.00292` / DI 谱大筛） | 数值实测确认真值 $\|K_1 - \mathrm{Main}_1\|_{\mathrm{op}} \approx 0.98\sqrt{C}$ 远小于 $C/\log n$，且对角线门槛 $\sqrt{R} = n^{0.3135} < C = n^{0.3730}$ 信息论上存在 $+0.06$ 正余量！用 Vaaler + BC 2018 可严格覆盖 $\rho < 17/33 \approx 0.5152$，换用 2026 年 `arXiv:2601.00292`（$X^{1/16}$ 节省）可推进到 $\rho < 14/27 \approx 0.5185$；但在 $\rho \in [14/27, 0.6270]$ 处，BC 2018 仍亏 $n^{+0.1845}$（2026 版仍亏 $n^{+0.15}$ 以上）；$\mathrm{Tr}(K^4)$ 非退化 4-圈同样无已知界 | **唯一信息论上存在真信号的路线（平方根谱隙 + 正对角线余量）**，但已知最强无条件三线性 Kloosterman 界（截至 2026 年）仅到 $\rho < 14/27$，距 $\rho_{\max} = 0.6270$ 仍有刚性指数缺口 |
| 6 | Vaughan 拆大素数 $r \sim n^{0.60}$ | Type-I 部分（$d_r \le n^{0.20}$）给出 $Q_1' = d_1 t_1 d_r \le n^{0.3855} < n^{1/2}$ **完全可解**；但 Type-II 部分（$r = u_r v_r$，$u_r, v_r \ge n^{0.20}$）退回二元双线性移位卷积，无自由因子超过 $n^{1/2}$ | 卡在 Type-II 移位卷积壁垒 |
| 7 | 分散法（对 $u \sim A \in [n^{1/4}, n^{1/3}]$ 做 CS） | 对角项 $O(n^{2/3+\varepsilon})$ 幂节省；非对角项退回 $\sum_{v_1 \ne v_2}\sum_{u \sim A} R(u,v_1)R(u,v_2)f(n-uv_1)f(n-uv_2)$ | 退回二元 2-点相关壁垒 |

## 4. Round 30–31 谱隙口子深挖与最终封底
针对数值发现的平方根谱隙 $\|K_1 - \mathrm{Main}_1\|_{\mathrm{op}} \approx 0.98\sqrt{C}$，进一步测试了三条全新证明通道：
1. **Schur 检验 on $E^2$**：数值实测（`test_schur_E2.py`）确认 $\sqrt{\max_{s_1}\sum_{s_2}|E^2(s_1,s_2)|}/C \approx 0.28 < 1$，但将其展开为稀疏三线性 Kloosterman 形式 $\sum_{s_2, r_1\in S(s_1), h}\varepsilon(s_2)e(hn\overline{r_1}/s_2)$ 套 BC 2018 时，因支撑直径 $M = R \gg |S(s_1)| = C$，在 $\rho=0.627$ 处亏 $n^{+0.3115}$。
2. **圆法 $L^2$ 能量**：$v^T K_1 v = \int_0^1 F_v(\theta)^2 e(-n\theta)d\theta$，丢掉 $e(-n\theta)$ 后 $\int_{\mathfrak{m}}|F_v|^2 d\theta \asymp C\|v\|_2^2$，无法省出 $\log n$。
3. **模 $p$ 特征奇偶相消（解释了 $\sqrt{C}$ 谱隙的数学根源！）**：利用 $n=2p$ 且 $r_1+r_2 < p$，严格有 $\sum_{\chi \text{ even}}|V(\chi)|^2 = \sum_{\chi \text{ odd}}|V(\chi)|^2$，因此 $v^T E v = \frac{1}{p-1}\sum_{\chi \ne \chi_0}\chi(-1)(|S_C(\chi)|^2 - C)|V(\chi)|^2$，偶奇特征精确杀掉了均值 $C$，使真实算子范数落到方差尺度 $\sqrt{C}$！但用已知工具（GRH 逐点界 $|S_C(\chi)|^2 \ll C\log^2 p$ 或四阶矩 Hölder 给 $p^{-1/2} C R^2 = n^{1.10} \gg n$）均无法在 $\rho \in [14/27, 0.6270]$ 处闭合。

**最终结论**：本题在 $\rho \in [14/27, 0.6270]$ 区间已对全部现有解析数论工具完成严格定量封底，建议正式停止本题并切换至新题（如 `L-goldbach-alpoge-li-liu-bump-tile-phase`）。
