import math

# Numerical check of sum_{x+y=n} physicalCoefficient(n, x, y) for n = 2*p!
# Also check the average of c_U(a) = -sum_{d|a, d<=U} mu(d) and R(n, a, k).

def sieve_mu_and_primes(N):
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

# Compute the exact sum for small n = 2*p, e.g. n = 2002 (not 2p), 2006=2*1003, 2026=2*1013 (prime!), 4006=2*2003 (prime!)
def compute_exact(n):
    mu, is_prime, primes = sieve_mu_and_primes(n)
    U = int(n ** (1/16))
    B1 = int(n ** (1/4))
    B2 = int(n ** (1/3))
    cap = U * int(n ** (111/256))
    Y = int(n ** (1/48))
    low_phys = int(n ** (5/8))
    
    # Precompute c_U(a) = -sum_{d|a, d<=U} mu(d) for B1 < a <= B2
    cU = {}
    for a in range(B1 + 1, B2 + 1):
        s = 0
        for d in range(1, min(a, U) + 1):
            if a % d == 0:
                s += mu[d]
        cU[a] = -s

    # Precompute D(n, a)
    D_map = {a: math.isqrt(cap // a) for a in range(B1 + 1, B2 + 1)}

    # For each x in (low_phys, n - low_phys), compute the simplified weight:
    # W(x) = sum_{a|x, B1<a<=B2, x/a > U} cU[a] * R(n, a, x/a)
    # where R(n, a, k) = sum_{r|k, r prime, r > D(a)} log(r) * (sum_{t | (k/r), t > D(a)} mu(t))
    # (note: in the exact problem, r is prime > U, ¬r|n, and we also have ¬s|x, ¬near, ¬selected, goodPhysical)
    
    W = [0.0] * (n + 1)
    W_abs = [0.0] * (n + 1)
    for a in range(B1 + 1, B2 + 1):
        if cU[a] == 0:
            continue
        Da = D_map[a]
        # iterate k = x / a > U, a*k <= n
        k_max = n // a
        for k in range(U + 1, k_max + 1):
            x = a * k
            if x <= low_phys or x >= n - low_phys:
                continue
            # R(n, a, k): sum over prime r | k with r > Da
            # Wait: (Lambda - trunc(Lambda, Da)) is supported on prime powers > Da,
            # while mark only takes prime r in marks(n) (r > U, r prime, ¬r|n)!
            rk_val = 0.0
            for r in primes:
                if r > k:
                    break
                if r <= Da or r <= U or n % r == 0:
                    continue
                if k % r == 0:
                    m = k // r
                    # sum_{t | m, t > Da} mu(t)
                    sm = 0
                    # divisors of m
                    for t in range(Da + 1, m + 1):
                        if m % t == 0:
                            sm += mu[t]
                    if sm != 0:
                        rk_val += math.log(r) * sm
            if rk_val != 0.0:
                W[x] += cU[a] * rk_val
                W_abs[x] += abs(cU[a] * rk_val)

    # Compute convolution sum_{x+y=n} W[x] * W[y] and sum |W[x]|*|W[y]|
    conv = sum(W[x] * W[n - x] for x in range(low_phys + 1, n - low_phys))
    conv_abs = sum(W_abs[x] * W_abs[n - x] for x in range(low_phys + 1, n - low_phys))
    sum_W = sum(W)
    sum_W_abs = sum(W_abs)
    l2_W = sum(w * w for w in W)
    print(f"n={n} (U={U}, B1={B1}, B2={B2}, cap={cap}):")
    print(f"  sum(W)={sum_W:.2f}, sum(|W|)={sum_W_abs:.2f}, L2(W)={l2_W:.2f}")
    print(f"  conv={conv:.2f} (conv/n={conv/n:.4f}), conv_abs={conv_abs:.2f} (conv_abs/n={conv_abs/n:.4f})")

for p in [503, 1013, 2003]:
    compute_exact(2 * p)
