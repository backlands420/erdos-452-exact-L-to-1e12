import sys
fn=sys.argv[1]; T=int(sys.argv[2])
runs=[]; carry_s=None; carry_l=0; prev_hi=None; hist=[0]*64
def fin(s,l):
    if l>=T: runs.append((s,l))
for line in open(fn):
    t=line.split()
    if t[0]=='C':
        lo,hi,ag,pre,suf=map(int,t[1:])
        assert prev_hi is None or lo==prev_hi
        prev_hi=hi
        if lo==hi: continue
        if ag:
            if carry_l==0: carry_s=lo
            carry_l+=hi-lo
        else:
            if pre>0:
                if carry_l==0: carry_s=lo
                carry_l+=pre
            if carry_l: fin(carry_s,carry_l)
            carry_s=None; carry_l=0
            if suf>0: carry_s=hi-suf; carry_l=suf
    elif t[0]=='H':
        h=list(map(int,t[1:])); assert h[63]==0
        for i in range(64): hist[i]+=h[i]
    else:
        runs.append((int(t[1]),int(t[2])))
print("# final carry",carry_s,carry_l,"last hi",prev_hi,file=sys.stderr)
runs.sort()
for s,l in runs: print(s,l)
