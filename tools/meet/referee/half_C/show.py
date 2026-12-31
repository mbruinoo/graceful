import re,sys
for f in sys.argv[1:]:
  for l in open(f):
    if l[0]=='#': print(l.strip())
    else:
        d=dict(x.split('=',1) for x in re.split(r', (?=[^ ,]+(?: pieces)?=)',l.strip()))
        print('   ',' '.join(k+'='+d[k] for k in ('n','err','bound','given','open','contacts','contact_bound','Urow','dev','lawgap','density','sqrt','noplan','maxDD') if k in d))
