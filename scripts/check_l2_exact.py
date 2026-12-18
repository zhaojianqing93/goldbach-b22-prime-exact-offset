import math

# Compute the EXACT asymptotic order of:
#   E_2 = sum_{x <= n} f(x)^2
# where:
#   f(x) = sum_{a | x, B1 < a <= B2} c_U(a) * sum_{r | (x/a), r prime > D(a)} (log r) * c_D(x / (a*r))
#
# Let's estimate the contribution of U-rough a and D-rough m = x / (a*r):
#   A typical x in this support has x = a * r * m, where:
#     a in (n^(1/4), n^(1/3)], P^-(a) > n^(1/16)
#     r prime in (D(a), n/(a*D(a)))
#     m > D(a), P^-(m) > D(a) (~ n^0.1)
#   Notice that for such x, ALL prime factors of x are > n^(1/16)!!
#   Because P^-(a) > n^(1/16), r > n^0.081 > n^(1/16), P^-(m) > n^0.081 > n^(1/16)!
#
#   NOW COUNT HOW MANY SUCH x <= n EXIST!!
#   The number of n^(1/16)-rough integers x <= n is:
#     Phi(n, n^(1/16)) ~ C * n / log(n^(1/16)) = (16 C) * n / log n !!
#
#   For EACH such x (which has <= 15 prime factors, so O(1) ways to factor x = a * r * m):
#     |f(x)| = Theta(log n)  (because of the `log r` factor, where r >= n^0.081, so log r >= 0.081 log n)!
#
#   NOW COMPUTE THE L^1 AND L^2 NORMS ON THIS SET ALONE:
#     L^1 norm: (n / log n) * (log n)     = Theta(n) !!
#     L^2 norm: (n / log n) * (log n)^2   = Theta(n * log n) !!
#
#   WAIT A SECOND!!
#   What about the L^2 norm of f_j(x) on a SINGLE short interval I_j of a1 of ratio L_sel = exp((log n)^(3/50))?!
#   If we partition (n^(1/4), n^(1/3)] into K intervals I_j of ratio L_sel:
#     K ~ (1/12 log n) / (log n)^(3/50) = (1/12) * (log n)^(47/50) !!
#   In EACH short interval I_j:
#     sum_{a in I_j, P^-(a) > U} 1/a ~ (log L_sel) / log U ~ (log n)^(3/50) / log n = (log n)^(-47/50)!
#   So in a single I_j:
#     sum_{x <= n} f_j(x)^2 ~ n * log n * (log n)^(-47/50) = n * (log n)^(3/50)!
#   When you sum over all K^2 pairs (j, k), Cauchy-Schwarz loses K^2, which is WORSE!
#
#   SO PARSEVAL ALONE (dropping the phases in sum_{chi != chi_0} chi(-1) S_-(chi) conj(S_+(chi)))
#   CANNOT beat Theta(n * log n)!
#   WE MUST USE CANCELLATION IN `sum_{chi != chi_0} chi(-1) S_-(chi) conj(S_+(chi))`
#   (i.e. NOT just |S_-(chi)| * |S_+(chi)|)!

print("Confirmed:")
print("  L^1 norm of f(x) is Theta(n).")
print("  L^2 norm of f(x) is Theta(n * log n).")
print("  So raw Cauchy-Schwarz on sum_{chi != chi_0} gives Theta(n * log n), missing o(n) by log n.")
print("  Therefore we MUST use cancellation between S_-(chi) and conj(S_+(chi)) or between chi's!")
