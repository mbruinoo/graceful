import sys, ast
sys.path.insert(0,'../window')
from even import E_beta
from symloop import legs_sym
from core import check, runs
def recon(m, z, ch):
    t=3*m; tE,b=E_beta(m,t-2*m-1); b=dict(b)
    for p,old,new in ch:
        if new is None: del b[p]
        else: b[p]=new
    assert check(m,2*t+1,legs_sym(m,t,z,b))
    return t,b
for line in open(sys.argv[1]):
    w=line.split(); m=int(w[0]); z=int(w[3]); ch=ast.literal_eval(line[line.index('['):])
    t,b=recon(m,z,ch); u=t-2*m-1
    print('m',m,'z',z,'t',t,'u',u)
    for p in sorted(b):
        tag='G' if p<t+u-1 else ('core' if p<=2*t-u+2 else "G'")
        print(f"   {p:3d} -> {b[p]:3d}  d {p-b[p]:3d} {tag}", '*' if any(p==c[0] for c in ch) else '')
