import math

# =============================================================================
# Round 26: Exact Check of Bettin-Chandee (2018) Theorem 1 on Formulation 1!
# =============================================================================
# In Formulation 1, for fixed d1, d2 <= U = n^(1/16):
#   M = d1 * K1 ~ d1 * n / A
#   N = d2 * K2 ~ d2 * n / B
#   H_0 ~ (d1 * d2 * n) / (A * B)
#   theta = n (so theta * H_0 / (M * N) ~ 1 !)
#
#   ||alpha||_2 * ||beta||_2 * ||gamma||_2
#     = (1 / sqrt(H_0)) * sqrt(K1) * sqrt(K2)
#     = sqrt(n / (d1 * d2))
#   Target |T(d1, d2)| << n / (d1 * d2 * (log n)^C)
#   So normalized target = |T| / (||a||_2 ||b||_2 ||c||_2) << sqrt(n / (d1 * d2)).

for (a, b, u1, u2) in [
    (0.25, 0.25, 0.0, 0.0),
    (0.25, 0.25, 1/16, 1/16),
    (0.25, 1/3, 1/16, 1/16),
    (1/3, 1/3, 1/16, 1/16),
]:
    m = 1.0 + u1 - a
    k = 1.0 + u2 - b
    h = 1.0 + u1 + u2 - a - b
    target = 0.5 * (1.0 - u1 - u2)
    diag = 0.5 * max(h, m, k)
    # Also check: in Formulation 1, we actually have alpha_h = smooth Fourier coeff (NOT arbitrary!)
    # Wait: if alpha_h is smooth, we can even sum over h first or use Bettin-Chandee on (h, k1, k2)!
    print(f"a={a:.3f} b={b:.3f} u=({u1:.4f},{u2:.4f}) | h={h:.4f} m={m:.4f} k={k:.4f} | target={target:.4f} | diag={diag:.4f} | margin={target-diag:+.4f}")
