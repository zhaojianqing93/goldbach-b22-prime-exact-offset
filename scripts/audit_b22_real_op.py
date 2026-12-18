import math
import numpy as np

# =============================================================================
# Round 19: Analyze whether Tr(K^4) non-degenerate 4-cycles can be bounded
# below C^4 / (log n)^12, AND test true B22 weight alpha(C) = c_U * c_D!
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

# 1. Test true B22-like weight alpha(C) = sum_{a|C, a in (B1,B2]} c_U(a) * c_D(C/a)
#    with centered mean vs raw mean, at increasing p!
for p in [15013, 40009, 100003]:
    n = 2 * p
    mu, is_prime = sieve_mu(n)
    # Pick a clean dyadic box: C ~ n^0.40, R ~ n^0.60
    C_lo = int(0.6 * (n ** 0.40))
    C_hi = int(1.2 * (n ** 0.40))
    R_lo = int((n / 3) / C_hi)
    R_hi = int((2 * n / 3) / C_lo)
    if R_hi - R_lo > 900:
        mid = (R_lo + R_hi) // 2
        R_lo, R_hi = mid - 450, mid + 450

    # Build a multiplicative-convolution weight alpha(C) = (c_U * c_D)(C)
    # with a ~ C^0.65, m ~ C^0.35, U ~ a^0.35, D ~ m^0.45
    B1 = max(2, int(C_lo ** 0.55))
    B2 = max(B1 + 2, int(C_hi ** 0.75))
    U = max(3, int(B1 ** 0.5))
    D = max(3, int((C_hi // B1) ** 0.4))

    cU = [0] * (B2 + 1)
    for d in range(1, min(U, B2) + 1):
        md = mu[d]
        if md:
            for a in range(d, B2 + 1, d):
                cU[a] -= md
    M_max = C_hi // B1 + 1
    cD = [0] * (M_max + 1)
    for t in range(1, min(D, M_max) + 1):
        mt = mu[t]
        if mt:
            for m in range(t, M_max + 1, t):
                cD[m] -= mt

    alpha = np.zeros(C_hi + 1, dtype=np.float64)
    for a in range(B1 + 1, B2 + 1):
        ca = cU[a]
        if ca == 0:
            continue
        m_lo = max(1, (C_lo + a - 1) // a)
        m_hi = min(M_max, C_hi // a)
        for m in range(m_lo, m_hi + 1):
            cm = cD[m]
            if cm:
                alpha[a * m] += ca * cm

    # Also test mean-subtracted alpha (to isolate zero-mean behavior)
    nz = [c for c in range(C_lo, C_hi + 1) if alpha[c] != 0]
    mean_a = np.mean(alpha[C_lo:C_hi+1])
    l1_a = np.sum(np.abs(alpha[C_lo:C_hi+1]))
    l2_a = math.sqrt(np.sum(alpha[C_lo:C_hi+1] ** 2))

    R_len = R_hi - R_lo + 1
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
                if y % c2 == 0 and alpha[c2] != 0:
                    s = y // c2
                    if R_lo <= s <= R_hi:
                        K[ir, s - R_lo] += a1 * alpha[c2]
                        K_abs[ir, s - R_lo] += abs(a1 * alpha[c2])

    op_K = float(np.max(np.abs(np.linalg.eigvalsh(K))))
    op_K_abs = float(np.max(np.abs(np.linalg.eigvalsh(K_abs))))
    print(f"p={p:6d} C=[{C_lo},{C_hi}] B=[{B1},{B2}] U={U} D={D} | sum(a)/L1={np.sum(alpha[C_lo:C_hi+1])/max(l1_a,1):.3f}")
    print(f"  ||K||_op={op_K:7.2f}, ||K_abs||_op={op_K_abs:7.2f}, ratio={op_K/max(op_K_abs,1e-9):.4f}, ||K||_op / ||a||_2={op_K/max(l2_a,1e-9):.3f}")
