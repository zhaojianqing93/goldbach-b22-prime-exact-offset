import math
import numpy as np

# Numerical spectral audit of the kernel K(r, s) for x + y = 2*p!
# K(r, s) = sum_{C1 * r + C2 * s = 2*p} alpha(C1) * alpha(C2)
# where:
#   alpha(C) = sum_{a | C, B1 < a <= B2} c_U(a) * c_D(a; C / a)
#   c_U(a)   = -sum_{d | a, d <= U} mu(d)
#   c_D(m)   = -sum_{t | m, t <= D} mu(t)
# We want to see: DOES K(r, s) have a large eigenvalue (~ C = n^0.40) or is ||K||_op ~ sqrt(C) = n^0.20?!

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

def test_kernel(p_target, R_lo_frac=0.52, R_hi_frac=0.62):
    n = 2 * p_target
    mu, is_prime = sieve_mu(n)
    U = max(2, int(n ** (1/16)))
    B1 = max(2, int(n ** (1/4)))
    B2 = max(B1 + 1, int(n ** (1/3)))
    # Use slightly larger U, D so c_U and c_D genuinely oscillate at moderate n
    U = max(U, 5)
    D = max(5, int(n ** 0.11))

    # Compute c_U(a) for a in (B1, B2]
    cU = {}
    for a in range(B1 + 1, B2 + 1):
        s = 0
        for d in range(1, min(U, a) + 1):
            if a % d == 0:
                s += mu[d]
        cU[a] = -s

    # Compute c_D(m) for m <= n // B1
    M_max = n // B1
    cD = [0] * (M_max + 1)
    for t in range(1, min(D, M_max) + 1):
        mt = mu[t]
        if mt == 0:
            continue
        for m in range(t, M_max + 1, t):
            cD[m] -= mt

    # Compute alpha(C) for C <= n // (n^R_lo_frac)
    R_lo = max(D + 1, int(n ** R_lo_frac))
    R_hi = min(n // (B1 * 2), int(n ** R_hi_frac))
    C_max = n // R_lo
    alpha = [0.0] * (C_max + 1)
    for a in range(B1 + 1, B2 + 1):
        ca = cU[a]
        if ca == 0:
            continue
        for m in range(D + 1, C_max // a + 1):
            cm = cD[m]
            if cm != 0:
                alpha[a * m] += ca * cm

    # Build matrix K(r, s) for r, s in [R_lo, R_hi]
    R_len = R_hi - R_lo + 1
    K = np.zeros((R_len, R_len), dtype=np.float64)
    # Also build K_abs with |alpha|
    K_abs = np.zeros((R_len, R_len), dtype=np.float64)

    nonzero_C = [C for C in range(1, C_max + 1) if alpha[C] != 0]
    for idx_r, r in enumerate(range(R_lo, R_hi + 1)):
        for C1 in nonzero_C:
            x = C1 * r
            if x >= n:
                break
            y = n - x
            a1 = alpha[C1]
            # Find C2 | y such that s = y / C2 in [R_lo, R_hi]
            # C2 = y / s in [y / R_hi, y / R_lo]
            c2_lo = max(1, (y + R_hi - 1) // R_hi)
            c2_hi = min(C_max, y // R_lo)
            for C2 in range(c2_lo, c2_hi + 1):
                if y % C2 == 0 and alpha[C2] != 0:
                    s = y // C2
                    if R_lo <= s <= R_hi:
                        K[idx_r, s - R_lo] += a1 * alpha[C2]
                        K_abs[idx_r, s - R_lo] += abs(a1 * alpha[C2])

    # Compute top singular values / eigenvalues of K and K_abs
    # K is symmetric!
    evals = np.linalg.eigvalsh(K)
    evals_abs = np.linalg.eigvalsh(K_abs)
    op_K = max(abs(evals[0]), abs(evals[-1]))
    op_K_abs = max(abs(evals_abs[0]), abs(evals_abs[-1]))
    frob_K = np.linalg.norm(K, 'fro')
    row_sum_abs = np.max(np.sum(K_abs, axis=1))
    mean_row_abs = np.mean(np.sum(K_abs, axis=1))

    # Prime vector v_p(r) = log(r) if r prime else 0
    v_p = np.array([math.log(r) if is_prime[r] else 0.0 for r in range(R_lo, R_hi + 1)])
    quad_p = float(v_p @ (K @ v_p))
    quad_p_abs = float(v_p @ (K_abs @ v_p))
    norm_vp2 = float(v_p @ v_p)

    print(f"n={n} (p={p_target}), U={U}, D={D}, B1={B1}, B2={B2}, R=[{R_lo},{R_hi}] (len={R_len}), C_max={C_max}, |nz C|={len(nonzero_C)}")
    print(f"  ||K||_op = {op_K:.3f}, ||K_abs||_op = {op_K_abs:.3f}, ratio = {op_K / max(op_K_abs, 1e-9):.4f}")
    print(f"  top 5 |evals(K)|: {sorted([abs(e) for e in evals], reverse=True)[:5]}")
    print(f"  ||K||_F = {frob_K:.3f}, mean_row_abs = {mean_row_abs:.3f}, max_row_abs = {row_sum_abs:.3f}")
    print(f"  v_p^T K v_p = {quad_p:.2f} (per n: {quad_p/n:.4f}), v_p^T K_abs v_p = {quad_p_abs:.2f} (per n: {quad_p_abs/n:.4f})")
    print(f"  ||K||_op * ||v_p||_2^2 / n = {op_K * norm_vp2 / n:.4f}")

for p_t in [2003, 5003, 10007]:
    test_kernel(p_t)
