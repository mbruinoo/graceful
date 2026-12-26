// both ends on side 0, q = p+1, the count jumps from p to p+2: own search. State j|u|v
#pragma once
#include "ends.hpp"
struct JL{int nu,nv,j,i,d1,d2,e,f;V pl;};
struct JN{int kind=-1;JL l;};
static bool jtry(int j,const string&u,const string&v,int CC,JL&L){
  Dfs D;int fv=(1-((int)v.size()-1)+1+100)&1;fv=((int)v.size()-1)&1; // side of the first letter of v, last on side 0
  D.f.add(u,0,false);D.f.add(v,fv,true);D.fix.assign(D.f.N,-1);int cz[2]={D.f.sz[0],D.f.sz[1]},c=cz[0]+cz[1];
  int i=cnt(u,0,0)-2*j;if(i<0||i+1>=cz[0]||c>30)return false;D.fix[0]=i;D.fix[D.f.N-(v.back()-'0'+1)]=i+1;
  int rho=((int)u.size()-1)&1,s=j?0:1,sp=!fv;int nU=nodes(u),eid=nU-(u.back()-'0'+1);
  int a1=CC-cnt(u,0,0)+2*j,a2=CC+2-2*j-cnt(v,fv,0);if(a1<13||a2<13)return false;int S1[2]={a1,a1/2},S2[2]={a2,a2/2};
  uint64_t full=(1ull<<(c-1))-1;
  auto term=[&](V&pl,uint64_t sums){int m=__builtin_ctzll(full&~sums);int fr[3]={0,m+1,c};sort(fr,fr+3);int r=pl[eid],r2=pl[nU];
    do{int d1=r-fr[0],d2=cz[!s]-fr[1],f=fr[2]-1-cz[sp]-r2;if(d1<0||f<0||d1>=S1[!rho]||f>=S2[sp])continue;
      for(int e=0;e<S2[!s]&&e<12;e++){int d=d2+e;if(d<0||d>=S1[s])continue;if(!lowpair(d1,d,(!rho)==s)||!lowpair(e,f,(!s)==sp))continue;L={(int)u.size(),(int)v.size(),j,i,d1,d,e,f,pl};return true;}
    }while(next_permutation(fr,fr+3));return false;};
  return D.luby(term,60000);}
struct Jump{map<string,JN> T;
  bool solve(const string&u,const string&v,int depth,int CC){string key=u+"|"+v;JN nd;
    if(!u.empty()&&!v.empty())for(int j=0;j<2;j++)for(size_t a=1;a<=u.size();a++)for(size_t b=1;b<=v.size();b++)if(jtry(j,u.substr(0,a),v.substr(v.size()-b),CC,nd.l)){nd.kind=2;T[key]=nd;return true;}
    if(!depth)return false;
    for(int kd=0;kd<2;kd++){if(u.empty()&&kd)break;if(!u.empty()&&v.empty()&&!kd)continue;bool ok=true;for(char c='0';c<'3'&&ok;c++){string U=kd?u:u+c,W=kd?c+v:v;if(!irr(U)||!irr(W))continue;ok=solve(U,W,depth-1,CC);}
      if(ok){nd.kind=kd;T[key]=nd;return true;}}
    return false;}
  long count(const string&k,int&mx){auto&n=T.at(k);if(n.kind==2){mx=max(mx,(int)k.size()-1);return 1;}long r=0;size_t b=k.find('|');string u=k.substr(0,b),v=k.substr(b+1);
    for(char c='0';c<'3';c++){string U=n.kind?u:u+c,W=n.kind?c+v:v;if(irr(U)&&irr(W))r+=count(U+"|"+W,mx);}return r;}
};
