# which of the listed trees lie in the class (own definition)
from words import *
def parse(s):
    E=[];st=[];n=0
    for ch in s:
        if ch=='(':
            if st:E.append((st[-1],n))
            st.append(n);n+=1
        else:st.pop()
    return adj_of(n,E)
out=[]
for line in open('../../../../src/lobster/deg4/exceptions.txt'):
    if line.startswith('#'):continue
    n,code=line.split()[:2];a=parse(code);assert len(a)==int(n)
    if inclass(a):out.append((len(a),canon(a),a,line.split()[2]))
from collections import Counter
print(len(out),'in class; by size',sorted(Counter(x[0] for x in out).items()))
for n,c,a,w in out:print(n,w)
