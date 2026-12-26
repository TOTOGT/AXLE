#!/usr/bin/env python3
"""Independent exact checks for the tapering article (Imaginary Origin No. 24).
Written fresh from the definitions in the article; does not reuse any code of the C3 notes.
Integer / Fraction arithmetic only.  Output: tapering_check.json"""
import json, math, random
from fractions import Fraction as Fr
from collections import deque
random.seed(24)
OUT = {}

def shortcut_word(x, k):
    """parity word (list of 0/1) and trajectory of the shortcut map for k steps"""
    traj=[x]; w=[]
    for _ in range(k):
        if x%2: w.append(1); x=(3*x+1)//2
        else:   w.append(0); x//=2
        traj.append(x)
    return w, traj

def C_of(w, s=None):
    """C(w) = sum over odd steps i (0-indexed) of s_i * 3^(odd steps after i) * 2^i"""
    o=sum(w); c=0; after=o
    for i,b in enumerate(w):
        if b:
            after-=1
            c+=(1 if s is None else s[i])*3**after*2**i
    return c

# 1. exact affine formula + fixed point identity (hand proof of the article), 20000 random words
bad=0
for _ in range(20000):
    k=random.randint(1,40); x0=random.randint(1,10**12)
    w,t=shortcut_word(x0,k); o=sum(w); C=C_of(w)
    if 2**k*t[-1] != 3**o*x0 + C: bad+=1
    if 3**o<2**k:
        p=Fr(C,2**k-3**o)
        if Fr(t[-1])-p != Fr(3**o,2**k)*(Fr(x0)-p): bad+=1
OUT["E_and_fixedpoint_violations_in_20000"]=bad

# 2. example x0=27
w,t=shortcut_word(27,200)
k=t.index(1); w27=w[:k]; o=sum(w27); C=C_of(w27)
OUT["x27"]={"k":k,"o":o,"ratio":o/k,"threshold":math.log(2)/math.log(3),
  "lhs":str(2**k),"rhs":str(3**o*27+C),"exact":2**k==3**o*27+C,
  "peak":max(t[:k+1]),"fixed_point":str(Fr(C,2**k-3**o)) if 3**o<2**k else None}

# 3. Theorem B (block certificate) for words realised by integer starts, all four checks
viol=0; tested=0
for _ in range(20000):
    k=random.randint(2,40); x0=random.randint(1,10**9)
    w,t=shortcut_word(x0,k); o=sum(w)
    if 3**o>=2**k: continue
    B=(Fr(3,2)**o-1)/(1-Fr(3**o,2**k))
    if x0<=B: continue
    tested+=1
    if not t[-1]<x0: viol+=1
    oj=0
    for j in range(k+1):
        if j>0 and w[j-1]: oj+=1
        if t[j] > Fr(3**oj*x0,2**j)+Fr(3,2)**oj-1: viol+=1; break
OUT["theoremB"]={"tested":tested,"violations":viol}
# smallest counterexample when x0 <= B is not excluded: the cycle 1->2->1
w,t=shortcut_word(1,2); OUT["cycle_1_2_1"]={"word":w,"x2":t[2],"B":float((Fr(3,2)**1-1)/(1-Fr(3,4)))}

# 4. Lemma D and Theorem T for the greedy controlled walk (s=+1 if x=1 mod 4, s=-1 if x=3 mod 4)
def greedy(x0):
    x=x0; steps=0; peak=x; 
    while x!=1:
        if x%2==0: x//=2; steps+=1
        else:
            s=1 if x%4==1 else -1
            y=(3*x+s)//2; peak=max(peak,y); x=y; steps+=1
        peak=max(peak,x)
    return steps,peak
