# thinfam.py KLIST M1 M2 : p next to v, two leaves on v, y on p; the other children of p: a hub of k leaves and X (or X and Y) from all trees on at most M1 (M2) nodes; also ((A)(..)(X[]))
import sys; from plant import trees
K=list(map(int,sys.argv[1].split(','))); a,b=map(int,sys.argv[2:4]); S=set()
T1=[t for n in range(1,a+1) for t in trees(n)]; T2=[t for n in range(1,b+1) for t in trees(n)]
c=lambda l:''.join(sorted(l))
for k in K:
    A='('+'()'*k+')'
    for x in T1:
        S.add('('+c(['('+c([A,x])+'[])','()','()'])+')')
        for z in ('()','(())','((()))','(()())'): S.add('('+c([A,z,'('+x+'[])'])+')')
    for i,x in enumerate(T2):
        for y in T2[:i+1]: S.add('('+c(['('+c([A,x,y])+'[])','()','()'])+')')
print('\n'.join(sorted(S)))
