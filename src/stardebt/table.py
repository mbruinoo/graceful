import sys
S=sys.argv[1]; ns=[int(x) for x in sys.argv[2:]]
R={}
for n in ns:
    for l in open(f'{S}/r{n}'):
        if l[0]=='R':
            _,a,b,c,x,y=l.strip().split('|'); R.setdefault((a,b,c),{})[n]=(int(x),int(y))
print("trees with NO good labelling: first slice only / whole slicing, n =",ns)
for k,v in sorted(R.items(),key=lambda t:(sum(x[1] for x in t[1].values()))):
    print('%-24s|%-18s|%-28s|'%k,' '.join(f'{v[n][0]}/{v[n][1]}' for n in ns))
