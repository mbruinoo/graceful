"""Lemma 2 of weave_B.md: a 3-cycle of positions as a word in turns of lines, exactly as in the proof."""
def dig(x,j): return x//3**j%3
def turn(g,y):
    j,b,e=g                      # direction j, a position b of the line, +1 or -1
    return y+((dig(y,j)+e)%3-dig(y,j))*3**j if y-dig(y,j)*3**j==b-dig(b,j)*3**j else y
def cycle_word(k,x,p,z):
    t=[x,p,z];W=[]
    def do(i,j,to):
        e=(to-dig(t[i],j))%3
        if e:
            g=(j,t[i],1 if e==1 else -1);W.append(g);t[:]=[turn(g,y) for y in t]
    d=[dig(y,0) for y in t]
    if len(set(d))==1: do(1,0,(d[0]+1)%3);do(2,0,(d[0]+2)%3)
    elif len(set(d))==2:
        i,j,o=next((i,j,3-i-j) for i in range(3) for j in range(i) if d[i]==d[j])
        if t[i]//3==t[o]//3:i=j
        do(i,0,3-d[o]-d[j])
    assert len({dig(y,0) for y in t})==3
    for j in range(1,k):
        for i in(1,2): do(i,j,dig(t[0],j))
    assert len({y//3 for y in t})==1 and len(W)<=2*k
    c=(0,t[0],1 if (t[1]-t[0])%3==1 else -1)
    return W+[c]+[(j,b,-e) for j,b,e in W[::-1]]
