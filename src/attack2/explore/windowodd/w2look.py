import sys
from wings2 import frame_cases
m=int(sys.argv[1]); t=int(sys.argv[2]); want=int(sys.argv[3])
cs=frame_cases(m,t,want)
R=3*t+2
for c in cs:
    print('w',c['w'],'s',c['s'],'h',c['h'],'c0',c['c0'],'zr',c['zr'],'G',c['G'])
    print('   wing', sorted((p,x,p-x) for p,x in c['wing'].items()))