lemD_viol=0
for x in range(3,10**6,2):
    s=1 if x%4==1 else -1
    if (3*x+s)%4: lemD_viol+=1
    if not ((3*x+s)//4 <= (3*x+1)//4 < x): lemD_viol+=1
    if (3*x+s)//2 > (5*x)//3 + 1: lemD_viol+=1  # (5/3)x with integer slack
OUT["lemmaD_violations_odd_3_to_1e6"]=lemD_viol
maxratio=0; peakviol=0; arg=None
for x0 in range(1,200001):
    st,pk=greedy(x0)
    if pk>(3*x0+1)//2 and x0>1: peakviol+=1
    r=st/math.log2(x0) if x0>1 else 0
    if r>maxratio: maxratio=r; arg=(x0,st)
OUT["greedy"]={"range":"1..200000","peak_violations":peakviol,"max_steps_over_log2":maxratio,"at":arg}

# 5. deterministic peaks and minimal deviations under a cap (0-1 BFS, forward from one start)
def det_peak(x0):
    x=x0; pk=x
    while x!=1:
        x=x//2 if x%2==0 else (3*x+1)//2; pk=max(pk,x)
    return pk
def min_dev(x0,M):
    INF=10**9; dist={x0:0}; dq=deque([x0])
    while dq:
        x=dq.popleft(); d=dist[x]
        if x==1: return d
        if x%2==0: nxt=[(x//2,0)]
        else: nxt=[((3*x+1)//2,0),((3*x-1)//2,1)]
        for y,c in nxt:
            if y>M: continue
            nd=d+c
            if nd<dist.get(y,INF):
                dist[y]=nd
                (dq.appendleft if c==0 else dq.append)(y)
    return None
OUT["x77671"]={"det_peak":det_peak(77671),"min_dev_cap_2e6":min_dev(77671,2*10**6)}
OUT["x65535"]={"det_peak":det_peak(65535),"min_dev_cap_2e6":min_dev(65535,2*10**6)}
OUT["x98303"]={"det_peak":det_peak(98303),"min_dev_cap_2e6":min_dev(98303,2*10**6)}

# reverse 0-1 BFS for all x<=1e5 under cap M
M=2*10**6
INF=10**9; dist=[INF]*(M+2); dist[1]=0; dq=deque([1])
while dq:
    y=dq.popleft(); d=dist[y]
    # predecessors of y: 2y (cost 0); odd x=(2y-1)/3 (cost 0); odd x=(2y+1)/3 (cost 1)
    if 2*y<=M and d<dist[2*y]: dist[2*y]=d; dq.appendleft(2*y)
    if (2*y-1)%3==0:
        x=(2*y-1)//3
        if x>=1 and x%2==1 and x<=M and d<dist[x]: dist[x]=d; dq.appendleft(x)
    if (2*y+1)%3==0:
        x=(2*y+1)//3
        if x>=1 and x%2==1 and x<=M and d+1<dist[x]: dist[x]=d+1; dq.append(x)
from collections import Counter
cnt=Counter(dist[x] for x in range(1,10**5+1))
OUT["dev_distribution_x_le_1e5_cap_2e6"]={str(k):v for k,v in sorted(cnt.items())}
OUT["dev_maximisers"]=[x for x in range(1,10**5+1) if dist[x]==max(cnt)]
OUT["dev_max"]=max(cnt)
OUT["dev_unreached"]=sum(1 for x in range(1,10**5+1) if dist[x]>=INF)
OUT["x77671_rev"]=dist[77671]

# data for figures
w,t=shortcut_word(27,70)
OUT["fig_x27"]={"traj":t,"word":w}
# capped controlled path for 77671 (one deviation): recover path by forward search with parent
def path_min_dev(x0,M):
    INF=10**9; dist={x0:0}; par={x0:None}; dq=deque([x0])
    while dq:
        x=dq.popleft(); d=dist[x]
        if x==1: break
        nxt=[(x//2,0)] if x%2==0 else [((3*x+1)//2,0),((3*x-1)//2,1)]
        for y,c in nxt:
            if y>M: continue
            if d+c<dist.get(y,INF):
                dist[y]=d+c; par[y]=x; (dq.appendleft if c==0 else dq.append)(y)
    p=[]; x=1
    while x is not None: p.append(x); x=par[x]
    return p[::-1]
OUT["fig_77671_controlled"]=path_min_dev(77671,2*10**6)
x=77671; det=[x]
while x!=1:
    x=x//2 if x%2==0 else (3*x+1)//2; det.append(x)
OUT["fig_77671_det"]=det
json.dump(OUT,open("tapering_check.json","w"))
print(json.dumps({k:v for k,v in OUT.items() if not k.startswith("fig_")},indent=1))
