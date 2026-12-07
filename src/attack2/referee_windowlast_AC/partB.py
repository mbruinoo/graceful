import sys,os,time,importlib.util; sys.dont_write_bytecode=True
E='/home/user/graceful/src/attack2/explore/'
sys.path.insert(0,'.')
from mychk import chk
def load(name,path,extra=()):
    for p in extra: sys.path.insert(0,E+p)
    spec=importlib.util.spec_from_file_location(name,E+path); mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
famq=load('famq','windowlast/famq.py',['windowlast'])
famp=load('famp','windowlast/famp.py')
sys.path.insert(0,E+'cpsum'); sys.path.insert(0,E+'topblock3')
cps=load('cpsum','cpsum/cpsum.py')
uni=load('unified','topblock3/unified.py')
cons=load('construct','topblock2/construct.py')
r3=load('r3','window/r3.py',['window'])
even=load('even','window/even.py')
famg=load('famg','windowodd/famg.py')
M0,M1=3,int(sys.argv[1]) if len(sys.argv)>1 else 80
src={}  # (m,k)->(label,legs or exception)
def put(m,k,lab,f):
    try: L=f()
    except Exception as ex: src.setdefault((m,k),[]).append((lab,'EXC '+repr(ex)[:80])); return
    src.setdefault((m,k),[]).append((lab,L))
t0=time.time()
for m in range(M0,M1+1):
    put(m,2*m+1,'rot',lambda:cons.rotation(m))
    for s in range(0,m+2):
        sg=None
        try: sg=cps.solve(m,s)
        except Exception as ex: 
            for k in ([2*m+1+s] if s>=1 else [])+([4*m+2-s] if s<=m else []): src.setdefault((m,k),[]).append(('band','EXC cpsum '+repr(ex)[:80]))
            continue
        if sg is None:
            for k in ([2*m+1+s] if s>=1 else [])+([4*m+2-s] if s<=m else []): src.setdefault((m,k),[]).append(('band','EXC cpsum None'))
            continue
        if s>=1: put(m,2*m+1+s,'band-lower',lambda:uni.lower(m,s,sg))
        if s<=m: put(m,4*m+2-s,'band-upper',lambda:uni.upper(m,s,sg))
    for u in range(0,m+2): put(m,4*m+2+2*u,'E',lambda:even.E_legs(m,u))
    put(m,6*m+3,'R3',lambda:r3.R3_legs(m))
    for v in range(0,m-2): put(m,4*m+3+2*v,'G',lambda:famg.G_legs(m,v))
    put(m,6*m-1,'P',lambda:famp.P_legs(m))
    put(m,6*m+1,'Q',lambda:famq.Q_legs(m))
    print('m',m,round(time.time()-t0,1),flush=True,file=sys.stderr)
nocode=[];invalid=[];rows={}
for m in range(M0,M1+1):
    row=''
    for k in range(2*m+1,6*m+5):
        c=src.get((m,k),[])
        if not c: nocode.append((m,k)); row+='.'; continue
        res=[]
        for lab,L in c:
            if isinstance(L,str): res.append((lab,False,L))
            else:
                ok,why=chk(m,k,L); res.append((lab,ok,why))
        good=[r for r in res if r[1]]
        if good: row+={'rot':'r','band-lower':'l','band-upper':'u','E':'E','R3':'R','G':'G','P':'P','Q':'Q'}[good[0][0]]
        else: invalid.append((m,k,res)); row+='X'
    rows[m]=row
for m in range(M0,M1+1): print('%3d %s'%(m,rows[m]))
print('legend: r rotation, l band lower, u band upper, E even, R R3, G odd family, P, Q, . no code, X invalid')
print('cases',sum(len(r) for r in rows.values()))
print('no code:',nocode); print('invalid:',invalid[:20],len(invalid))
# multiple-source statistics
print('cases with >1 source valid:',sum(1 for kk,c in src.items() if sum(1 for lab,L in c if not isinstance(L,str) and chk(kk[0],kk[1],L)[0])>1))
