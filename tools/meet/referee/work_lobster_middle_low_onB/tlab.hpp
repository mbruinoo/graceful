// labels a piece (at least 19 nodes) for a low or high pair of Statement T; own recursion: short cuts and blocks, small words by search.
#pragma once
#include "lib.hpp"
static void sizes(const string&w,int*s){s[0]=cnt(w,0,0);s[1]=cnt(w,0,1);}
static long labwork=0;static int big=0;
static bool lab(const string&w,int P,int Q,V&out,int depth=0);
static V revplaces(const string&w,const V&pr){ // pr: places of reversed word in its canonical order -> order of w
  int m=w.size();V off(m+1,0);for(int i=0;i<m;i++)off[i+1]=off[i]+w[i]-'0'+1;V out(off[m]);int o=0;
  for(int i=m-1;i>=0;i--){int k=w[i]-'0'+1;for(int j=0;j<k;j++)out[off[i]+j]=pr[o+j];o+=k;}return out;}
static bool cutPrefix(const string&w,int P,int Q,int lx,V&out,int depth){
  int m=w.size();if(lx>=m)return false;string x=w.substr(0,lx),y=w.substr(lx);int ls=(m-1)&1;int sx[2];sizes(x,sx);
  if(P>=sx[0])return false;int Q2=Q-sx[ls];if(Q2<0||nodes(x)<2||nodes(y)<16)return false;
  int zl=(lx-1)&1;bool same=((m-lx-1)&1)==0;
  V ds;for(int d=0;d<min(sx[zl],big?20:9);d++)if(lowpair(d,Q2,same))ds.push_back(d);shuffle(ds.begin(),ds.end(),rng);
  for(int d:ds){Dfs D;D.f.add(x,0,false);D.fix.assign(D.f.N,-1);D.fix[0]=P;int l=D.f.N-(x.back()-'0'+1);int pl=sx[zl]-1-d;if(lx==1){if(pl!=P)continue;}D.fix[l]=pl;
    V px;auto term=[&](V&p,uint64_t){px=p;return true;};if(!D.luby(term,big?20000:4000))continue;
    V py;if(!lab(y,d,Q2,py,depth+1))continue;
    out=px;int first=lx&1;int o=0;for(size_t i=0;i<y.size();i++){int s=(first+i)&1;for(int k=0;k<=y[i]-'0';k++)out.push_back(py[o++]+sx[(s+k)&1]);}
    return true;}
  return false;}
static bool block(const string&w,int P,int Q,int lx,int ly,V&out,int depth){
  int m=w.size();if(lx+ly>=m)return false;string X=w.substr(0,lx),Y=w.substr(m-ly),M=w.substr(lx,m-lx-ly);if(nodes(M)<16)return false;
  int fy=(m-ly)&1;Dfs D;D.f.add(X,0,false);D.f.add(Y,fy,true);D.fix.assign(D.f.N,-1);int c0=D.f.sz[0],c1=D.f.sz[1],cz[2]={c0,c1},c=c0+c1;if(c>(big?30:16))return false;
  int ls=(m-1)&1;if(P>=c0||Q>=cz[ls])return false;D.fix[0]=P;D.fix[D.f.N-(Y.back()-'0'+1)]=Q;
  int nX=nodes(X),eid=nX-(X.back()-'0'+1),sg=(lx-1)&1,v=!fy;int Ms[2]={cnt(M,lx&1,0),cnt(M,lx&1,1)};
  uint64_t full=(1ull<<(c-1))-1;int g=-1,f=-1;V core;
  auto term=[&](V&pl,uint64_t sums){int mm=__builtin_ctzll(full&~sums);for(int u=0;u<2;u++){int E1=u?mm:c-1,E2=u?c-1:mm;g=E1-pl[eid]-cz[!sg];f=E2-pl[nX]-cz[v];
      if(g<0||f<0||g>=Ms[!sg]||f>=Ms[v]||!lowpair(g,f,(!sg)==v))continue;core=pl;return true;}return false;};
  if(!D.luby(term,big?40000:6000))return false;
  V pm;if(!lab(M,g,f,pm,depth+1))return false;
  out.assign(core.begin(),core.begin()+nX);int o=0;for(size_t i=0;i<M.size();i++){int s=(lx+i)&1;for(int k=0;k<=M[i]-'0';k++)out.push_back(pm[o++]+cz[(s+k)&1]);}
  out.insert(out.end(),core.begin()+nX,core.end());return true;}
static bool lab(const string&w,int P,int Q,V&out,int depth){
  int s[2];sizes(w,s);int ls=(w.size()-1)&1;if(P<0||Q<0||P>=s[0]||Q>=s[ls]||(ls==0&&P==Q&&w.size()>1))return false;if(--labwork<0)return false;
  int n=s[0]+s[1];
  if(n<=24){Dfs D;D.f.add(w,0,false);D.fix.assign(D.f.N,-1);D.fix[0]=P;D.fix[D.f.N-(w.back()-'0'+1)]=Q;auto term=[&](V&p,uint64_t){out=p;return true;};if(D.luby(term,60000))return true;if(n<21)return false;}
  string rw(w.rbegin(),w.rend());
  vector<array<int,3>> op;for(int l=1;l<=(big?13:7);l++){op.push_back({0,l,0});op.push_back({1,l,0});for(int k=1;k<=(big?13:6);k++)op.push_back({2,l,k});}
  shuffle(op.begin(),op.end(),rng);stable_sort(op.begin(),op.end(),[](auto&a,auto&b){return (a[0]==2)<(b[0]==2)&&false;});
  for(auto&o:op){if(labwork<0)return false;
    if(o[0]==0){if(cutPrefix(w,P,Q,o[1],out,depth))return true;}
    else if(o[0]==1){ if(ls==0||1){V r;if(cutPrefix(rw,Q,P,o[1],r,depth)){out=revplaces(w,r);return true;}}}
    else if(block(w,P,Q,o[1],o[2],out,depth))return true;}
  return false;}
static bool labT(const string&w,int P,int Q,bool high,V&out){ // the pair is given as places (low) or depths (high)
  if(!lowpair(P,Q,w.size()&1)){printf("ASKED A PAIR THAT IS NOT PROMISED %s %d %d\n",w.c_str(),P,Q);return false;}
  if(nodes(w)<19||(nodes(w)==19&&w=="00120202100")){printf("PIECE TOO SMALL %s\n",w.c_str());return false;}
  bool ok=false;for(int t=0;t<12&&!ok;t++){labwork=3000;ok=lab(w,P,Q,out);}
  if(!ok&&nodes(w)<=34){Dfs D;D.f.add(w,0,false);D.fix.assign(D.f.N,-1);D.fix[0]=P;D.fix[D.f.N-(w.back()-'0'+1)]=Q;auto term=[&](V&p,uint64_t){out=p;return true;};ok=D.luby(term,20000000);}
  if(!ok){big=1;for(int t=0;t<60&&!ok;t++){labwork=300;ok=lab(w,P,Q,out);}big=0;if(!ok)printf("PIECE NOT LABELLED BY MY PROGRAM %s %d %d\n",w.c_str(),P,Q);}
  if(!ok)return false;
  if(high){int s[2];sizes(w,s);int o=0;for(size_t i=0;i<w.size();i++)for(int k=0;k<=w[i]-'0';k++){out[o]=s[(i+k)&1]-1-out[o];o++;}}
  return true;}
