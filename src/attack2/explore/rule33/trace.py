# trace.py -- draw a build on the tape, one line per step (state AFTER the step), labels 0..m.
import families as F, stats as S, sys
def draw(pl,out=sys.stdout):
    n,E,lab=F.tree_and_labels(pl)
    st=S.lib.replay(n,E,[l+1 for l in lab])
    # vertex kinds
    kind=['C']; 
    for mid,hub,lv in pl[1]: kind+=['m','h']+['.']*len(lv)
    cellkind={lab[v]:kind[v] for v in range(n)}
    used=set([0,n-1])
    def row(): return ''.join((cellkind[c] if cellkind[c]!='.' else 'o') if c in used else '_' for c in range(n))
    print('%4s %s'%(n-1,row()),file=out)
    for s in st:
        used.add(s['x']-1); r=row(); x=s['x']-1; y=s['y']-1
        r=r[:x]+r[x].upper().replace('O','X').replace('M','X').replace('H','X')+r[x+1:]
        print('%4d %s  runs=%d'%(s['t'],r,len(S.lib.runs_of([c-1 in used for c in range(n+2)][0:0] or [False]+[ (c in used) for c in range(n)]+[True],n)) if False else len([1 for i in range(n) if i not in used and (i-1 in used)])),file=out)
if __name__=='__main__':
    fam=sys.argv[1]; a=list(map(int,sys.argv[2:]))
    pl={'U':lambda:F.ruleU(a[0]),'E':lambda:F.ruleE(a[0]),'h':lambda:F.hooked(a[0],a[1]),'hs':lambda:F.hubset(a[0],a[1])}[fam]()
    draw(pl)
