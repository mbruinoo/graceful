# canon.py: decode the AHU strings printed by pairmine/explore into edge lists, and describe the tree.
# usage: python3 canon.py "STRING" [...]   or   import decode
import sys
def decode(s):
    E=[]; stack=[]; n=0
    for ch in s:
        if ch=='(':
            v=n; n+=1
            if stack: E.append((stack[-1],v))
            stack.append(v)
        else: stack.pop()
    return n,E
def describe(s):
    n,E=decode(s); deg=[0]*n
    for a,b in E: deg[a]+=1; deg[b]+=1
    return f"n={n} edges {' '.join(f'{a}-{b}' for a,b in E)} degrees>=3: {sorted([d for d in deg if d>=3],reverse=True)}"
if __name__=="__main__":
    for s in sys.argv[1:]: print(s, '->', describe(s))
