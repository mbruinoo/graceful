import sys
n=int(sys.argv[1])
def fill(u,n,pre="",post=""):
    w=pre
    while len(w)+w.count("1")+len(post)+post.count("1")<n:w+=u
    return w+post
S=set()
for u in ["01","10","001","011","110","1","1101"]:
  for pre in ["","0","1","00","11","0101011","0101010100","1010100"]:
    for post in ["","0","1","00","11","1101","100"]:
      w=fill(u,n,pre,post)
      if "000" not in w:S.add(w)
half=[("01","10"),("01","1"),("1","01"),("10","01"),("001","1"),("01","001")]
for a,b in half:
  for f in (.1,.2,.3,.5):
    w=fill(a,int(f*n));w=fill(b,n,w)
    if "000" not in w:S.add(w)
print("\n".join(sorted(S)))
