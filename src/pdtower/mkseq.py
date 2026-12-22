#!/usr/bin/env python3
"""mkseq.py: writes out/seq.cpp, the finder ../pdfind/beam.cpp changed to serve a SEQUENCE of marked nodes a, b, c, ... : a comes off alone, then b comes off alone from the rest, and so on.
Input trees carry the marks as letters: (()(()(a)(b))). A marked node may have children that go before it.
Rule used: node i comes off alone after the earlier ones are gone iff, forgetting the brackets of the earlier ones, every longer bracket passes over it and no shorter one does (T1 of README 24; taking a leaf off alone keeps the order of the lengths)."""
s=open('../pdfind/beam.cpp').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
r("st.push_back(par.size()-1);}else st.pop_back();}","st.push_back(par.size()-1);}else if(isalpha(c)){mk.resize(par.size(),99);mk[st.back()]=c-'a';nm=max(nm,c-'a'+1);}else st.pop_back();}mk.resize(par.size(),99);")
r("vector<int> ccount,ht,dep;","vector<int> ccount,ht,dep,mk;int nm=0;")
r('C[i]="(";','C[i]="(";if(mk[i]<99)C[i]+=char(97+mk[i]);')
r("if(i&&K[i].empty()){auto r","if(0){auto r")
r("int pd,re,de,dd;int lo,hi,nl;","int pd,re,de,dd;int lo,hi,nl;int8_t ml[28],mh[28],mp[28];")
r("bool nx=s.pos[x]==255,ny=s.pos[y]==255;","""bool nx=s.pos[x]==255,ny=s.pos[y]==255;
    int8_t ml[28],mh[28],mp[28];if(T.nm){memcpy(ml,s.ml,28);memcpy(mh,s.mh,28);memcpy(mp,s.mp,28);int c=T.par[x]==y?x:y,t=T.mk[c],cs=c==x?a:b;B FF=s.F&~bit(a)&~bit(b);
      for(int u:{x,y}){int k=T.mk[u];if(k<99&&s.pos[u]==255){int p=u==x?a:b;if(mp[k]<0)mp[k]=-2-p;}}
      for(int i=0;i<T.nm;i++){if(t<i)continue;if(t==i){if(!(cs>ml[i]&&cs<mh[i]))return false;mp[i]=cs;}else if(mp[i]>=0){if(I>>mp[i]&1)return false;}else{ml[i]=max<int>(ml[i],l);mh[i]=min<int>(mh[i],h);}
        if(mp[i]==-1){if(mh[i]-ml[i]<2||!(FF&below(mh[i])&~below(ml[i]+1)))return false;}else if(mp[i]<-1){int p=-2-mp[i];if(p<=ml[i]||p>=mh[i])return false;}}}""")
r("if(commit){s.pd=xp;","if(commit){memcpy(s.ml,ml,28);memcpy(s.mh,mh,28);memcpy(s.mp,mp,28);s.pd=xp;")
r("s.lo=-1;s.hi=m;s.nl=0;","s.lo=-1;s.hi=m;s.nl=0;memset(s.ml,-1,28);memset(s.mh,m,28);memset(s.mp,-1,28);")
r("+mix((u64)(s.rsv>>64))*9;","+mix((u64)(s.rsv>>64))*9;for(int i=0;i<T.nm;i++)h=mix(h*3+s.ml[i]+131*(s.mh[i]+131*(s.mp[i]+131)));")
open('out/seq.cpp','w').write(s)
