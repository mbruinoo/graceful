# own lead: smaller tables. ports.py maxport maxblock rows... : which words are left if only ports 0..maxport and blocks to maxblock letters are used
import sys
import closure as K
P,B=int(sys.argv[1]),int(sys.argv[2]);D=K.load(sys.argv[3:]);
D=[{w:{k:f for k,f in r.items() if all(x is None or x<=P for x in k)} for w,r in d.items() if len(w)<=B} for d in D[:3]]+[{w:f for w,f in D[3].items() if len(w)<=B}]
o,s=K.automaton(*D,'0LPC',B);l,c,g=K.rejected(o,s,'0LPC');out,lev=K.words(s,g,'0LPC',9)
Z=set(c)
x=[w for w in out if set(w)-set('0P')]
print('ports 0..%d blocks to %d: states %d live %d; rejected to 9 letters %d, with L or C %d; letters on live cycles %s'%(P,B,len(o),len(l),len(out),len(x),sorted({q for i in c for q,(j,_) in zip('0LPC',s[i]) if j in Z})))
