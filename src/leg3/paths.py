# R_p for v with j leaves and one bare path, p the i-th node of the path, by number of nodes (tables ../count/out/r<n>)
D={}
for n in range(5,16):
    for l in open('../count/out/r%d'%n):
        t=l.split(); s=t[6]
        if s.count('(((((')==0 and n>9: continue
        D[s]=int(t[12])
def name(j,L,i): # path of L nodes under v, i-th marked
    s=''
    for k in range(L,0,-1): s=('['+s+']') if k==i else '('+s+')'
    c=sorted(['()']*j+[s]); return '('+''.join(c)+')'
for j in (1,2,3):
    for i in (1,2,3,4):
        print('leaves on v',j,'p = path node',i,':',' '.join('%d:%s'%(n,D.get(name(j,n-1-j,i),'-')) for n in range(5,16) if n-1-j>=i))
