#!/usr/bin/env python3
"""mkone.py: writes out/one.cpp, the finder ../pdfind/beam.cpp changed to serve ONE marked leaf, alone. Input trees carry the mark as '*': (()(()(*)))"""
s=open('../pdfind/beam.cpp').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
r("st.push_back(par.size()-1);}else st.pop_back();}","st.push_back(par.size()-1);}else if(c=='*')star=st.back();else st.pop_back();}")
r("vector<int> ccount,ht,dep;","vector<int> ccount,ht,dep;int star=-1;")
r('C[i]="(";','C[i]=i==star?"(*":"(";')
r("if(i&&K[i].empty()){auto r","if(i==star){auto r")
r("y.cand=below(min(s.hi,T.m))&~below(s.lo+1)&F;","y.cand=0;")
open('out/one.cpp','w').write(s)
