"""Builds web/slidegraph.html: force layout of the slide graph (placements = nodes, one-step slides = links),
coloured by build level (src/attack2/explore/gog/levels.py). Run: python3 web/slidegraph_build.py"""
import sys, os, json, io, contextlib
here=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(here,'../src/attack2/explore/gog/levels.py')).read()
src=src.replace("import pickle","").replace("pickle.dump(level,open('levels_%d.pkl'%M,'wb'))","")
sys.argv=['x','7']
with contextlib.redirect_stdout(io.StringIO()): exec(src)
data={}
for m in (4,5,6,7):
    P=sorted(p for p in level if len(p)==m); idx={p:i for i,p in enumerate(P)}
    links=[]
    for p in P:
        for k in range(m):
            q=list(p); q[k]+=1; q=tuple(q)
            if q in idx: links.append([idx[p],idx[q]])
    nodes=[]
    for p in P:
        mids=[q+(i+1)/2 for i,q in enumerate(p)]
        nodes.append({"p":list(p),"l":level[p],"t":round(abs(sum(mids)/m-m/2),3)})
    data[m]={"nodes":nodes,"links":links}
    print(m,len(nodes),len(links),file=sys.stderr)
tpl=open(os.path.join(here,'slidegraph.template.html')).read()
open(os.path.join(here,'slidegraph.html'),'w').write(tpl.replace('/*DATA*/null',json.dumps(data,separators=(',',':'))))
