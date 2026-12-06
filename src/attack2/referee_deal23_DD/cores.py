import json
R='/home/user/graceful/src/attack2/explore/stems3/'
def load(fn):
    out=[]
    for line in open(R+fn):
        d=json.loads(line); out.append(d)
    return out
def core_info(d):
    """own parse: A=3, hub on top. returns T,B,s,beta, shifts per stem"""
    J=d['J']; A=d['A']; q=d['q']; assert A==3
    T=0; s=0
    for (c1,c2,c3),leaves,delta in d['core']:
        T+=2   # c1,c3 top
        for same,co in leaves:
            if same: T+=1; s+=1
    beta=T-1
    sh=[c3-(beta-s) for (c1,c2,c3),lv,dl in d['core']]
    return T,J*(A+q)-T,s,beta,sh
def build(d, extra):
    """extra: list of (stem_index, jump-realising position data) -> use build_deal below"""
    raise NotImplementedError
if __name__=='__main__':
    for fn in ['certs_A3.jsonl','certs_A3q1.jsonl']:
        for d in load(fn):
            if d['J']<=12:
                T,B,s,beta,sh=core_info(d)
                print(fn[:9],d['J'],'q',d['q'],'shifts',sorted(sh), 'sum',sum(sh))
