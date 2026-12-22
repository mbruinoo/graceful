# corline.py: smallest gluing where L serves every class of (L, v) without w, H serves every class of (H, w), but the glued line itself misses a class of (T, v)
from cover import enc
from corol import lines,adj,off,names,served
def glue(E,a,g,w,H,r):
    lm=lambda s:s if s<g else s+r
    hm=(lambda t:g-1+t) if w==g-1 else (lambda t:g+r-t)
    return [tuple(sorted((lm(x),lm(y)))) for x,y in E]+[tuple(sorted((hm(x),hm(y)))) for x,y in H]
def main():
    tot=miss=rep=0;first=None
    for m in range(4,12):
        for a in range(3,m):
            r=m-a;Hs=[H for H in lines(r+1) if served(H,r+1,adj(H,r+1),names(adj(H,r+1)),-1)]
            for E in lines(a):
                g=[y for x,y in E if y-x==1][0]
                if not all(x<g<=y for x,y in E):continue
                A=adj(E,a)
                for w in(g-1,g):
                    if w==0 or not served(E,a,A,names(A),w):continue
                    strong=served(E,a,A,names(A,w),w)
                    for H in Hs:
                        G=glue(E,a,g,w,H,r);B=adj(G,m);ok=served(G,m,B,names(B),-1);tot+=1
                        if strong and not ok:rep+=1
                        if not ok:
                            miss+=1
                            if first is None:first=(m,'L',E,'w',w,'H',H,'glued',G,enc(B,0))
    print('gluings to 11 dots',tot,'| glued line not P',miss,'| of these with every class of (L, v, w) served',rep,'| first',first)
main()
