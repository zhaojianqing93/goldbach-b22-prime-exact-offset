import math

# =============================================================================
# Round 25: Exact Threshold Check for Formulation 1:
#   Expand ONLY d1, d2 <= U = n^(1/16), subtract Main^{(d1, d2)},
#   bound ||Err^{(d1, d2)}||_op via Vaaler + Kloosterman / Bettin-Chandee!
# =============================================================================

for a_exp, b_exp in [(0.25, 0.25), (0.25, 1/3), (1/3, 1/3)]:
    d1_exp = 1/16
    d2_exp = 1/16
    K1_exp = 1.0 - a_exp
    K2_exp = 1.0 - b_exp
    H_exp = 1.0 + d1_exp + d2_exp - a_exp - b_exp
    req_T_exp = 0.5 * (K1_exp + K2_exp)
    req_norm_exp = req_T_exp - 0.5 * H_exp
    diag_exp = max(0.5 * H_exp, 0.5 * K1_exp, 0.5 * K2_exp)
    print(f"a={a_exp:.3f}, b={b_exp:.3f}: K1=n^{K1_exp:.3f}, K2=n^{K2_exp:.3f}, H=n^{H_exp:.3f}")
    print(f"  Need |T|/(||a||_2||v||_2||w||_2) << n^{req_norm_exp:.4f}")
    print(f"  Diagonal lower bound max(sqrt(H),sqrt(K1),sqrt(K2)) = n^{diag_exp:.4f}")
    print(f"  ROOM ABOVE DIAGONAL = n^({req_norm_exp - diag_exp:+.4f})  (positive = feasible!)")
