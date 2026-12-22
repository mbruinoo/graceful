# last.py < trees : one gluing T = H + K across an edge, H with a throat line, K any graceful line (K goes in last and needs no throat): the wanted slot of b in K = depth of q in H.  Reads out/aN.
import sys,subprocess; from lam import *
def adj(t):
    ch=parse(t); A=[list(c) for c in ch]
    for u in range(len(ch)):
        for w in ch[u]: A[w].append(u)
    return A
for l in sys.stdin:
    t=l.strip(); A=adj(t); n=len(A); J={}
    for q in range(n):
        for b in A[q]:
            K=code(A,b,q); m=B.get(code(A,q,b),0)&((1<<len(K)//2)-1)
            if m and K!='()': J[K]=J.get(K,0)|m
    o=subprocess.run(['out/gslot'],input='\n'.join('%s %d'%x for x in J.items()),capture_output=True,text=True,timeout=100).stdout.split('\n')
    hit=[x for x in o if len(x.split())>2 and x.split()[2]!='?']
    legs=[x for x in hit if '()()' not in x and ')(' not in x.split()[0]]
    print('LEG' if legs else 'no leg',n,t,'GLUED, last piece '+min(hit,key=len) if hit else 'none'+(' (some searches stopped)' if any('?' in x for x in o) else ''),flush=True)
