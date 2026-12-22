# formula.py < cores (y = [], a = {}) : "R for every size of a's hub", for cores without a joint line.  For each parity of k: take all ready lines at one k, read every slot but the hub leaves' as
# (K, K+1 from the environment, default 18, 19) c, N-c or N/2+c (N/4, N/3 .. are not tried), stretch N by 2, 4, 6, ... , let the hub leaves fill up, and check: graceful, and y comes off alone.  Kept if right up to N = 200.
import sys,subprocess; from yex import tp; from concurrent.futures import ProcessPoolExecutor
import os; k0=int(os.getenv("K","18")); KS=(k0,k0+1)
def lines(s,k):
    o=subprocess.run(['out/jhub'],input=tp(s.replace('{}','()'*k)),capture_output=True,text=True,env={'FULL':'1','LIM':'60000000'}).stdout.split('\n'); r=[]
    for l in o:
        t=l.split()
        if not t or t[0]!='L': continue
        H,P=int(t[-3]),int(t[-1]); y=int(t[1]); sl={0:0}; E=[]
        for q in t[2:-4]:
            a,b,c=q.split(':'); 
            if a!='L': sl[int(a)]=int(c)
        for q in t[2:-4]: a,b,c=q.split(':'); E.append((int(c),sl[int(b)]))
        r.append((y,sl[P],sl[H],E))
    return r
def good(N,y,p,h,E,k):
    A=[y]+[c for c,_ in E]; S=set(A)|{0}
    if len(S)!=len(A)+1 or min(A)<1 or max(A)>N: return False
    F=E+[(y,p)]+[(s,h) for s in range(1,N+1) if s not in S]; L=sorted(abs(a-b) for a,b in F); d=abs(y-p)
    return L==list(range(1,N+1)) and all((min(a,b)<y<max(a,b))==(abs(a-b)>d) for a,b in F if a!=y)
def reads(s,N): # possible formulas (N -> slot) for slot s, as (kind, constant)
    return ('l',s) if s<N/4 else ('r',N-s) if s>3*N/4 else ('m',2*s-N)
def ev(f,N): return f[1] if f[0]=='l' else N-f[1] if f[0]=='r' else (N+f[1])//2 if (N+f[1])%2==0 else -9
def job(s):
    out=[]
    for k in KS:
        N=len(s)//2-1+k-1; w=None
        for y,p,h,E in lines(s,k):
            f=lambda q:reads(q,N); fy,fp,fh,fE=f(y),f(p),f(h),[(f(a),f(b)) for a,b in E]
            if all(good(M,ev(fy,M),ev(fp,M),ev(fh,M),[(ev(a,M),ev(b,M)) for a,b in fE],0) for M in range(N,201,2)): w=(fy,fp,fh,fE); break
        g=lambda f:{'l':str(f[1]),'r':'N'+('-%d'%f[1] if f[1] else ''),'m':'(N%+d)/2'%f[1] if f[1] else 'N/2'}[f[0]]
        out.append(f"k {'even' if k%2==0 else 'odd'}: "+(f"y {g(w[0])} p {g(w[1])} hub {g(w[2])} | "+' '.join(f'{g(b)}~{g(a)}' for a,b in w[3]) if w else 'none'))
    return s,out
if __name__=='__main__':
    n=b=0
    with ProcessPoolExecutor(4) as X:
        for s,o in X.map(job,sys.stdin.read().split()):
            n+=1; b+=any('none' in q for q in o); print(s,*o,sep='\n    ',flush=True)
    print('cores',n,'without a formula for some parity',b)
