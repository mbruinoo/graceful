# compare claimed failing rule with exhaustive-search output (file of lines "L=.. ... HAS/NONE")
import sys,re
def rule(L): return L%45 in (5,14,35,44) and L%7!=1 and L%11 not in (3,5,8) and L%13 not in (4,9)
found={}
nonalt=0; nonalt_L=[]; 
for line in open(sys.argv[1]):
    m=re.match(r'L=(\d+) m=\d+ deals=(\d+) nonalt=(\d+)',line)
    if not m: continue
    L,d,na=map(int,m.groups()); found[L]=d
    if na: nonalt+=na; nonalt_L.append(L)
hi=max(found); lo=min(found)
bad=[L for L in found if (found[L]==0)!=rule(L)]
fails=[L for L in sorted(found) if found[L]==0]
print('range',lo,hi,'contiguous',set(range(lo,hi+1))==set(found))
print('exhaustive failures',len(fails),fails[:6],'...',fails[-3:])
print('rule-predicted failures in range',sum(rule(L) for L in range(lo,hi+1)),'mismatches',bad)
print('non-alternating deals total',nonalt,'max L with one',max(nonalt_L) if nonalt_L else None)
