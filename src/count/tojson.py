import sys,json; from an import *
n=int(sys.argv[1]); big=len(sys.argv)>2
for r in load(n):
    if r['dep']==0 or (big and not r['big']): continue
    print(json.dumps(dict(kind='ready',tree=r['t'],n=n,data=dict(p=r['p'],deg_v=r['dv'],v_largest=r['big'],lines=r['L'],ready=r['R'],inserts=r['I'],orbit=r['orb'],depth=r['dep'],deg_p=r['deg'],branch=r['br'],leaves_p=r['lv'],leaves_v=vleaf(r['t'])))))
