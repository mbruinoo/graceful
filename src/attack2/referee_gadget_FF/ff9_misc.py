import json, random, collections, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import ff7_a3 as F
D=F.D
# hook stem types
for l in open(D+'certs_hook.jsonl'):
    r=json.loads(l); J=r['J']
    for (u1,b2,h),lv,dl in r['core']:
        nt=sum(1 for t,c in lv if t)
        if nt==0: assert (h,dl)==(2*J-1,J+1),(J,h,dl)
        if nt==2: assert (h,dl)==(2*J,2*J-1),(J,h,dl)
print('hook: BB stem has h=2J-1,delta=J+1; TT stem has h=2J,delta=2J-1 for all 12 certs')
# J=8 u0 hooks
for l in open(D+'certs_u0.jsonl'):
    r=json.loads(l)
    if r['J']==8:
        J=8; two=sorted(h-(J-1) for (u1,b2,h),lv,dl in r['core'] if sum(t for t,c in lv)==2)
        zero=sorted(h-(J-1) for (u1,b2,h),lv,dl in r['core'] if sum(t for t,c in lv)==0)
        print('J=8 two top leaves',two,'none',zero)
# larger M
bad=0;n=0
for fn in ('certs_hook.jsonl','certs_u0.jsonl'):
    for l in open(D+fn):
        r=json.loads(l)
        for M in list(range(9,41))+[60,100]:
            m,e=F.build(r['core'],r['J'],M); err=F.check_tree(m,e,r['J'],M); n+=1; bad+= err is not None
print('extra M=9..40,60,100: trees',n,'failures',bad)
# negative controls on cores: perturb one coordinate, hypotheses/tree must fail
random.seed(5); rej=0; tot=0
for l in open(D+'certs_hook.jsonl'):
    r=json.loads(l); J=r['J']
    for _ in range(20):
        core=json.loads(json.dumps(r['core'])); st=random.randrange(J); which=random.choice(['b','h','leaf','delta'])
        if which=='b': core[st][0][1]+=1
        elif which=='h': core[st][0][2]+=1
        elif which=='leaf': core[st][1][0][1]+=1
        else: core[st][2]+=1
        tot+=1
        try: F.hyp(core,J); rej+=0
        except AssertionError: rej+=1
print('perturbed cores rejected by hypothesis checker',rej,'/',tot)
