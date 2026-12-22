# the 20-node example of section 5: closed at each step, on x or y only, shape as claimed
s="0>19 0>18 0>1 19>2 1>17 18>3 18>4 18>5 18>16 18>15 2>14 17>6 3>13 3>12 15>7 15>8 15>9 15>11 5>10"
t="(((()()()())(()())(())()())((()))((())))"
E=[tuple(map(int,e.split('>'))) for e in s.split()]; m=len(E); p,P,q,Q=1,m,1,m; ch={}; on=0
for a,b in E:
    l=abs(a-b); assert b in(p,P) and l in(q,Q) and (a==0 or a in seen)
    assert a in (p-q,P+q)
    if b==p: p+=1
    else: P-=1
    if l==Q: Q-=1
    else: q+=1
    seen=globals().get('seen',{0})|{a,b}; ch.setdefault(a,[]).append(b)
f=lambda v:'('+''.join(sorted(f(c) for c in ch.get(v,[])))+')'
def parse(t):
    st=[[]]
    for c in t:
        if c=='(': st.append([])
        else: x=st.pop(); st[-1].append('('+''.join(sorted(x))+')')
    return st[0][0]
assert f(0)==parse(t); print('example ok',m+1,'nodes')
