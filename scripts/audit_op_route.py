import math

print("=== Region 1: Tr(K^2) (rho < 1/2, i.e., gamma > 1/2) ===")
for alpha in [0.25, 0.29, 1/3]:
    delta = (127/256 - alpha) / 2
    max_dt = 1/16 + delta
    rho_q1q2 = 0.5 - max_dt
    print(f"alpha={alpha:.4f}, delta={delta:.4f}, max(d*t)={max_dt:.4f}: Q1*Q2 < n holds for rho < {rho_q1q2:.4f}")

print("\n=== Region 2: Check Tr(K^4) (rho in [0.30, 0.627]) ===")
for alpha in [0.25, 0.29, 1/3]:
    delta = (127/256 - alpha) / 2
    rho_max = 1.0 - alpha - delta
    gamma_min = alpha + delta
    deg_saving = (2 * gamma_min - rho_max) / 4
    print(f"alpha={alpha:.4f}: rho_max={rho_max:.4f}, gamma_min={gamma_min:.4f}, deg_4cyc power saving = n^({-deg_saving:.4f})")
