# larger.py : from out/w3.jsonl (tally.py json): decided cases on 18 nodes or more, split by whether R* speaks about them
import json; from plant import parse
S={}
for l in open('out/w3.jsonl'):
    r=json.loads(l)
    if '[' in r['tree']: S[r['tree']]=(r['n'],r['data']['verdict'])
a=b=ex=z=0; m=0
for t,(n,v) in S.items():
    if n<18: continue
    ch=parse(t.replace('[','(').replace(']',')')); i=t.replace(')','').replace(']','').index('['); p=[u for u in range(len(ch)) if i in ch[u]][0]
    leaf=len(ch[p])==1; ch[p].remove(i); two=any(sum(not ch[c] for c in ch[u])>1 for u in range(1,len(ch)))
    if leaf and two: ex+=1; z+=v=='NO'
    else: a+=1; b+=not leaf; m=max(m,n); assert v=='YES'
print('R* speaks about',a,'of them p not a leaf',b,'largest',m,'| exception class',ex,'NO',z)
