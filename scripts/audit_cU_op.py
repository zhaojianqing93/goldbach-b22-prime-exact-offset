import math
import numpy as np

# =============================================================================
# Round 19B: Test TRUE oscillating c_U weight (with U >= 10) on K(r, s)
# and check if ||K||_op = o(C) genuinely holds for B22's exact weight!
# =============================================================================

def sieve_mu(N):
    mu = [0] * (N + 1)
    is_prime = [True] * (N + 1)
    is_prime[0] = is_prime[1] = False
    mu[1] = 1
    primes = []
    for i in range(2, N + 1):
        if is_prime[i]:
            primes.append(i)
            mu[i] = -1
        for p in primes:
            if i * p > N:
                break
            is_prime[i * p] = False
            if i % p == 0:
                mu[i * p] = 0
                break
            else:
                mu[i * p] = -mu[i]
    return mu, is_prime

N_big = 200000
mu, is_prime = sieve_mu(N_big)

print("=== Check oscillation of c_U(a) as U grows ===")
for U in [5, 10, 20, 40, 80]:
    B1, B2 = U * 4, U * 12
    cU = np.zeros(B2 + 1, dtype=np.float64)
    for d in range(1, U + 1):
        md = mu[d]
        if md:
            cU[d::d] -= md
    vals = cU[B1+1:B2+1]
    pos = int(np.sum(vals > 0))
    neg = int(np.sum(vals < 0))
    zero = int(np.sum(vals == 0))
    mean_v = float(np.mean(vals))
    l1_v = float(np.mean(np.abs(vals)))
    print(f"U={U:2d}, a in ({B1},{B2}]: pos={pos:4d}, neg={neg:4d}, zero={zero:4d}, mean={mean_v:+.4f}, L1={l1_v:.4f}, |mean|/L1={abs(mean_v)/max(l1_v,1e-9):.4f}")

print("\n=== Spectral norm of K(r, s) with oscillating c_U (U=12) ===")
for p in [25013, 60013, 120011]:
    n = 2 * p
    C_lo = int(0.6 * (n ** 0.40))
    C_hi = int(1.2 * (n ** 0.40))
    R_lo = int((n / 3) / C_hi)
    R_hi = int((2 * n / 3) / C_lo)
    if R_hi - R_lo > 800:
        mid = (R_lo + R_hi) // 2
        R_lo, R_hi = mid - 400, mid + 400

    U = 12
    alpha = np.zeros(C_hi + 1, dtype=np.float64)
    for d in range(1, U + 1):
        md = mu[d]
        if md:
            for c in range(((C_lo + d - 1) // d) * d, C_hi + 1, d):
                alpha[c] -= md

    R_len = R_hi - R_lo + 1
    C_len = C_hi - C_lo + 1
    nz = [c for c in range(C_lo, C_hi + 1) if alpha[c] != 0.0]

    K = np.zeros((R_len, R_len), dtype=np.float64)
    K_abs = np.zeros((R_len, R_len), dtype=np.float64)
    for ir, r in enumerate(range(R_lo, R_hi + 1)):
        for c1 in nz:
            x = c1 * r
            if x >= n:
                break
            y = n - x
            c2_lo = max(C_lo, (y + R_hi - 1) // R_hi)
            c2_hi = min(C_hi, y // R_lo)
            if c2_lo > c2_hi:
                continue
            a1 = alpha[c1]
            for c2 in range(c2_lo, c2_hi + 1):
                if y % c2 == 0 and alpha[c2] != 0.0:
                    s = y // c2
                    if R_lo <= s <= R_hi:
                        K[ir, s - R_lo] += a1 * alpha[c2]
                        K_abs[ir, s - R_lo] += abs(a1 * alpha[c2])

    evals = np.linalg.eigvalsh(K)
    evals_abs = np.linalg.eigvalsh(K_abs)
    op_K = max(abs(evals[0]), abs(evals[-1]))
    op_K_abs = max(abs(evals_abs[0]), abs(evals_abs[-1]))
    mean_a = float(np.mean(alpha[C_lo:C_hi+1]))
    l1_a = float(np.mean(np.abs(alpha[C_lo:C_hi+1])))
    l2_a = math.sqrt(float(np.sum(alpha[C_lo:C_hi+1] ** 2)))
    print(f"p={p:6d} R={R_len} C={C_len} | mean(a)/L1={mean_a/max(l1_a,1e-9):+.3f} | ||K||_op={op_K:6.2f}, ||K_abs||_op={op_K_abs:6.2f}, ratio={op_K/max(op_K_abs,1e-9):.3f}, op/||a||_2={op_K/max(l2_a,1e-9):.3f}")
