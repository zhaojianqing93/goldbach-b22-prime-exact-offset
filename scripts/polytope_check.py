import math

# Systematic polytope analysis of the 6 exponent variables in:
#   x = a1 * r * m1 = (d1 * a1') * r * (t1 * m1')
#   y = b1 * s * m2 = (d2 * b1') * s * (t2 * m2')
#   x + y = n = 2*p
#
# Let exponents (base n) be:
#   alpha1 = log_n(a1) in [1/4, 1/3] = [0.25, 0.3333]
#   rho1   = log_n(r)  > delta(alpha1) = (127/256 - alpha1) / 2 in [0.0814, 0.1230]
#   mu1    = log_n(m1) > delta(alpha1)
#   alpha1 + rho1 + mu1 = 1 (up to o(1), since x > n^(5/8) and we can also check x = n^xi with xi in [5/8, 1])
#
# Inside a1 = d1 * a1':
#   d1 <= n^(1/16) = n^0.0625  =>  a1' >= n^(alpha1 - 1/16) >= n^(3/16) = n^0.1875.
# Inside m1 = t1 * m1':
#   t1 <= n^(delta(alpha1))    =>  m1' >= n^(mu1 - delta(alpha1)) >= 1.
#
# CRITICAL QUESTION:
# Can we cover the ENTIRE polytope of (alpha1, rho1, mu1; alpha2, rho2, mu2)
# by shifted convolution / dispersion / bilinear Kloosterman methods to get o(n) (or power saving)?
#
# Let's test EVERY known shifted convolution theorem on:
#   S = sum_{u1 * v1 + u2 * v2 = n} A(u1) B(v1) C(u2) D(v2)
# where we can choose ANY grouping of the factors of x into (u1, v1) and of y into (u2, v2),
# provided that the "smooth / free" variable(s) have NO prime or mu restriction!
#
# Known Theorem 1 (Bilinear / Kloosterman / Bettin-Chandee 2018):
#   Consider sum_{m ~ M, k ~ K, l ~ L} alpha(m) beta(k) gamma(l) * 1_{m*a + k*l = n}  (here a ~ A is FREE!)
#   Wait: here ONE side has a free variable `a ~ A`, and the OTHER side is a general bilinear product `k * l`!
#   When we fix `m ~ M` and detect `k * l ≡ n (mod m)` (Wait: `m*a = n - k*l`, so `m | (n - k*l)`, i.e. `k*l ≡ n (mod m)`!),
#   THIS IS THE EXACT DISPERSION / BOMBIEIR-VINOGRADOV-FOR-BILINEAR-SEQUENCES (BFI 1986, Fouvry, Maynard, Pascadi) PROBLEM!
#
#   WAIT A SECOND!! STOP EVERYTHING!!
#   READ THAT AGAIN!!
#   In `x = a1' * (d1 * r * m1)`, `a1'` is a FREE integer in `(B1/d1, B2/d1]`!
#   NO! `a1'` is NOT just `1_{m | (n - y)}` because `m = d1 * r * m1` is LARGE (~ n^(2/3) to n^(13/16)),
#   so `a1' ~ n / m` is SMALL (~ n^(3/16) to n^(1/3))!
#   If we instead write `x = M1 * a1'` with `a1'` FREE (`a1' ~ A1`), then `y = n - M1 * a1'`,
#   so `y ≡ n (mod M1)` where `M1 ~ n / A1` is LARGE (n^(2/3) to n^(13/16))!
#   Wait: we can't detect `y ≡ n (mod M1)` for `M1 ~ n^(3/4)` using BV (which needs `M1 < n^(1/2)`),
#   UNLESS we look at the OTHER grouping:
#   Group the SMALLER factor as the modulus `q` and the LARGER factor as the smooth/free variable!
#   Wait: in `x = (d1 * t1 * r) * (a1' * m1')`, what is the MAXIMUM possible size of the FREE product `u1 = a1' * m1'`?!
#     log_n(u1) = (alpha1 - log_n d1) + (mu1 - log_n t1)
#               >= (alpha1 - 1/16) + (mu1 - delta(alpha1))
#               = alpha1 + mu1 - 1/16 - (127/256 - alpha1)/2
#               = (1 - rho1) - 1/16 - 127/512 + alpha1 / 2
#               = 353/512 + alpha1 / 2 - rho1
#   Let's evaluate this minimum for various rho1 and alpha1!

print("Minimum exponent of FREE product u1 = a1' * m1' (for xi = 1, i.e., x ~ n):")
for alpha1 in [0.25, 0.29, 0.3333]:
    delta = (127/256 - alpha1) / 2
    rho_max = 1 - alpha1 - delta
    print(f"  alpha1={alpha1:.4f}, delta={delta:.4f}, rho_max={rho_max:.4f}:")
    for rho1 in [delta + 0.01, 0.25, 0.35, 0.45, rho_max - 0.01]:
        if rho1 > rho_max:
            continue
        mu1 = 1 - alpha1 - rho1
        u1_min = (alpha1 - 1/16) + max(0.0, mu1 - delta)
        Q1_max = 1 - u1_min
        print(f"    rho1={rho1:.4f}, mu1={mu1:.4f} => free u1 >= n^{u1_min:.4f}, modulus Q1 <= n^{Q1_max:.4f}")
