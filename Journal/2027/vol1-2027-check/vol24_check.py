#!/usr/bin/env python3
"""Independent float64 re-computation for Imaginary Origin Vol. 24 (2 January 2027).

Builds the stationary law pi_a of the shortened Collatz chain on Z/3^a directly
(power iteration on x -> x/2, x -> (3x+1)/2, each with probability 1/2), WITHOUT using the
level recursion of the C3 notes, and checks the statements the issue quotes.
Evidence class of everything printed: independent computational replay, float64. Not Lean-checked; not a reciprocal proof audit.
Usage: python3 vol24_check.py [maxlevel=11]   -> writes vol24_check.json next to the script.
"""
import json, sys
from pathlib import Path
import numpy as np

AMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 11

def stationary(a, tol=1e-16):
    N = 3**a; h = pow(2, -1, N); x = np.arange(N)
    t1 = (x*h) % N; t2 = ((3*x+1)*h) % N
    p = np.full(N, 1.0/N)
    for it in range(4000):
        q = np.zeros(N); np.add.at(q, t1, p/2); np.add.at(q, t2, p/2)
        if np.abs(q-p).max() < tol: p = q; break
        p = q
    return p/p.sum()

P = {a: stationary(a) for a in range(1, AMAX+1)}
out = {"levels": {}, "checks": {}}
Np_ = lambda a: 3**a
for a in range(1, AMAX+1):
    N = 3**a; p = P[a]; m = float(p[N-1]); h = p/m
    srt = np.argsort(h); cx = int(srt[-2]); c = float(h[cx])
    row = dict(a=a, m=m, Q=2**a*m, argmax_is_minus1=bool(srt[-1] == N-1), c=c, cx=cx)
    if a >= 2:
        pp = P[a-1]; Nn = 3**(a-1); par = np.arange(N) % Nn
        delta = p - pp[par]/3
        row["pushforward_err"] = float(np.abs(p.reshape(3, -1).sum(0) - pp).max())
        row["D"] = float(N*(delta**2).sum())
        mask = pp[par] > 0
        row["E"] = float(3*(delta[mask]**2/pp[par][mask]).sum())
        KL = lambda q: float((q[q > 0]*np.log(len(q)*q[q > 0])).sum())
        row["dKL"] = KL(p) - KL(pp)
    if a >= 3:
        pq = P[a-2]; Nq = 3**(a-2); parq = np.arange(Nn) % Nq
        dprev = pp - pq[parq]/3
        s = np.empty(Nn); y = 0
        for j in range(Nn): s[j] = dprev[y]; y = (4*y+1) % Nn
        Dm = float(Nn*(dprev**2).sum())
        row["D_ratio"] = row["D"]/Dm
        # spectral form  D_a/D_{a-1} = 15 * sum_l mu_l/(17-8cos th_l),  mu = normalised power spectrum of s
        S = np.fft.fft(s); pw = np.abs(S)**2; mu = pw/pw.sum(); th = 2*np.pi*np.arange(Nn)/Nn
        row["spec_ratio"] = float(15*(mu/(17-8*np.cos(th))).sum())
        # lag identity  D_a/D_{a-1} = 1 + 2 sum_{k>=1} 4^-k r_k  with periodic autocorrelations r_k
        ac = np.fft.ifft(pw).real; r = ac/ac[0]
        row["lag_ratio"] = float(1 + 2*sum(4.0**(-k)*r[k % Nn] for k in range(1, 60)))
        row["r1"] = float(r[1]); row["r2"] = float(r[2])
        # Lemma E (no-wrap form):  2 m_a = m_{a-1}(1+sigma_a),  sigma_a = sum_{j>=2} 4^-j h_{a-1}(z_j)
        # (the notes carry a finite-orbit factor (1-2^-L); it is below the float64 noise from level 4 on and is not examined here)
        hp = pp/pp[Nn-1]; z = Nn-1; sg = 0.0
        for j in range(0, 80):
            if j >= 2: sg += 4.0**(-j)*hp[z]
            z = (4*z+1) % Nn
        row["sigma"] = sg
        # Exact form in the notes (Cycle 18):  2(1-2^-L_a) m_a = m_{a-1}(1+sigma_a).
        # The definitions of L_a and of sigma_a (finite or infinite sum) could not be read when this was written.
        # Residual with the correction DROPPED (this is NOT an exact verification of the identity):
        row["lemmaE_residual"] = float(2*m - pp[Nn-1]*(1+sg))
        # Residual with the correction INCLUDED under the assumption L_a = 2*3^(a-1), sigma_a an infinite sum:
        row["lemmaE_residual_with_correction_L2P"] = float(2*(1-2.0**(-2*Nn))*m - pp[Nn-1]*(1+sg))
    out["levels"][a] = row

