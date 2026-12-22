# rows.py > out/join.jsonl : rows for the scratch store (kinds join, kill)
import json,sys
sys.path.insert(0,'../w3')
def j(**k): print(json.dumps(k))
seen=set()
import glob
for f in sorted(glob.glob('out/f_*')+['out/g_und','out/g2','out/g5','out/g6']):
    for l in open(f):
        t=l.split()
        if len(t)<3 or t[2]!='FOUND' or t[0] in seen: continue
        seen.add(t[0]); i=t[0].index('[]'); j(kind='join',tree=t[0],n=len(t[0])//2,data={'what':'step','y':'tip' if t[0][i-1]=='(' and t[0][i+2]==')' else 'inner','how':f[4:],'line':' '.join(t[3:])})
for r,c,n in [('tips last','(((()()))(())(()))',9),('deepest leaf off first','((()()()())(())(()))',10),('longest leg off first','(((()()))(())(()))',9),('all inner leaves come off one after another from one line, v on 0','((((()())(()))())()())',11),
  ('a tip and one other leaf together from one line, when the tip alone has none','((()()()()()()()())(())(()))',14),('every (T,v), deg v at least 3, has a throat line with v on 0','((())(())())',6),('all legs of 2 or more: one gluing with both pieces having a throat','((())(())(()))',7)]:
    j(kind='kill',tree=c,n=n,data={'rule':r,'counterexample':c,'checked_to':n-1})
