W=[l.strip() for l in open('allref.txt')]
done=set(open('capdone.txt').read().split()) if __import__('os').path.exists('capdone.txt') else set()
m=min(map(len,W)) if W else 0
S=set()
for w in W:
    if len(w)<=m+3: S.add(w); S.update(w[:n] for n in range(3,len(w)))
S-=done
open('capw.txt','w').write('\n'.join(sorted(S))+'\n'); open('capdone.txt','a').write('\n'.join(sorted(S))+'\n')