# level recursion  pi_a(x) = ( pi_a(2x) + r(x) )/2,  r(x) = pi_{a-1}(g x) if x = 2 mod 3 else 0,  g x = (2x-1)/3
rec = {}
for a in range(2, AMAX+1):
    N = 3**a; x = np.arange(N); p = P[a]; pp = P[a-1]
    r = np.zeros(N); sel = (x % 3 == 2)
    r[sel] = pp[(((2*x[sel]-1)//3) % 3**(a-1))]
    rec[a] = float(np.abs(p - (p[(2*x) % N] + r)/2).max())
out["checks"]["level_recursion_max_err"] = rec

# which maximisers are rung classes x_s = -1 + 3^s / 2^(s+1)  (mod 3^a)?
rung = {}
for a in range(3, AMAX+1):
    N = 3**a; i2 = pow(2, -1, N); cx = out["levels"][a]["cx"]; hit = None
    for s in range(1, a+1):
        if (-1 + pow(3, s)*pow(i2, s+1, N)) % N == cx: hit = s
    rung[a] = hit
out["checks"]["maximiser_rung_s"] = rung

# Lemma W:  T^m x_s - z_m = 4^m 3^s / 2^(s+1)   (T y = 4y+1, z_m = T^m(-1)), in Z/3^14
n = 14; M = 3**n; i2 = pow(2, -1, M); ok = True
for s in range(1, 8):
    xx = (-1 + pow(3, s)*pow(i2, s+1, M)) % M; zz = (-1) % M
    for m in range(0, 40):
        ok &= ((xx-zz) % M == (pow(4, m, M)*pow(3, s)*pow(i2, s+1, M)) % M)
        xx = (4*xx+1) % M; zz = (4*zz+1) % M
out["checks"]["lemma_W_exact_integer"] = bool(ok)

# gap identity at the level-(a-1) maximiser y, x = (3y+1)/2:  K h_a(x) = h_{a-1}(y) + rho(y)
gap = {}
for a in range(4, AMAX+1):
    Nn = 3**(a-1); N = 3**a; hp = P[a-1]/P[a-1][Nn-1]; ha = P[a]/P[a][N-1]
    y = out["levels"][a-1]["cx"]
    if y % 3 != 2: gap[a] = None; continue
    x = ((3*y+1)*pow(2, -1, N)) % N
    z = Nn-1; t = y; sg = 0.0; rho = 0.0
    for j in range(0, 80):
        if j >= 2: sg += 4.0**(-j)*hp[z]; rho += 4.0**(-j)*hp[t]
        z = (4*z+1) % Nn; t = (4*t+1) % Nn
    gap[a] = dict(y=y, x=int(x), residual=float((1+sg)*ha[x] - (hp[y]+rho)))
out["checks"]["gap_identity"] = gap
for a in range(3, AMAX+1):
    r = out["levels"][a]; r["F_candidate"] = r["D"]/r["E"]
    if a >= 4: r["F_ratio"] = r["F_candidate"]/out["levels"][a-1]["F_candidate"]
Path(__file__).with_name("vol24_check.json").write_text(json.dumps(out, indent=1))
for a, r in out["levels"].items():
    print({k: (round(v, 9) if isinstance(v, float) else v) for k, v in r.items()})
print(out["checks"])
