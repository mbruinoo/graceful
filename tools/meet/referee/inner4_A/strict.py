"""Referee A on inner_25dec.md: reader B's verifier (notes/proofs/check_inner/verify.py) run again with the two missing guards.
(a) an 'x' row compares two cuts on the SAME side of v;  (b) a cut that keeps [kappa t] nodes, or t nodes, exists all over the region (reported, not fatal: see the report).
usage: strict.py FILES.gz"""
import sys,os,gzip,json,collections
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../../notes/proofs/check_inner'))
import verify as V
import concurrent.futures as cf
CNT=collections.Counter()
class R(V.Region):
    def cut(s,name):
        if name!='v' and s.kind=='b' and name[1]=='k':
            lo=(s.xr if name[0]=='G' else s.yr)[0]; CNT['k cut exists' if s.KAP[int(name[2:])]<=lo else 'k cut MAY NOT EXIST']+=1
        return super().cut(name)
    def hypothesis(s,h):
        if h[0]=='x': CNT['x rows']+=1; assert h[1][0]==h[2][0]!='v',('cuts on two sides of v',h)
        if h[0]=='p' and h[2]!='end' and h[1]!='v': assert h[1][0]==h[2][0],h
        return super().hypothesis(h)
def one(line): CNT.clear(); r=json.loads(line); n=R(r).check(); return n,dict(CNT)
if __name__=='__main__':
    with cf.ProcessPoolExecutor(3) as ex:
        for f in sys.argv[1:]:
            c=collections.Counter(); n=0
            for a,b in ex.map(one,gzip.open(f,'rt')): n+=a; c.update(b)
            print(os.path.basename(f),n,'leaves pass with the guards;',dict(c),flush=True)
