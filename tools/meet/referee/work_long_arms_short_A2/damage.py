# second control: two places of one colour exchanged in a right labelling must be refused (not two leaves of one node)
import random,sys
exec(open('trees.py').read().split('done=bad=gave=0')[0].replace("int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]);BREAK=len(sys.argv)>4","4,0,7;BREAK=False"))
ref=tot=0
while tot<30:
    col,E,pl,_=build(goodword(26,0),arm_tail6(0),goodword(26,0))
    assert is_alpha(col,E,pl)
    nb=[set() for _ in col]
    for a,b in E:nb[a].add(b);nb[b].add(a)
    a,b=random.sample(range(len(col)),2)
    if col[a]!=col[b] or (len(nb[a])==1 and nb[a]==nb[b]):continue
    pl[a],pl[b]=pl[b],pl[a];tot+=1;ref+=not is_alpha(col,E,pl)
print('damaged labellings refused',ref,'of',tot)
