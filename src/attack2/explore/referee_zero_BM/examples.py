def lens(E,l): return sorted(abs(l[a]-l[b]) for a,b in E)
# 2.1 example: path a-b-c-d labels 0,3,1,2 ; peel a, subtract 1, complement (m-1=2)
l={'a':0,'b':3,'c':1,'d':2}; E=[('a','b'),('b','c'),('c','d')]; print("path",lens(E,l))
l2={x:2-(l[x]-1) for x in 'bcd'}; print("peeled",{x:l[x]-1 for x in 'bcd'},"->",l2,lens(E[1:],l2))
# 2.2b example: K_{1,2} w=0 leaves 2,1, path w-p1-v ; claimed v=0,p1=4,w=1,leaves 3,2
l={'v':0,'p1':4,'w':1,'x':3,'y':2}; E=[('v','p1'),('p1','w'),('w','x'),('w','y')]; print("2.2b",lens(E,l))
# 2.3 example D(4,3): w=0, c9 leaves 1,2,4,5 ; c6 leaves 3,7,8
l={'w':0,'c9':9,'c6':6}; E=[('w','c9'),('w','c6')]
for t in (1,2,4,5): l[f'p{t}']=t; E.append(('c9',f'p{t}'))
for t in (3,7,8): l[f'q{t}']=t; E.append(('c6',f'q{t}'))
print("D(4,3)",lens(E,l), sorted(l.values()))
# 2.7 example D'(4,1,2)+leg, m=11
l={'v':0,'p1':11,'x':10,'y':1,'w':3,'c9':9,'c7':7,'e5':5}; E=[('v','p1'),('p1','w'),('v','x'),('x','y'),('w','c9'),('w','c7'),('c7','e5')]
for t in (2,4,6,8): l[f'f{t}']=t; E.append(('c9',f'f{t}'))
print("2.7 example",lens(E,l),sorted(l.values()))
