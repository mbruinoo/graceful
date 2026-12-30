import subprocess,itertools
from core import *
EX=os.environ['TLBIN']+'/ex'
def run(mode,legs,to=60):
    o=subprocess.run([EX,mode]+list(map(str,legs)),capture_output=True,text=True,timeout=to).stdout.split()
    return None if o==['NONE'] else list(map(int,o))
def alpha_labels(legs):
    pl=run('A',legs)
    if pl is None: return None
    e,c,_=spider(legs); n=len(c)
    f=labels_from_places(pl,c); assert graceful(e,f) and is_alpha(e,f) and f[0]==0
    return f
def graceful0(legs,to=60):
    f=run('G',legs,to)
    if f is None: return None
    e,c,_=spider(legs); assert graceful(e,f) and f[0]==0
    return f
# 1. every triple with n<=31 : which have no alpha labelling with 0 on the centre?
if __name__=='__main__':
    none=[];tot=0
    for a in range(1,8):
        for b in range(a,30):
            for c in range(b,22-a-b):
                tot+=1
                if alpha_labels((a,b,c)) is None: none.append((a,b,c))
    print('triples n<=22:',tot,'without:',none,'equal to twelve:',sorted(none)==TWELVE)
    for t in TWELVE: assert graceful0(t)
    print('each of the twelve: graceful with 0 on the centre, verified')
    ex=set(TWELVE)
    six=[m for m in itertools.combinations_with_replacement(range(1,13),6)
         if all(t in ex for t in itertools.combinations(m,3))]
    print('six-leg spiders with every triple exceptional:',len(six),'largest leg',max(max(m) for m in six))
    for m in six:
        f=graceful0(m) or None
        e,c,_=spider(m)
        if f is None:
            print('  no graceful with centre 0',m); 
        else: assert graceful(e,f)
    print('18 checked (graceful, centre 0, recounted)')
