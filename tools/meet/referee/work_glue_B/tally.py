# tally.py FAMILYFILES -- RESULTFILES : for every family of "tag code" pairs, how many have a line in any result file that passes check.py. Leftovers go to left.txt.
import sys,check
i=sys.argv.index('--');C={}
for f in sys.argv[i+1:]:
    for l in open(f,errors='replace'):
        q=l.split();c=[x for x in q if x[0]=='(' ]
        if c and q[-1].count(',')>1 and q[-1].count(',')+1==c[0].count('('):C.setdefault(c[0],q[-1])
o=open('left.txt','w')
for f in sys.argv[1:i]:
    A=[l.split() for l in open(f)];k=0
    for q in A:
        c=q[-1]
        if c in C and check.isP(check.parse(c),list(map(int,C[c].split(',')))):k+=1
        else:o.write(q[0]+' '+c+'\n')
    z=[q[-1].count('(') for q in A];print(f,'dots',min(z),'to',max(z),'pairs',len(A),'with a checked line',k)
