from mychk import *
from brute import search
bad=[]
for M in range(1,301):
    # k5_mod4b
    r=[(4*M+9,8,[9+4*i for i in range(M)]),(4*M+8,5,[2]+[12+4*i for i in range(M-1)]),(4*M+7,3,[7+4*i for i in range(M)]),(4*M+6,4,[6+4*i for i in range(M)])]
    # report: hub 8 at 4M+9, hub 5 at 4M+8, hub 3 at 4M+7, hub 4 at 4M+6
    if not stem2(5,M,r): bad.append(('k5b',M))
    if M%2==0:
        r=[(3*M+7,3,list(range(M+6,3*M+3,2))+[3*M+5]),(3*M+6,5,[6]+list(range(M+7,3*M+4,2))),(3*M+4,4,[2]+list(range(7,M+6)))]
        # note: stem-1 leaves {M+6,M+8..3M+2}+{3M+5}
        if not stem2(4,M,r): bad.append(('k4even',M))
print("bad",bad)
for A,K,M in [(5,2,1),(5,2,2),(5,3,1),(5,3,2),(5,2,3),(6,2,2),(6,3,1)]:
    print(A,K,M,search(K,A,M,'open')[0],search(K-1,A,M,'centre0')[0],flush=True)
