# yall.py [inner|leaf|all] < TREES : one line per kind of leaf y not on v, y marked [].  inner: only y whose parent has degree 3 or more; leaf: only parent of degree 2
import sys; from plant import parse
def code(ch,u,y): return ('[]' if u==y else '('+''.join(sorted(code(ch,w,y) for w in ch[u]))+')')
if __name__=="__main__":
  w=sys.argv[1] if len(sys.argv)>1 else 'all'
  for t in sys.stdin.read().split():
      ch=parse(t); S=set()
      for u in range(1,len(ch)):
          l=[c for c in ch[u] if not ch[c]]
          if l and (w=='all' or (len(ch[u])>1)==(w=='inner')): S.add(code(ch,0,l[0]))
      for s in S: print(s)
