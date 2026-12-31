# dump the table as plain text for build.cpp
import json
d=json.load(open('/home/user/graceful/src/blurred/almost_law.json'))
for e in d['sol']:
    k=['I','1','2'].index(e[1] if e[0]=='psi' else e[0])
    if e[0]=='psi':print(0,k,0,e[2],0,e[3])
    elif isinstance(e[1],str):print(2,k,e[1][1],e[2],0,e[3])
    else:print(1,k,*e[1:])
