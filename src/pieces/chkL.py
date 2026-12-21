# chkL.py TREES RESULTS: separate check of bigL's lines (static peels), par_u from src/bareleaf/chkB.py
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../bareleaf'))
from chkB import par_u
T=[l.split() for l in open(sys.argv[1])]; n=ok=bad=built=0
for l in open(sys.argv[2]):
    n+=1; f=l.split(); built+=int('SHORT' not in f)
    if 'UNIVERSAL' not in f: continue
    t=T[int(f[0])]; v=int(t[0]); Y=set(map(int,t[1].split(','))); E=[tuple(map(int,e.split('-'))) for e in t[2:]]; o=[int(x) for x in f[-1].strip(',').split(',')]
    g=o[0]==v and sorted(o)==list(range(len(E)+1)) and par_u(o,E,v) and par_u([x for x in o if x not in Y],[e for e in E if not Y&set(e)],v); ok+=g; bad+=not g
print(sys.argv[2],'trees',n,'built',built,'found and re-checked',ok,'bad',bad)
