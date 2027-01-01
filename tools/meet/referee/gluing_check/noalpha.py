# pairs where NEITHER part has an alpha-labelling with 0 on the root
import sys,time,random,subprocess,collections,pickle,os
from lib import *
exe,mode,budget=sys.argv[1],sys.argv[2],float(sys.argv[3])
z=Z(exe); al=Z.__new__(Z); al.memo={}; al.p=subprocess.Popen([exe,"alpha"],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1)
t0=time.time(); LIM=20_000_000
def has_alpha(t):
    c,s=al(t,cap=1,lim=LIM); return None if s==2 else c>0
NA={}
for n in range(2,13):
    NA[n]=[t for t in rooted(n) if has_alpha(t) is False]
    print("nodes",n,"rooted trees",len(rooted(n)),"without an alpha-labelling at the root",len(NA[n]),flush=True)
stats=collections.Counter(); worst={}
def test(a,b,exact=False):
    za,s1=z(a,lim=5*LIM); zb,s2=z(b,lim=5*LIM)
    if s1==2 or s2==2: stats["part undecided"]+=1; return
    pr=max(1,za)*max(1,zb)
    if pr>10**17: stats["product over 1e17, skipped"]+=1; return
    g=glue(a,b); c,s=z(g,cap=0 if exact else pr,lim=LIM)
    if exact and s==0 and c:
        k=(min(size(a),size(b)),za==0 or zb==0)
        if c/pr<worst.get(k,(1e300,))[0]: worst[k]=(c/pr,a,b,za,zb,c)
    if c>=pr: stats["holds"]+=1; stats["max nodes"]=max(stats["max nodes"],size(g)); return
    if s==2: stats["undecided"]+=1; print("undecided",a,b,za,zb,c,flush=True); return
    if c==0 and is_exc(g): stats["exceptional zero"]+=1; return
    stats["FAILURE"]+=1; print("FAILURE",a,b,za,zb,c,flush=True)
flat=[t for n in NA for t in NA[n]]
rng=random.Random(7)
if mode=="all":
    # every pair of such parts, smallest glued tree first
    for N in range(3,26):
        done=0
        for na in sorted(NA):
            nb=N+1-na
            if nb<na or nb not in NA: continue
            for i,a in enumerate(NA[na]):
                for b in (NA[nb][i:] if na==nb else NA[nb]):
                    test(a,b); done+=1
                    if time.time()-t0>budget: break
                if time.time()-t0>budget: break
            if time.time()-t0>budget: break
        if time.time()-t0>budget: print("stopped inside glued size",N,"after",done,"pairs"); break
        if done: print("glued size",N,"complete:",done,"pairs",flush=True)
else:
    while time.time()-t0<budget:
        a,b=rng.choice(NA[rng.choice([n for n in NA if NA[n]])]),rng.choice(NA[rng.choice([n for n in NA if NA[n]])])
        if size(a)+size(b)-1<=22: test(a,b,exact=size(a)+size(b)-1<=int(mode))
    for k in sorted(worst): print("least ratio (smaller part, a factor is zero)",k,worst[k])
print(dict(stats),"%.0fs"%(time.time()-t0))
