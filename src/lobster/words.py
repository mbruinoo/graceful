# words.py all N MAX [no000]        every word up to reversal, N nodes, letters 0..MAX
# words.py rnd N MAX COUNT SEED [no000]   random words: letters drawn with random weights per word
import sys,random
def ok(w): return not no000 or '000' not in w
k=sys.argv[1];N=int(sys.argv[2]);M=int(sys.argv[3]);no000='no000' in sys.argv
if k=='all':
    st=[('',N)]
    while st:
        w,r=st.pop()
        if r==0:
            if w<=w[::-1]: print(w)
            continue
        for l in range(min(M,r-1)+1):
            x=w+str(l)
            if ok(x[-3:]): st.append((x,r-1-l))
else:
    random.seed(int(sys.argv[5]));c=0
    while c<int(sys.argv[4]):
        we=[random.random()**2+.02 for _ in range(M+1)];w='';r=N
        while r>0:
            l=random.choices(range(M+1),we)[0]
            if l+1<=r and ok((w+str(l))[-3:]): w+=str(l);r-=l+1
            elif r==1 and not ok((w+'0')[-3:]): w='';r=N
        print(w);c+=1
