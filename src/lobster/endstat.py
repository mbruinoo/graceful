# endstat.py FILE: impossible or open demands (p, q) that parity and balance allow, by class and size, folded by inside out
import sys,collections
def cls(w): return ('Y' if '3' in w else 'L' if '2' in w else 'C')+('+000' if '000' in w else '')
def G(w):   # sizes of side of first, side of last
    s=[0,0]
    for i,c in enumerate(w):
        s[i&1]+=1
        if c=='1': s[1-(i&1)]+=1
        if c=='2': s[1-(i&1)]+=1; s[i&1]+=1
        if c=='3': s[1-(i&1)]+=1; s[i&1]+=2
    return s[0],s[(len(w)-1)&1]
tot=collections.Counter();thr=collections.defaultdict(collections.Counter);wit={};words=collections.defaultdict(set);op=collections.Counter();mid=collections.Counter()
for l in open(sys.argv[1]):
    a=l.split()
    if a[0] not in 'IO' or len(a)<5: continue
    n,w,p,q=int(a[1]),a[2],int(a[3]),int(a[4]); k=(n,cls(w)); A,B=G(w)
    if a[0]=='O': op[k]+=1
    tot[k]+=1; words[k].add(w)
    for (u,x,y,X,Y) in ((w,p,q,A,B),(w[::-1],q,p,B,A)):
        for (x2,y2) in ((x,y),(X-1-x,Y-1-y)):
            if x2<=1: thr[k][y2]+=1; wit[k,y2]=(u,x2)
    if min(p,A-1-p)>=2 and min(q,B-1-q)>=2: mid[k]+=1; wit[k,'mid']=(w,p,q)
for k in sorted(tot):
    if k[0]>=int(sys.argv[2]) and (len(sys.argv)<4 or k[1] in sys.argv[3:]):
        m=max(thr[k]) if thr[k] else -1
        print(k,'demands',tot[k],'open',op[k],'words',len(words[k]),'near end 0/1 fails far q:',dict(sorted(thr[k].items())),'top',wit.get((k,m)),'both inner',mid[k],wit.get((k,'mid')))
