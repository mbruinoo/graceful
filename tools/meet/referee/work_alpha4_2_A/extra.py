# (a) parity property (from degrees) = the word family, all words to 22 nodes; (b) on 3,000 random words to 27 nodes
# the builder spells a word exactly when the walk program did not list it.  usage: extra.py rows.txt missed27.txt
import sys,random,re
rows,miss=sys.argv[1],sys.argv[2]
exec(open('build.py').read().split('# joins')[0])
exec(open('build.py').read().split('# whole words\n')[1].split('done=fail=par=0')[0])
from words import words,wordtree
from decide_lib import parity
def family(v):
    k=(len(v)-1)//2
    return len(v)%2==1 and k%2==1 and all(c in 'e0' for c in v[0::2]) and all(c in 'ac' for c in v[1::2])
n=bad=fam=three=0
for tot in range(0,21):
    for v in words(tot):
        p=parity(wordtree(v+'e'));n+=1;bad+=p!=family(v);fam+=p;three+=p and '3' in v
print('parity: words',n,'with the property',fam,'of them with letter 3:',three,'mismatch',bad)
M={l.split()[0] for l in open(miss)};random.seed(5);d=0;k=0;pool=sorted(M)
tests=pool+[''.join(random.choice(list(BR)) for _ in range(random.randrange(1,14)))+'e' for _ in range(20000)]
for w in tests:
    if 2+sum(SZ[c] for c in w[:-1])>27:continue
    d+=(build(w) is None)!=(w in M);k+=1
    if k==3000+len(pool):break
print('builder against walk list: words',k,'(all',len(pool),'listed ones among them) disagreements',d)
