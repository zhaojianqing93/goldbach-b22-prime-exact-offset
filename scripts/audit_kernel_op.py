import math
import numpy as np

# Spectral audit of K(r, s) = sum_{C1*r + C2*s = 2*p} alpha(C1) * alpha(C2)
# for a clean zero-mean arithmetic weight alpha(C) (both Mobius mu(C) and true c_U)
# to find out the TRUE scaling of ||K||_op relative to C and sqrt(C)!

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

def audit_K(p, R_lo, R_hi, C_lo, C_hi, mode="mu"):
    n = 2 * p
    mu, is_prime = sieve_mu(max(n, C_hi + 1))
    alpha = np.zeros(C_hi + 1, dtype=np.float64)
    if mode == "mu":
        for c in range(C_lo, C_hi + 1):
            alpha[c] = float(mu[c])
    elif mode == "cU":
        U = max(5, int(C_hi ** 0.35))
        for d in range(1, U + 1):
            md = mu[d]
            if md == 0:
                continue
            for c in range(((C_lo + d - 1) // d) * d, C_hi + 1, d):
                alpha[c] -= md
    elif mode == "rand":
        rng = np.random.default_rng(42)
        for c in range(C_lo, C_hi + 1):
            alpha[c] = 1.0 if rng.random() < 0.5 else -1.0

    R_len = R_hi - R_lo + 1
    K = np.zeros((R_len, R_len), dtype=np.float64)
    K_abs = np.zeros((R_len, R_len), dtype=np.float64)
    nz_C = [c for c in range(C_lo, C_hi + 1) if alpha[c] != 0.0]

    for ir, r in enumerate(range(R_lo, R_hi + 1)):
        for c1 in nz_C:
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

    evals, evecs = np.linalg.eigh(K)
    evals_abs = np.linalg.eigvalsh(K_abs)
    op_K = max(abs(evals[0]), abs(evals[-1]))
    op_K_abs = max(abs(evals_abs[0]), abs(evals_abs[-1]))
    frob_K = np.linalg.norm(K, 'fro')
    C_len = C_hi - C_lo + 1

    idx_top = -1 if abs(evals[-1]) >= abs(evals[0]) else 0
    v_top = evecs[:, idx_top]
    corr_const = abs(np.sum(v_top)) / math.sqrt(R_len)
    corr_par = abs(np.sum(v_top * np.array([1 if (R_lo+i)%2==0 else -1 for i in range(R_len)]))) / math.sqrt(R_len)
    fft_max = np.max(np.abs(np.fft.rfft(v_top))) / math.sqrt(R_len)

    vp = np.array([math.log(r) if is_prime[r] else 0.0 for r in range(R_lo, R_hi + 1)])
    quad_p = float(vp @ (K @ vp))

    print(f"[{mode:4s}] p={p:6d} n={n:6d} R=[{R_lo},{R_hi}]({R_len}) C=[{C_lo},{C_hi}]({C_len})")
    print(f"       ||K||_op={op_K:7.3f}, ||K_abs||_op={op_K_abs:7.3f}, op/op_abs={op_K/max(op_K_abs,1e-9):.4f}, op/sqrt(C)={op_K/math.sqrt(C_len):.3f}, ||K||_F/sqrt(R)={frob_K/math.sqrt(R_len):.3f}")
    print(f"       top evec: corr_1={corr_const:.3f}, corr_par={corr_par:.3f}, max_fft={fft_max:.3f}, quad_p/n={quad_p/n:.4f}")

for p in [10007, 25013, 60013]:
    n = 2 * p
    C_lo = int(0.6 * (n ** 0.40))
    C_hi = int(1.2 * (n ** 0.40))
    R_lo = int((n / 3) / C_hi)
    R_hi = int((2 * n / 3) / C_lo)
    if R_hi - R_lo > 1200:
        mid = (R_lo + R_hi) // 2
        R_lo, R_hi = mid - 600, mid + 600
    for m in ["mu", "cU", "rand"]:
        audit_K(p, R_lo, R_hi, C_lo, C_hi, mode=m)
