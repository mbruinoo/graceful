"""The row ((())(())(())(()[()])), 11 nodes: by placing the nodes of the tree one length at a time (not through rows.py).
Every line of T' and every line of T = T'+y with v on 0."""
from base import *
from equiv import gaps
def lines(par):
    E=[(b,a) for a,b in par.items()]; n=len(E)+1; pos={'v':0}; used={0}; L=set()
    order=list(par)      # parents first
    def rec(i):
        if i==len(order): yield dict(pos); return
        x=order[i]; q=pos[par[x]]
        for s in range(1,n):
            d=abs(s-q)
            if s in used or d in L: continue
            pos[x]=s;used.add(s);L.add(d); yield from rec(i+1); del pos[x]; used.discard(s); L.discard(d)
    return E,rec(0)
def build(code):
    par={};st=[];i=0;p=None
    for c in code:
        if c in '([':
            n='v' if not st else f'n{i}'; i+=1
            if st: par[n]=st[-1]
            if c=='[': p=n
            st.append(n)
        else: st.pop()
    return par,p
par,p=build('((())(())(())(()[()]))'); deg={}
for a,b in par.items(): deg[a]=deg.get(a,0)+1; deg[b]=deg.get(b,0)+1
print(len(deg),'nodes, p =',p,'degree of v',deg['v'],'of p',deg[p])
leaf=[x for x in deg if deg[x]==1]
E,it=lines(par); n=0;loose=[]
for pos in it:
    n+=1; G=[g for g in gaps(pos,E,p) if g[0]]
    if not G: continue
    for z in leaf:
        if par[z]==p and deg[p]==2 or not clean(pos,E,{z}): continue
        q,F=remove(pos,E,{z}); H=[g[0] for g in gaps(q,F,p) if g[0]]
        if H: loose.append((sorted((min(pos[a],pos[b]),max(pos[a],pos[b])) for a,b in E),'p',pos[p],'z',pos[z],'gaps of the line',[g[0] for g in G],'gaps after z is out',H))
print("lines of T'",n,'; steps by one leaf, readiness by any gap:',len(loose)); [print('  ',x) for x in loose]
par2=dict(par); par2['y']=p; E,it=lines(par2); n=k=yy=0
for pos in it:
    n+=1
    if clean(pos,E,{'y'}):
        yy+=1; k+=any(clean(pos,E,{z}) for z in leaf if not (par[z]==p and deg[p]==2))
print('lines of T',n,'; y comes off alone in',yy,'; y and another legal leaf each alone in',k)
