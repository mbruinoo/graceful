# threehub.py : p next to v with y on it and up to three hubs below it (k = 18, 19, 28, 29 and i >= j from 0 to 8), four kinds of small arms at v; y marked
c=lambda l:'('+''.join(sorted(l))+')'; h=lambda j:'('+'()'*j+')'; S=set()
for k in (18,19,28,29):
    for i in range(9):
        for j in range(i+1):
            q=[h(k)]+([h(i)] if i else [])+([h(j)] if j else [])
            for v in (['()','()'],['()','(())'],['(())','(())'],['()','(()())']): S.add(c([c(q)[:-1]+'[])']+v))
print('\n'.join(sorted(S)))
