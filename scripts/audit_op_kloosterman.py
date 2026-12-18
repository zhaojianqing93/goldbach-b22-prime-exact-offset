import math

# =============================================================================
# Round 28: Exact Exponent Audit of Operator Norm ||K_1 - Main_1||_op
# via Vaaler + Kloosterman Fractions (BC 2018, DFI, Smooth-h, DI spectral)
# =============================================================================

print("=== Summary of Operator Norm Exponents at rho = 0.45, 0.50, 17/33, 0.55, 0.60, 0.627 ===")
for rho in [0.45, 0.50, 17/33, 0.55, 0.60, 0.6270]:
    gamma = 1.0 - rho
    h = max(0.0, 2*rho - 1.0)
    bc_t1 = -0.15*h + 0.95*rho
    bc_t2 = 0.875*rho
    bc_op = max(bc_t1, bc_t2)
    sqrt_R = 0.5 * rho
    sqrt_C = 0.5 * gamma
    print(f"rho={rho:.4f} gamma={gamma:.4f} H=n^{h:.4f} | BC_op=n^{bc_op:.4f} (gap={bc_op-gamma:+.4f}) | sqrt(R)=n^{sqrt_R:.4f} ({'PASS' if sqrt_R<gamma else 'FAIL'}) | sqrt(C)=n^{sqrt_C:.4f}")

print("\n=== Check: What if we split rho into R1 (prime r) and C1 (a1*m1) where r is NOT treated as arbitrary? ===")
print("Wait: what if in C1*r + C2*s = 2*p we apply Bettin-Chandee to (a1', m1', b1', m2')? Already checked: Q=d*t*r > n^(20/39) when rho > 0.32.")
print("What if we use Vaaler + BC on K_1 - Main_1 (operator norm)? Covers up to rho < 17/33 = 0.5151!")
print("What remains uncovered by ALL known unconditional tools? rho in [17/33, 0.6270] = [0.5151, 0.6270]!")
