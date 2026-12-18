import math
import numpy as np

# =============================================================================
# Round 20: Exact analysis of 4-cycle determinant and ||K||_op / C scaling
# =============================================================================
#
# In Tr(K^4) = sum_{r1, r2, s1, s2} K(r1,s1) K(r1,s2) K(r2,s1) K(r2,s2):
#   C1 r1 + C2 s1 = n
#   C3 r1 + C4 s2 = n
#   C5 r2 + C6 s1 = n
#   C7 r2 + C8 s2 = n
#
# Let's check for K_abs (all-positive) vs K (zero-mean) what Tr(K^4) looks like
# split into:
#   1) degenerate (r1=r2 or s1=s2)
#   2) non-deg with det = C1*C4*C6*C7 - C2*C3*C5*C8 == 0
#   3) non-deg with det != 0
#
# AND let's check the EXACT size of the det == 0 locus!
# Wait: if r1 != r2 and s1 != s2, and det == 0:
#   From (1)-(3): C1 r1 - C5 r2 = (C6 - C2) s1
#   Better: look at the 4x4 matrix of (r1, s1, r2, s2):
#     [C1 C2  0  0]
#     [C3  0  0 C4]
#     [ 0 C6 C5  0]
#     [ 0  0 C7 C8]
#   Its determinant is C1*C4*C6*C7 - C2*C3*C5*C8.
#   If det == 0 AND there is a solution (r1, s1, r2, s2), let's see what
#   sub-families contribute!
#   Notice: if C1=C3=C5=C7 and C2=C4=C6=C8, then r1=r2 and s1=s2 (degenerate).
#   What if C1/C2 = C5/C6 and C3/C4 = C7/C8, AND ...?
#   If C1=C5, C2=C6, then C1(r1-r2) = 0 => r1=r2 (degenerate)!
#   Wait: if C1*r1 + C2*s1 = n and C5*r2 + C6*s1 = n, with r1 != r2, s1 != s2:
#   Can det == 0 happen with r1 != r2 and s1 != s2?
#   YES! E.g. C1=C2=C3=C4=C5=C6=C7=C8? No, then s1=s2 and r1=r2.
#   What about C1=C4=C6=C7? No, take C1=a, C2=b, C3=a, C4=b => s1=s2 (deg).
#   Take (C1, C2) = (a, b), (C3, C4) = (c, d), (C5, C6) = (a*t, b*t)?
#   If (C5, C6) = (c1, c2) with C1/C2 != C5/C6, let's enumerate numerically!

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

# Check the rank-1 / top-eigenvalue behavior of K_abs vs K as C grows (without truncating R)!
N_max = 120000
mu, _ = sieve_mu(N_max)

print("=== Full-R scaling test: ||K||_op vs ||K_abs||_op vs C vs sqrt(C) ===")
for p in [2003, 5003, 10007, 20011, 40009]:
    n = 2 * p
    # Use C ~ n^0.40, R ~ n^0.60, FULL R window (no truncation!)
    # To keep matrix size manageable, use x in [n/3, 2n/3] and C in [0.8*n^0.4, 1.6*n^0.4]
    C_lo = int(0.8 * (n ** 0.40))
    C_hi = int(1.6 * (n ** 0.40))
    R_lo = max(2, int((n / 3) / C_hi))
    R_hi = int((2 * n / 3) / C_lo)
    R_len = R_hi - R_lo + 1
    C_len = C_hi - C_lo + 1
    if R_len > 2500:
        # Instead of eigvalsh, use power iteration (20 steps) on sparse matrix!
        pass

    # Build sparse edge list: for each r in [R_lo, R_hi], c1 in [C_lo, C_hi]
    # Use alpha = mu(c)
    nz_C = [c for c in range(C_lo, C_hi + 1) if mu[c] != 0]
    # Build adjacency dict for fast matvec
    rows_K = [[] for _ in range(R_len)]
    rows_A = [[] for _ in range(R_len)]
    nnz = 0
    for ir, r in enumerate(range(R_lo, R_hi + 1)):
        dK = {}
        dA = {}
        for c1 in nz_C:
            x = c1 * r
            if x >= n:
                break
            y = n - x
            c2_lo = max(C_lo, (y + R_hi - 1) // R_hi)
            c2_hi = min(C_hi, y // R_lo)
            if c2_lo > c2_hi:
                continue
            m1 = mu[c1]
            for c2 in range(c2_lo, c2_hi + 1):
                if y % c2 == 0 and mu[c2] != 0:
                    s = y // c2
                    if R_lo <= s <= R_hi:
                        is_ = s - R_lo
                        dK[is_] = dK.get(is_, 0.0) + m1 * mu[c2]
                        dA[is_] = dA.get(is_, 0.0) + 1.0
        rows_K[ir] = list(dK.items())
        rows_A[ir] = list(dA.items())
        nnz += len(dA)

    def power_op(rows, iters=30):
        rng = np.random.default_rng(7)
        v = rng.standard_normal(R_len)
        v /= np.linalg.norm(v)
        for _ in range(iters):
            w = np.zeros(R_len)
            for i, row in enumerate(rows):
                s = 0.0
                for j, val in row:
                    s += val * v[j]
                w[i] = s
            nrm = np.linalg.norm(w)
            if nrm == 0:
                return 0.0
            v = w / nrm
        # Rayleigh quotient of K^2
        w = np.zeros(R_len)
        for i, row in enumerate(rows):
            s = 0.0
            for j, val in row:
                s += val * v[j]
            w[i] = s
        return float(np.linalg.norm(w))

    op_K = power_op(rows_K)
    op_A = power_op(rows_A)
    # Also compute Tr(K^2) and exact deg_4cyc
    tr2 = sum(val * val for row in rows_K for _, val in row)
    deg_r = sum((sum(val * val for _, val in row)) ** 2 for row in rows_K)
    print(f"p={p:5d} R={R_len:4d} C={C_len:3d} nnz={nnz:6d} | op_K={op_K:6.2f} op_A={op_A:6.2f} | op_K/op_A={op_K/max(op_A,1e-9):.3f} | op_K/C={op_K/C_len:.4f} | op_K/sqrt(C)={op_K/math.sqrt(C_len):.3f}")
