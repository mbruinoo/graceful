# recipe.py on words with two inner breaks only (the branch "T2 then T1"), every demand. usage: breaks.py N1 N2
import sys, recipe as R
c=b=0
for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
    for m1 in([0],[0,0],[1],[0,1],[1,0],[1,1],[0,1,1],[1,1,0],[0,1,0],[1,0,1]):
        r=n-2-len(m1)-sum(m1)
        if r%2: continue
        for j in range(1,r//2):
            w=[1]*j+[0]+m1+[0]+[1]*(r//2-j)
            if not R.no3(w): continue
            for p,q in R.demands(w):
                c+=1
                try: R.follow(w,p,q)
                except R.Bad as e: b+=1; print('FAIL',w,p,q,e)
print(sys.argv[1:],c,'failures',b,R.stat)
