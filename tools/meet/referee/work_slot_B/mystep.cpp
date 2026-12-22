// Referee B: the induction step, own code. Reads a word letter by letter. Memory: last letters (<=11 nodes), for every cut the pairs
// D[s]=set of depths (x on slot s<4 of a chain of rings of <=12 nodes, last node at depth e<8), phi (cap PC), g=beta-phi (cap GC, only start B).
// At the cut where x's colour reaches T: look for a later cut after an F node, option (a,b): T'=phi+a, R'=R-b (start B), T'=T+a, R'=R-b (start F).
// Tested NUMERICALLY for each phi in {exact} or, when capped, for every phi=PC..PC+47 and every R=T..T+phi+90. Needed 1<=T'<=R', 2T'!=R'+1, R'>=10.
#include "lines.h"
const int PC=13,GC=8,E=12; typedef array<unsigned char,4> D4; map<string,array<unsigned char,8>> R;
struct St{string w;vector<D4>D;int p,g;bool f;}; // f: next letter is an F node
string key(const St&s,bool F){string k=s.w;k+=s.f?'F':'B';k+=char(65+s.p);if(!F)k+=char(65+s.g);for(auto&d:s.D)k.append((char*)d.data(),4);return k;}
St nxt(const St&s,int a){St r=s;r.w+=char('0'+a);D4 d{};int n=0;for(int i=r.w.size()-1;i>=0;i--){n+=1+r.w[i]-'0';if(n>E)break;auto&t=R.at(r.w.substr(i));for(int z=0;z<4;z++)for(int e=0;e<8;e++)if(s.D[i][z]>>e&1)d[z]|=t[e];}
 r.D.push_back(d);if(s.f){r.p=min(PC,s.p+1);r.g=s.g+a-1;}else r.g=s.g+1;if(r.p>=PC)r.g=min(r.g,GC);r.f=!s.f;while(nn(r.w)>=E){r.w.erase(0,1);r.D.erase(r.D.begin());}return r;}
struct O{int a,b,k;bool operator<(const O&o)const{return tie(k,a,b)<tie(o.k,o.a,o.b);}}; // k=0: T'=base+a ; k=1: T'=a (chip not turned)
int main(){vector<string>all;words(E,2,all);vector<array<unsigned char,8>>v(all.size());
#pragma omp parallel for schedule(dynamic,1)
 for(size_t i=0;i<all.size();i++){Lines L(all[i]);for(int s=0;s<8;s++)v[i][s]=L.T[s]&255;}
 for(size_t i=0;i<all.size();i++)R[all[i]]=v[i]; printf("rings %zu\n",all.size());
#pragma omp parallel for
 for(int F=0;F<2;F++){St s0;s0.D={D4{1,2,4,8}};s0.p=s0.g=0;s0.f=F;vector<St>Q={s0};unordered_set<string>seen={key(s0,F)};long cases=0,bad=0;int worst=0,look=0,maxb=0;map<vector<int>,int>memo;
  for(size_t h=0;h<Q.size();h++){St s=Q[h];for(int a=0;a<=(s.f?2:0);a++){St t=nxt(s,a);int zs=F?(s.f?1:0):(s.f?a:1);
    for(int z=0;z<zs;z++){int phi=s.p+(s.f?1:0);bool ex=phi<PC;int gg=s.g+(s.f?a-1:1)-z; // beta reaches T: beta at this cut = T+z ; T=phi+gg (B), T=phi (F)
     int T0=F?phi:phi+gg;int DL=ex&&T0<=4?12:6;
     auto worstbad=[&](const set<O>&o)->int{ // -1 ok; else largest T+R uncovered; 9999 if capped phi fails
      vector<int>k={ex?phi:PC,ex?1:0,F?0:gg};for(auto&x:o){k.push_back(x.a);k.push_back(x.b);k.push_back(x.k);}auto it=memo.find(k);if(it!=memo.end())return it->second;int wb=-1;
      for(int p=ex?phi:PC;p<=(ex?phi:PC+47);p++){int T=F?p:p+gg;for(int r=T;r<=T+p+90;r++){bool ok=false;for(auto&x:o){int Tn=x.k?x.a:p+x.a,Rn=r-x.b;if(Tn>=1&&Tn<=Rn&&2*Tn!=Rn+1&&Rn>=10){ok=true;break;}}if(!ok)wb=max(wb,ex?T+r:9999);}}
      return memo[k]=wb;};
     function<void(const St&,int,int,int,set<O>,int)>go=[&](const St&u,int dx,int dp,int db,set<O>o,int dep){ // dx: count of x's colour minus T ; dp: F nodes since ; db: beta nodes since
      if(!u.f){auto&d=u.D.back(); if(dx<4)for(int e=0;e<8;e++)if(d[dx]>>e&1)o.insert(F?O{dx-e,db,0}:O{dp-e,db,0});
       if(ex&&T0<=4)for(int e=0;e<8;e++)if(d[T0-1]>>e&1)o.insert({e+1,db,1});}
      int wb=(dep<DL&&u.f)?0:worstbad(o); if(wb<0||dep==DL){cases++;look=max(look,dep);if(wb>=0){bad++;worst=max(worst,wb);}for(auto&x:o)maxb=max(maxb,x.b);return;}
      for(int b=0;b<=(u.f?2:0);b++)go(nxt(u,b),dx+(F?(u.f?1:0):(u.f?b:1)),dp+(u.f?1:0),db+(u.f?b:1),o,dep+1);};
     go(t,F?0:z,0,F?0:z,{},0);}
    string k=key(t,F);if(seen.insert(k).second)Q.push_back(t);}}
#pragma omp critical
  {printf("start %c: states %zu cases %ld uncovered %ld, largest uncovered T+R %d, look-ahead %d, largest R-R' %d\n",F?'F':'B',Q.size(),cases,bad,worst,look,maxb);fflush(stdout);}}}
