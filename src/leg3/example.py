from build import graceful; from swapcheck import sorted_gaps
A=[(0,s) for s in range(1,7)]
B=[(0,2),(0,3),(0,6)]+[(0,7),(0,8),(0,9)]+[(1,6),(1,5),(4,5)]
for E in (A,B): print(sorted(E,key=lambda e:e[0]-e[1]),graceful(E,len(E)),{g:(g-h-1,g+h) for g,h in sorted_gaps(E).items()})
C=[((a+(a>=2)),(b+(b>=2))) for a,b in B]+[(2,4)]; print(sorted(C,key=lambda e:e[0]-e[1]),graceful(C,len(C)))
