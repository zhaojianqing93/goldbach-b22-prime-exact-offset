import math

# Simulate the SIGNED convolution sum_{x+y=n} f(x) f(y) with genuine U >= 5, D >= 5
# so that c_U(a) = -sum_{d|a, d<=U} mu(d) and c_D(m) = -sum_{t|m, t<=D} mu(t) actually oscillate!

def sieve(N):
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
    return mu, is_prime, primes

def compute_c(N, U, mu):
    # c[a] = -sum_{d|a, d<=U} mu(d)
    c = [0] * (N + 1)
    for d in range(1, min(U, N) + 1):
        md = mu[d]
        if md == 0:
            continue
        for a in range(d, N + 1, d):
            c[a] -= md
    return c

def test_case(n, U, B1, B2, D):
    mu, is_prime, primes = sieve(n)
    cU = compute_c(B2, U, mu)
    cD = compute_c(n, D, mu)
    # Compute R(k) = sum_{r | k, r prime > D} log(r) * cD[k // r]
    R = [0.0] * (n + 1)
    for r in primes:
        if r <= D:
            continue
        lr = math.log(r)
        for m in range(1, n // r + 1):
            if cD[m] != 0:
                R[r * m] += lr * cD[m]
    # Compute f(x) = sum_{B1 < a <= B2, a | x} cU[a] * R[x // a]
    f = [0.0] * (n + 1)
    for a in range(B1 + 1, B2 + 1):
        ca = cU[a]
        if ca == 0:
            continue
        for k in range(1, n // a + 1):
            if R[k] != 0.0:
                f[a * k] += ca * R[k]
    conv = 0.0
    conv_abs = 0.0
    l1 = sum(abs(v) for v in f)
    l2 = sum(v * v for v in f)
    s_f = sum(f)
    for x in range(1, n):
        y = n - x
        conv += f[x] * f[y]
        conv_abs += abs(f[x] * f[y])
    print(f"n={n} (U={U}, B1={B1}, B2={B2}, D={D}):")
    print(f"  sum(f)/n={s_f/n:.4f}, L1/n={l1/n:.4f}, L2/(n*log n)={l2/(n*math.log(n)):.4f}")
    print(f"  conv/n={conv/n:.4f}, conv_abs/n={conv_abs/n:.4f}, ratio |conv|/conv_abs={abs(conv)/max(1e-9,conv_abs):.4f}")

# Test n = 2*p for several primes p
for p, U, B1, B2, D in [
    (5003, 5, 10, 22, 6),
    (10007, 6, 12, 27, 7),
    (20011, 7, 15, 34, 9),
    (50021, 9, 18, 46, 11),
]:
    test_case(2 * p, U, B1, B2, D)
