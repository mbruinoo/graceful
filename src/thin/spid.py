# spid.py L1 L2 ..: spider with these legs as an edge list
import sys
def sp(L):
    E=[];n=1
    for l in L:
        p=0
        for _ in range(l): E.append(f'{p}-{n}');p=n;n+=1
    return ' '.join(E)
if __name__=='__main__': print(sp(map(int,sys.argv[1:])))
