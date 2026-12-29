"""python3 -I toT.py FILES... > rows.  A stretch whose first (or, read backwards, last) letter is e can be a first stretch: that
bare node is the cap.  "B p e+r q 1 numbers" is "T S r q 1 numbers"; "B p r+e q 1 numbers" read backwards (groups of nodes in
reverse order, numbers x -> size of the colour - 1 - x) is "T S reverse(r) p 1 numbers'".  Only new (word, place) pairs are
written.  check_rows.py tests the output like any row."""
import sys
H=dict(zip("0123456789abcde",[(0,0),(0,1),(0,2),(0,3),(1,1),(1,2),(1,3),(2,2),(2,3),(3,3),(1,),(2,),(3,),(0,),()]))
have=set(); files=sys.argv[1:]
for fn in files:
    for l in open(fn):
        if l[0]=="T":
            k,s,w,q,_=l.split(None,4); have.add((w,int(q)))
for fn in files:
    for l in open(fn):
        if l[0]!="B": continue
        k,p,w,q,g,rest=l.split(None,5)
        if g!="1" or len(w)<2: continue
        if w[0]=="e" and (w[1:],int(q)) not in have:
            have.add((w[1:],int(q))); print("T S",w[1:],q,1,rest.strip())
        if w[-1]=="e" and (w[-2::-1],int(p)) not in have:
            f=rest.split(); col=[]; groups=[]; last=None; i=0
            for c in w:
                s0=len(col); col.append(0 if last is None else 1-col[last])
                for j in H[c]:
                    b=len(col); col.append(1-col[s0]); col+=[col[s0]]*j
                last=s0; groups.append((s0,len(col)))
            size=(col.count(0),col.count(1))
            out=[str(size[col[v]]-1-int(f[v])) for a,b in reversed(groups) for v in range(a,b)]
            have.add((w[-2::-1],int(p))); print("T S",w[-2::-1],p,1," ".join(out))
