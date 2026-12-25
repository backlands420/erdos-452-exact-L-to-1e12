# L(x) for every integer x in [X0, X1] from maximal good runs (start, len), len >= LMIN.
# L(x) >= v iff some run [s, s+l-1] contains a sub-run of length v inside [x, 2x]:
#   t in [s, s+l-v], t >= x, t+v-1 <= 2x  <=>  x in [ceil((s+v-1)/2) .. s+l-v] (for x<=t: x <= s+l-v, x>= (t+v-1)/2 minimal at t=s... )
# exact: x in [max(ceil((s+v-1)/2), ...), s+l-v]; we also need x>=v-1 trivially.
import sys, numpy as np
X0, X1, LMIN = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
files = sys.argv[4:]
S=[]; L=[]
for fn in files:
    for line in open(fn):
        t=line.split()
        if not t: continue
        if t[0]=='R': s,l=int(t[1]),int(t[2])
        elif t[0][0].isdigit(): s,l=int(t[0]),int(t[1])
        else: continue
        if l>=LMIN: S.append(s); L.append(l)
s=np.array(S,dtype=np.int64); l=np.array(L,dtype=np.int64)
o=np.argsort(s); s=s[o]; l=l[o]
u,idx=np.unique(s,return_index=True); s=s[idx]; l=l[idx]
assert np.all(s[1:] > s[:-1]+l[:-1]), "overlapping runs"
print("# runs", len(s), "max len", l.max(), file=sys.stderr)
res={}
for v in range(LMIN, int(l.max())+1):
    m=l>=v; ss=s[m]; ll=l[m]
    a=np.maximum((ss+v-1+1)//2, v-1); b=ss+ll-v
    a=np.maximum(a,X0); b=np.minimum(b,X1); k=a<=b; a=a[k]; b=b[k]
    if len(a)==0: break
    o=np.argsort(a,kind='stable'); a=a[o]; b=b[o]
    bm=np.maximum.accumulate(b); st=np.r_[True, a[1:]>bm[:-1]+1]
    ga=a[st]; ii=np.flatnonzero(st); gb=np.r_[bm[ii[1:]-1], bm[-1]]
    res[v]=(ga,gb)
# check full coverage at LMIN
ga,gb=res[LMIN]; assert ga[0]==X0 and gb[-1]==X1 and len(ga)==1, ("L>=LMIN not everywhere", ga[:5], gb[:5])
pts={X0, X1+1}
for v,(ga,gb) in res.items():
    pts.update(int(x) for x in ga); pts.update(int(x)+1 for x in gb)
pts=sorted(p for p in pts if X0<=p<=X1+1)
def Lx(x):
    best=0
    for v,(ga,gb) in res.items():
        i=np.searchsorted(ga,x,side='right')-1
        if i>=0 and gb[i]>=x: best=max(best,v)
    return best
out=[]
for a,b in zip(pts[:-1],pts[1:]):
    val=Lx(a)
    if out and out[-1][2]==val: out[-1][1]=b-1
    else: out.append([a,b-1,val])
print("# Erdos #452: L(x) for every integer %d <= x <= %d; lines: x_from x_to L" % (X0,X1))
for a,b,v in out: print(a,b,v)
