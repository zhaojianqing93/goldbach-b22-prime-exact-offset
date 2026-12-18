import math
import numpy as np

# =============================================================================
# Round 21: Decompose Tr(K^4) and check what drives nondeg_4cyc << C^4!
# Compare:
#   1) alpha(C) = 1 (constant positive)
#   2) alpha(C) = mu(C) (zero-mean arithmetic)
#   3) alpha(C) = centered 1_sqfree (mean 0, small-modulus bias)
#   4) alpha(C) = alternating (-1)^c (mean 0, HUGE q=2 bias)
#   5) alpha(C) = random +-1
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

N_max = 100000
mu, _ = sieve_mu(N_max)

def test_weights(p):
    n = 2 * p
    C_lo = int(0.7 * (n ** 0.40))
    C_hi = int(1.4 * (n ** 0.40))
    R_lo = max(2, int((n / 3) / C_hi))
    R_hi = int((2 * n / 3) / C_lo)
    R_len = R_hi - R_lo + 1
    C_len = C_hi - C_lo + 1

    weights = {}
    w1 = np.ones(C_hi + 1)
    weights["const_1"] = w1

    w2 = np.zeros(C_hi + 1)
    sqf = [abs(mu[c]) for c in range(C_lo, C_hi + 1)]
    m_sqf = sum(sqf) / len(sqf)
    for c in range(C_lo, C_hi + 1):
        w2[c] = abs(mu[c]) - m_sqf
    weights["cent_sqf"] = w2

    w3 = np.zeros(C_hi + 1)
    for c in range(C_lo, C_hi + 1):
        w3[c] = float(mu[c])
    weights["mu"] = w3

    w4 = np.zeros(C_hi + 1)
    for c in range(C_lo, C_hi + 1):
        w4[c] = 1.0 if (c % 2 == 0) else -1.0
    weights["alt_mod2"] = w4

    rng = np.random.default_rng(42)
    w5 = np.zeros(C_hi + 1)
    for c in range(C_lo, C_hi + 1):
        w5[c] = 1.0 if rng.random() < 0.5 else -1.0
    weights["rand_pm1"] = w5

    print(f"\n=== p={p}, n={n}, R=[{R_lo},{R_hi}]({R_len}), C=[{C_lo},{C_hi}]({C_len}), R*C^2={R_len*C_len**2}, C^4={C_len**4} ===")
    for name, w in weights.items():
        K = np.zeros((R_len, R_len), dtype=np.float64)
        nz = [c for c in range(C_lo, C_hi + 1) if w[c] != 0.0]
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
                a1 = w[c1]
                for c2 in range(c2_lo, c2_hi + 1):
                    if y % c2 == 0 and w[c2] != 0.0:
                        s = y // c2
                        if R_lo <= s <= R_hi:
                            K[ir, s - R_lo] += a1 * w[c2]
        evals = np.linalg.eigvalsh(K)
        op = max(abs(evals[0]), abs(evals[-1]))
        K2 = K @ K
        tr4 = float(np.sum(K2 * K2))
        row_sq = np.sum(K * K, axis=1)
        deg = 2 * float(np.sum(row_sq * row_sq)) - float(np.sum(K ** 4))
        nondeg = tr4 - deg
        print(f"  [{name:8s}] op={op:6.2f} (op/C={op/C_len:.3f}, op/sqrtC={op/math.sqrt(C_len):.2f}) | Tr4={tr4:10.1f} deg={deg:9.1f} nondeg={nondeg:10.1f} | nondeg/C^4={nondeg/(C_len**4):.5f}")

for p in [5003, 15013]:
    test_weights(p)
