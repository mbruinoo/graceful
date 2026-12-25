"""Referee A on inner_25dec.md, sections 2 and 3: the equations that the Stacking Lemma gives for the order and the levels PRINTED in the table, against the joints of stack.py (tested there from the definition)."""
import re
md=open('../../../../notes/proofs/inner_25dec.md').read(); src=open('stack.py').read(); ns={}; exec(src[src.index("ORD="):src.index("SM=[")].split("g=random")[0].split("MAXP=")[0],ns); J=ns['J']; ORD=ns['ORD']; ok=0
for m in re.finditer(r'^\| \*\*(\w+)\*\* \| ([A-Z ]+) \| ([A-Z ]+) \| ([\d ]+) \|',md,re.M):
    name=m[1]; w=m[2].split(); st=m[3].split(); lv=[int(x) for x in m[4].split()]; assert sorted(lv)==list(range(1,len(w))) and sorted(w)==sorted(st) and ORD[name]==(''.join(w) if name!='U' else 'XB Y',''.join(st)),(name,w,st)
    got=set()
    for l,r,i in zip(w,w[1:],lv):
        a,b=sorted((st.index(l)+1,st.index(r)+1)); assert a<=i<b,(name,l,r); low=st[a-1]
        got.add((l,r,low,frozenset(st[a:i]),frozenset(st[i:b-1])))
    mine={(l,r,low,frozenset(x),frozenset(y)) for l,r,low,x,y in J[name]}; print(name,'agree' if got==mine else ('DIFFER',got^mine)); ok+=got==mine
print(ok,'of 11')
