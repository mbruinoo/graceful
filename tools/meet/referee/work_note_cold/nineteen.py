"""Proposition 5 from the wording: the 19-vertex tree, its three printed labellings, and B(r). D(r) is counted by nineteen.cpp."""
import re,itertools,os
E=[('r','a'),('r','b')]
for x,d in(('a','d'),('b','e')):
    E+=[(x,x+'l'),(x,d)]
    for i in'12':
        E+=[(d,d+i),(d+i,d+i+'x'),(d+i,d+i+'y')]
def adjof(E):
    g={}
    for x,y in E: g.setdefault(x,[]).append(y); g.setdefault(y,[]).append(x)
    return g
g=adjof(E); assert len(g)==19
def code(g,v,p=None): return '('+''.join(sorted(code(g,w,v) for w in g[v] if w!=p))+')'
here=os.path.dirname(os.path.abspath(__file__))
note=open(here+'/../../../../notes/note_root_positions/note.md').read()
for m in re.finditer(r'^\* r = (\d+): (.*)$',note,re.M):
    t=int(m[1]); ed=[tuple(map(int,re.split('[‑-]',s))) for s in re.findall(r'\d+[‑-]\d+',m[2])]
    h=adjof(ed)
    print('printed r =',t,'labels in order',[abs(x-y) for x,y in ed]==list(range(1,19)),'alpha',max(min(e) for e in ed)<min(max(e) for e in ed),'right rooted tree',code(h,t)==code(g,'r'))
print('B(r) =',[t for t in range(13) if any(t+2*(x+y)==30 for x,y in itertools.combinations([z for z in range(13) if z!=t],2))])
