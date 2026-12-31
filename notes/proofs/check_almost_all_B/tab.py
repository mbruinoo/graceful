"""prints src/blurred/almost_law.json as plain lines for law.cpp: 0 = psi (part, 0, place cell), 1 = near (part, triangle, i, j), 2 = far (part, triangle, i-j)"""
import json,os
d=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../src/blurred/almost_law.json')))
p={'I':0,'1':1,'2':2}
for e in d['sol']:
    if e[0]=='psi': print(0,p[e[1]],0,e[2],0,e[3])
    elif e[1] in('w0','w1'): print(2,p[e[0]],e[1][1],e[2],0,e[3])
    else: print(1,p[e[0]],*e[1:])
