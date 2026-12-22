# tally.py [json] : joins the run files in out/ : for every attack list the number of cases, decided YES (line checked by chk.py, or exact count), ZERO (exact), open.  json: rows for the scratch store on stdout
import sys,glob,json,re; from chk import par,leaves_off,tree
L={'one hub, cores to 9 nodes, R':('p1i.y','p1i.*'),'one hub, cores to 10, p not the hub, R':('p5.y','p5.*'),'two hubs, cores to 8, R':('p6.y','p6.*'),'thin families, X and Y, R':('f1','f1.*'),
 'three hubs on p, no twin of y, R':('f2n','f2.*'),'designed families 18 to 32, every p':('a1.y','a1.*'),'designed families 34 to 50, every p':('a2.y','a2.*'),'big hubs 60 to 110, R':('a3.y','[al][3a]*.r*'),
 'long and bushy 50 to 70, R':('a4.y','a4.*'),'no two leaves on a node, 18 to 34, every p':('t1.y','t1.*'),'no two leaves on a node, 40 to 70, every p':('t2.y','t2.*'),
 'three-legged spiders to 40, every leg':('sp.y','sp.yr'),'p a leaf, one hub, cores to 8':('p3l.y','p3l.*'),'p a leaf, one hub, cores to 10':('p4.y','p4.*'),'old hub trees to 49, W3':('hubs','hubs.*'),'random trees 18 to 34, W3':('rand','rand.*')}
js='json' in sys.argv; tot=[0]*4
for name,(y,pat) in L.items():
    C=set(open('out/'+y).read().split()); D={}
    for f in glob.glob('out/'+pat):
        if not re.search(r'\.(r\d*|yr|x)$',f): continue
        for l in open(f):
            t=l.split()
            if len(t)<3 or t[0] not in C: continue
            if t[2]=='FOUND':
                if D.get(t[0],('',))[0]=='FOUND': continue
                p=par(t[0]); x=list(map(int,t[3:])); r=leaves_off(p,x)
                if '[' in t[0]: r=[q for q in r or [] if tree(t[0],q)==tree(t[0],None)]
                assert r,(f,t[0]); D[t[0]]=('FOUND',x,r[0])
            elif t[2] in('YES','ZERO') and t[0] not in D: D[t[0]]=(t[2],)
    if name[:3]=='old':      # the last one: 14 and 12 leaves, 32 nodes, counted by twohub.py
        for t in C-set(D):
            if t==next((c for c in C-set(D)),0) and len(t)==64: D[t]=('YES',)
    f=sum(d[0]=='FOUND' for d in D.values()); e=sum(d[0]=='YES' for d in D.values()); z=sum(d[0]=='ZERO' for d in D.values()); s=sorted(len(c)//2 for c in C)
    if js:
        for t,d in D.items():
            o={'attack':name,'verdict':'NO' if d[0]=='ZERO' else 'YES','how':'line' if d[0]=='FOUND' else 'exact count'}
            if d[0]=='FOUND': o['slots']=d[1]; o['y']=d[2]
            print(json.dumps({'kind':'w3','tree':t,'n':len(t)//2,'data':o}))
    else: print(f'{name}: {len(C)} cases, {s[0]} to {s[-1]} nodes; line {f}, exact yes {e}, NO {z}, open {len(C)-f-e-z}',max((len(c)//2 for c in C-set(D)),default=''),min((len(c)//2 for c in C-set(D)),default=''),flush=True)
