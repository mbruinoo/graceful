# Coordinator, unit 48: debt of the long leg in a deal of the spider (b,2,2,2,1). Needs own_tb built from own_tb.cpp at /tmp/own_tb.
import subprocess,re,sys
def deal(legs):
    out=subprocess.run(['/tmp/own_tb','0']+[str(x) for x in legs],capture_output=True,text=True,timeout=120).stdout.split('\n')[0]
    if not out.startswith('SAT'): return None
    return [[int(x) for x in g.split()] for g in re.findall(r'\(([^)]*)\)',out)]
def rng(s):
    s=sorted(s);o=[];i=0
    while i<len(s):
        j=i
        while j+1<len(s) and s[j+1]==s[j]+1:j+=1
        o.append(str(s[i]) if i==j else f"{s[i]}-{s[j]}");i=j+1
    return ','.join(o) or '-'
for b in [30,38,39,42,54,60,70]:
    try: d=deal([1,2,2,2,b])
    except Exception as e: print(b,'timeout');continue
    if not d: print(b,'none');continue
    long=max(d,key=len); L=set(long); D={long[0]}|{abs(long[i]-long[i-1]) for i in range(1,len(long))}
    short=[l for l in d if l is not long]
    print(f"b={b} N={b+7} short legs {short}")
    print(f"   long leg: labels it uses but lengths it lacks: {rng(L-D)}   lengths it makes without the label: {rng(D-L)}   start {long[:6]}")
