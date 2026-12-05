# regular.py K M d -- list solutions ranked by how many consecutive leaf gaps equal d (most regular first)
import sys,ast
K,M,d=map(int,sys.argv[1:4])
sols=[ast.literal_eval(l) for l in open('out/k%dm%d.txt'%(K,M)) if not l.startswith('#')]
def score(s): return sum(1 for _,_,ls in s for i in range(len(ls)-1) if ls[i+1]-ls[i]==d)
sols.sort(key=lambda s:-score(s))
for s in sols[:int(sys.argv[4]) if len(sys.argv)>4 else 8]: print(score(s),s)
