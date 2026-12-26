#!/usr/bin/env python3
"""Lemma E with the Cycle 18 definitions (finite orbit sum, finite-period factor), checked in EXACT rational arithmetic.
Chain on Z/3^a: x -> x/2 or (3x+1)/2, probability 1/2 each. pi_a stationary (solved exactly, Fractions).
Cycle 18 statement:  2(1-2^-L) m_a = m_{a-1}(1+sigma_a),  L = 2*3^(a-1),  m_a = pi_a(-1),
sigma_a = sum_{j=2}^{P-1} 4^-j h_{a-1}(z_j),  P = 3^(a-1),  z_j = T^j(-1), T y = 4y+1,  h = pi/pi(-1).
Also reports the 'infinite periodic sum' reading used by the earlier float replay (it differs by the factor 1/(1-4^-P))."""
import json
from fractions import Fraction as F
def stationary(a):
    N = 3**a; h = pow(2, -1, N)
    # solve pi = pi M  <=>  pi(y) = 1/2 sum_{x: t1(x)=y} pi(x) + 1/2 sum_{x: t2(x)=y} pi(x); fix pi(N-1)=1 then normalise
    A = [[F(0)]*N for _ in range(N)]
    for x in range(N):
        A[(x*h) % N][x] += F(1,2); A[((3*x+1)*h) % N][x] += F(1,2)
    for i in range(N): A[i][i] -= 1
    # unknown pi; replace last equation by pi(N-1)=1
    A[N-1] = [F(0)]*N; A[N-1][N-1] = F(1); b = [F(0)]*N; b[N-1] = F(1)
    M = [A[i]+[b[i]] for i in range(N)]
    for c in range(N):
        p = next(r for r in range(c, N) if M[r][c] != 0); M[c], M[p] = M[p], M[c]
        iv = 1/M[c][c]; M[c] = [v*iv for v in M[c]]
        for r in range(N):
            if r != c and M[r][c] != 0:
                f = M[r][c]; M[r] = [u - f*v for u, v in zip(M[r], M[c])]
    w = [M[i][N] for i in range(N)]; s = sum(w)
    return [v/s for v in w]
out = {}
pis = {a: stationary(a) for a in range(1, 5)}
for a in range(2, 5):
    N = 3**(a-1); L = 2*N; m = pis[a][3**a-1]; mp = pis[a-1][N-1]
    hp = [v/mp for v in pis[a-1]]; z = N-1; sg_fin = F(0)
    for j in range(N):
        if j >= 2: sg_fin += F(1, 4**j)*hp[z]
        z = (4*z+1) % N
    sg_inf = sg_fin/(1 - F(1, 4**N))
    lhs = 2*(1 - F(1, 2**L))*m
    r_fin = lhs - mp*(1+sg_fin); r_inf = lhs - mp*(1+sg_inf)
    out[a] = dict(L=L, P=N, finite_sum_residual=str(r_fin), exact_zero_finite=(r_fin == 0),
                  infinite_sum_residual_float=float(r_inf), uncorrected_finite_residual_float=float(2*m - mp*(1+sg_fin)))
    print(a, out[a])
json.dump(out, open("lemmaE_check.json", "w"), indent=1)
