import re
src=open('Lobster4Nine/Exceptions.lean').read()
groups=[re.findall(r'"([^"]+)"',g) for g in re.findall(r'\[((?:"[^"]+"(?:, )?)+)\]',src)]
L=[[],[0],[1],[2],[3],[0,0],[0,1],[0,2],[0,3]]
def parents(w):
    v=[0]+["edabc0123".index(c) for c in w]+[0]
    par=[];sp=br=None
    for l in v:
        i=len(par);par.append(sp);sp=i
        for k in L[l]:
            br=len(par);par.append(sp)
            for _ in range(k):par.append(br)
    return par
def adj(p):
    a=[[] for _ in p]
    for i,q in enumerate(p):
        if q is not None:a[i].append(q);a[q].append(i)
    return a
def code(a,x,par,m):
    ch=sorted((code(a,y,x,m),y) for y in a[x] if y!=par)
    m[(x,par)]=[y for _,y in ch]
    return '('+''.join(c for c,_ in ch)+')'
def iso(p,q):
    a,b=adj(p),adj(q); n=len(p)
    if n!=len(q):return None
    m={}
    c=code(a,0,None,m)
    for r in range(n):
        m2={}
        if code(b,r,None,m2)==c:
            s=[None]*n
            def go(x,px,y,py):
                s[x]=y
                for u,v in zip(m[(x,px)],m2[(y,py)]):go(u,x,v,y)
            go(0,None,r,None);return s
out=[]
for g in groups:
    rep=g[0]
    for w in g:
        s=iso(parents(w),parents(rep));assert s is not None,(w,rep)
        out.append((w,rep,s))
reps=[parents(g[0]) for g in groups]
assert sum(iso(a,b) is not None for i,a in enumerate(reps) for b in reps[i+1:])==0
print(len(groups),len(out),max(len(p) for p in reps),min(len(p) for p in reps))
with open('Lobster4Nine/ExceptionIsos.lean','w') as f:
    f.write('''/-!
# Certificates: the words of one exceptional tree are one tree

For each of the 84 words: the word, the first word of its line in `Exceptions.lean`, and where each node of the
first tree goes in the second.  Written by `isos.py`; nothing here is trusted (`Final.lean` tests every line).
-/

namespace Lobster4.Nine

def exceptionIsos : List (String × String × List Nat) := [
''')
    f.write(',\n'.join('  ("%s", "%s", %s)'%(w,r,s) for w,r,s in out))
    f.write(']\n\nend Lobster4.Nine\n')
