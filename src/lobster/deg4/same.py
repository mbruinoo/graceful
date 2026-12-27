"""python3 same.py OUT: are the trees marked other in the list written by second.cpp the ones in exceptions.txt?  (compared as unlabelled trees, by code)"""
import sys, os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); from names import canon
def shape(s):
    a={};p=None;n=0
    def e(x,y): a.setdefault(x,[]).append(y); a.setdefault(y,[]).append(x)
    if s[0]=="*":
        q=[int(x) for x in s[1:].split("+")]
        for i in range(q[0]): e("c",i)
        if len(q)>1:
            e("c","d")
            for i in range(q[1]): e("d",("d",i))
        return a
    for i,g in enumerate(s.split("-")):
        if i: e(("s",i-1),("s",i))
        for j,k in enumerate([] if g=="o" else g.split(".")):
            e(("s",i),(i,j))
            for t in range(int(k)): e((i,j),(i,j,t))
    return a
if __name__=="__main__":
    S={canon(shape(l.split()[2])) for l in open(sys.argv[1]) if l.split()[1]=="other"}
    T={l.split()[1] for l in open(D+"/exceptions.txt") if l[0]!="#"}
    N=max(int(l.split()[0]) for l in open(sys.argv[1])); T={c for c in T if c.count("(")<=N}
    print("up to",N,"nodes:",len(S),"and",len(T),"same" if S==T else "DIFFERENT")
