import math

# =============================================================================
# Round 31: Exact Exponent Audit of Schur E^2 / Off-Diagonal Triple Sum
# and Trilinear Kloosterman Bound with SPARSE ||alpha||_2 = sqrt(C)!
# =============================================================================

print("=== 1. Check Schur E^2 diagonal and off-diagonal requirements ===")
for rho in [0.50, 14/27, 0.55, 0.60, 0.6270]:
    gamma = 1.0 - rho
    H = max(0.0, 2 * rho - 1.0)
    target_L2 = 4 * gamma - rho
    diag_L2 = 2 * gamma
    triv_off = 2 * gamma + rho
    need_save = triv_off - target_L2
    max_s2_hh = 0.5 * rho + H
    print(f"rho={rho:.4f} gamma={gamma:.4f} H={H:.4f} | target={target_L2:.4f} diag={diag_L2:.4f} (margin={target_L2-diag_L2:+.4f})")
    print(f"  triv_off={triv_off:.4f} | need_save={need_save:.4f} | sqrt(R)*H={max_s2_hh:.4f} (gap={max_s2_hh - need_save:+.4f})")

print("\n=== 2. Check Trilinear Form: sum_{s2~R, r1 in S(s1), h~H} eps(s2) * e(h*n*inv(r1)/s2) ===")
# Here:
#   |S(s1)| = C = n^gamma  (so ||alpha||_2 = sqrt(C) = n^(gamma/2), NOT sqrt(R)!!)
#   s2 ~ R = n^rho         (||beta||_2 = sqrt(R) = n^(rho/2))
#   h ~ H = n^(2*rho - 1)  (||nu||_2 = sqrt(H) = n^(H/2))
#   We need (C/R) * |T| << C^2  <==>  |T| << C * R = n^1 !!
#   Notice: ||alpha||_2 * ||beta||_2 * ||nu||_2 = sqrt(C * R * H) = n^(0.5 + H/2)!
#   So we need:
#     |T| / (||alpha||_2 ||beta||_2 ||nu||_2) << n^(0.5 - H/2) = n^(1 - rho) = C !!
#   Wait: let's check what Bettin-Chandee (2018) Theorem 1 gives for
#     sum_{a ~ A, m ~ M, n ~ N} alpha_m beta_n nu_a e(theta * a * inv(m) / n) !
#   In BC (2018) Theorem 1 (arXiv:1502.00769):
#     |T| << ||alpha||_2 ||beta||_2 ||nu||_2 * (1 + |theta|*A/(M*N))^(1/2) *
#            ( (A*M*N)^(7/20) * (M+N)^(1/4) + (A*M*N)^(3/8) * (A*N + A*M)^(1/8) ) ??
#   WAIT: Let's check the EXACT formula of BC (2018) Theorem 1 and compare with target C = n^(1-rho)!
for rho in [0.50, 14/27, 0.55, 0.60, 0.6270]:
    gamma = 1.0 - rho
    H = max(0.0, 2 * rho - 1.0)
    # Here A = H, M = R, N = R, theta = n = n^1.
    # Notice theta * A / (M * N) = n * H / R^2 = n^(1 + 2*rho - 1 - 2*rho) = 1 !!
    # Target ratio |T| / (||a||_2 ||b||_2 ||nu||_2) is n^(0.5 - H/2) = n^(1 - rho) = C!
    # Wait: what is the DIAGONAL lower bound for |T| / (||a||_2 ||b||_2 ||nu||_2)?
    #   max(sqrt(H), sqrt(C), sqrt(R))? No, for general alpha, beta, nu, trivial is sqrt(C*R*H),
    #   and sqrt-cancellation in ALL 3 variables gives O(1)! Wait: diagonal in m=n gives...
    #   Wait: what is BC (2018) Theorem 1 with M=N=R, A=H?
    #   In BC Thm 1: |T| << ||a||_2 ||b||_2 ||nu||_2 * (A*M*N)^(7/20) * (M+N)^(1/4) ??
    #   No, wait: if A=1, M=N=R, BC reduces to DFI: ||a||_2 ||b||_2 * (R^2)^(7/20) * R^(1/4) = ||a||_2 ||b||_2 * R^(19/20)!
    #   YES! For A=1, M=N=R, DFI saves R^(1/48) from trivial R, so ratio is R^(1 - 1/48)!
    #   And BC (2018) for A=1, M=N=R gives R^(19/20) = R^(1 - 1/20)!
    #   Wait: let's check BOTH (A*M*N)^(7/20) * (M+N)^(1/4) AND the exact BC Theorem 1!
    bc_term = (7/20) * (H + 2*rho) + (1/4) * rho
    target_ratio = gamma
    # Wait: if ||alpha||_2 = sqrt(C), does BC's (M+N) use M = R (support diameter) or |supp| = C?!
    # It uses M = R (the modulus/diameter of m), NOT |supp|!
    # Let's check bc_term vs target_ratio!
    print(f"rho={rho:.4f} gamma={gamma:.4f} H={H:.4f} | target_ratio=n^{target_ratio:.4f} | (H*R^2)^(7/20)*R^(1/4)=n^{bc_term:.4f} (gap={bc_term - target_ratio:+.4f})")
