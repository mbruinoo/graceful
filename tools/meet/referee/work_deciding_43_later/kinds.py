from words import *; import collections
random.seed(9); C=collections.Counter(); up=ub
def walk(b):
    if b.below is None: return
    C[b.below[0]+(' cut' if b.cut is not None else '')]+=1
    for k in b.below[1]: walk(k)
for _ in range(600):
    t=branch(random.choice([1,2,3,4]),0,True)
    if t.n>300000: continue
    s,e=PP(t,t.w,0,2); test(s); walk(t)
    for x in s[0]:
        if x.kind=='U': C['U %d letters'%(len(x.w)-1)]+=1
print(dict(C))
# control: skip-edge place off by one must be refused
import words; o=words.blk; bad=0
def off(w,c0,first=None,last=None): return o(w,c0,first+1 if isinstance(first,int) and first>5 else first,last)
words.blk=off
for _ in range(50):
    t=branch(1,0,False)
    try: test(PP(t,t.w,0,2)[0])
    except AssertionError: bad+=1
print('control refused',bad,'of 50')
