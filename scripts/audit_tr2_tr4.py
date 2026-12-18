import math
import numpy as np

# =============================================================================
# Round 17: Audit of Tr(K^2) (for R < C) and Tr(K^4) (for R >= C)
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

# Test Case A: R < C (e.g. R ~ n^0.35, C ~ n^0.65)
for p in [10007, 25013]:
    n = 2 * p
    mu, is_prime = sieve_mu(n)
    R_lo = int(0.8 * (n ** 0.35))
    R_hi = int(1.6 * (n ** 0.35))
    C_lo = int((n / 3) / R_hi)
    C_hi = int((2 * n / 3) / R_lo)
    R_len = R_hi - R_lo + 1
    K = np.zeros((R_len, R_len), dtype=np.float64)
    K_abs = np.zeros((R_len, R_len), dtype=np.float64)
    for ir, r in enumerate(range(R_lo, R_hi + 1)):
        for is_, s in enumerate(range(R_lo, R_hi + 1)):
            g = math.gcd(r, s)
            if n % g != 0:
                continue
            r0, s0, n0 = r // g, s // g, n // g
            inv_r = pow(r0, -1, s0)
            c1_0 = (n0 * inv_r) % s0
            start = C_lo + ((c1_0 - C_lo) % s0)
            val = 0.0
            val_abs = 0.0
            for c1 in range(start, C_hi + 1, s0):
                rem = n - c1 * r
                if rem <= 0:
                    break
                c2 = rem // s
                if C_lo <= c2 <= C_hi:
                    m1, m2 = mu[c1], mu[c2]
                    if m1 and m2:
                        val += m1 * m2
                        val_abs += 1.0
            K[ir, is_] = val
            K_abs[ir, is_] = val_abs
    tr2 = float(np.sum(K * K))
    tr2_abs = float(np.sum(K_abs * K_abs))
    op_K = float(np.max(np.abs(np.linalg.eigvalsh(K))))
    op_K_abs = float(np.max(np.abs(np.linalg.eigvalsh(K_abs))))
    C_len = C_hi - C_lo + 1
    print(f"[Case A: R < C] p={p}, R=[{R_lo},{R_hi}]({R_len}), C=[{C_lo},{C_hi}]({C_len}):")
    print(f"  Tr(K^2) = {tr2:.1f}, Tr(K_abs^2) = {tr2_abs:.1f}, ratio = {tr2/max(tr2_abs,1):.4f}")
    print(f"  Tr(K^2) / (R*C) = {tr2 / (R_len * C_len):.3f}, sqrt(Tr(K^2)) / C = {math.sqrt(tr2) / C_len:.4f}")
    print(f"  ||K||_op = {op_K:.2f}, ||K_abs||_op = {op_K_abs:.2f}, ||K||_op / sqrt(C) = {op_K / math.sqrt(C_len):.3f}")
