# The most nodes a rich word of k letters can have (exhaustive over windows, by dynamic programming).
def bad(w): return len(w)==8 and (all(c in '13' for c in w) or w in ('02020202','20202020'))
def table(K=21):
    best={'':0}; out=[]
    for k in range(1,K+1):
        new={}
        for s,v in best.items():
            for c in '0123':
                w=s+c
                if w.endswith('000') or bad(w[-8:]): continue
                key=w[-7:]; val=v+int(c)+1
                if val>new.get(key,-1): new[key]=val
        best=new; out.append((k,max(best.values())))
    return out
print('letters:most nodes', ' '.join(f'{k}:{m}' for k,m in table()[13:]))
assert dict(table())[19]<75
