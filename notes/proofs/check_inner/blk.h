// Reader B, INNER: labellings of short words, written from the definition and the joining rule. Shares no code with src/catpos or tools/meet.
// Word: string of 1 (spine node with a leaf) and 0 (bare). Side of step i in the word = i mod 2. A labelling: st[i] = place of step i, le[i] = place of its leaf (-1: none).
// alpha: the places fill both sides and the sums of the two places along the n-1 edges are 0..n-2, once each. Everything found here is a real labelling; "not found" means nothing.
#pragma once
#include <bits/stdc++.h>
using namespace std; typedef uint64_t u64;
#define NEED(c) do{ if(!(c)){ fprintf(stderr,"NEED %s:%d %s\n",__FILE__,__LINE__,#c); abort(); } }while(0)
struct Lab{ vector<int> st,le; };
struct Sz{ int s[2]; int n()const{return s[0]+s[1];} };
inline Sz size_(const string&w){ Sz z{{0,0}}; for(size_t i=0;i<w.size();i++){ z.s[i&1]++; if(w[i]=='1') z.s[!(i&1)]++; } return z; }
inline bool isAlpha(const string&w,const Lab&a){ int L=w.size(); Sz S=size_(w); vector<char> u[2],e(S.n(),0); u[0].assign(S.s[0],0); u[1].assign(S.s[1],0); if((int)a.st.size()!=L||(int)a.le.size()!=L) return false;
  auto put=[&](int s,int x){ if(x<0||x>=S.s[s]||u[s][x]) return false; u[s][x]=1; return true; }; auto sum=[&](int x){ if(x<0||x>S.n()-2||e[x]) return false; e[x]=1; return true; };
  for(int i=0;i<L;i++){ if(!put(i&1,a.st[i])) return false; if(i&&!sum(a.st[i]+a.st[i-1])) return false; if(w[i]=='1'){ if(!put(!(i&1),a.le[i])||!sum(a.st[i]+a.le[i])) return false; } else if(a.le[i]!=-1) return false; } return true; }
inline Lab join(const string&x,const Lab&a,const string&y,const Lab&b,bool xlow){ Sz A=size_(x),B=size_(y); int c=x.size()&1; Lab r; r.st.reserve(x.size()+y.size()); r.le.reserve(x.size()+y.size()); // B's side k is side k^c of the word
  for(size_t i=0;i<x.size();i++){ int s=i&1; r.st.push_back(a.st[i]+(xlow?0:B.s[s^c])); r.le.push_back(a.le[i]<0?-1:a.le[i]+(xlow?0:B.s[!s^c])); }
  for(size_t i=0;i<y.size();i++){ int s=i&1; r.st.push_back(b.st[i]+(xlow?A.s[s^c]:0)); r.le.push_back(b.le[i]<0?-1:b.le[i]+(xlow?A.s[!s^c]:0)); } return r; }
inline Lab insideOut(const string&w,Lab a){ Sz S=size_(w); for(size_t i=0;i<w.size();i++){ a.st[i]=S.s[i&1]-1-a.st[i]; if(a.le[i]>=0) a.le[i]=S.s[!(i&1)]-1-a.le[i]; } return a; }
inline Lab back(Lab a){ reverse(a.st.begin(),a.st.end()); reverse(a.le.begin(),a.le.end()); return a; }
inline string back(string s){ reverse(s.begin(),s.end()); return s; }
#ifndef FULLN
#define FULLN 15
#endif
static const int FULL=FULLN, NE=24;                    // complete search to FULL nodes; tables of the two ends to NE nodes
template<class F> bool searchAll(const string&w,F out){ int L=w.size(); Sz S=size_(w); u64 us[2]={0,0},su=0; Lab a; a.st.assign(L,-1); a.le.assign(L,-1); function<bool(int)> go=[&](int i)->bool{ if(i==L) return out(a); int k=i&1; for(int x=0;x<S.s[k];x++){ if(us[k]>>x&1) continue; int q=i?x+a.st[i-1]:63; if(su>>q&1) continue; us[k]|=1ull<<x; su|=1ull<<q; a.st[i]=x; bool stop=false; if(w[i]=='1'){ for(int y=0;y<S.s[!k]&&!stop;y++) if(!(us[!k]>>y&1)&&!(su>>(x+y)&1)){ us[!k]|=1ull<<y; su|=1ull<<(x+y); a.le[i]=y; stop=go(i+1); us[!k]&=~(1ull<<y); su&=~(1ull<<(x+y)); } } else stop=go(i+1); us[k]&=~(1ull<<x); su&=~(1ull<<q); if(stop) return true; } return false; }; return go(0); }
struct Block3{ int F,V,G; vector<u64> m; u64 at(int a,int c)const{return m[a*V+c];} };
static string key3(const string&w,int v,int lf){ return w+char('A'+v)+char('0'+lf); }
static unordered_map<string,vector<u64>> BASE_E; static unordered_map<string,Block3> BASE_B; // words of at most FULL nodes, complete search, shared, never changed after baseTables()
static void baseTables(){ vector<string> W; function<void(string)> go=[&](string s){ if(s.size()) W.push_back(s); for(char c:{'0','1'}) if((s+c).find("000")==string::npos&&size_(s+c).n()<=FULL) go(s+c); }; go(""); sort(W.begin(),W.end(),[](const string&a,const string&b){ return size_(a).n()>size_(b).n(); });
  #pragma omp parallel for schedule(dynamic,1)
  for(size_t z=0;z<W.size();z++){ const string&w=W[z]; int L=w.size(); Sz S=size_(w); vector<u64> r(S.s[0],0); vector<Block3> B(2*L); for(int k=0;k<2*L;k++){ B[k]={S.s[0],S.s[(k/2+k)&1],S.s[(L-1)&1],{}}; B[k].m.assign(B[k].F*B[k].V,0); }
    searchAll(w,[&](const Lab&a){ u64 q=1ull<<a.st[L-1]; r[a.st[0]]|=q; for(int v=0;v<L;v++){ B[2*v].m[a.st[0]*B[2*v].V+a.st[v]]|=q; if(w[v]=='1') B[2*v+1].m[a.st[0]*B[2*v+1].V+a.le[v]]|=q; } return false; });
    #pragma omp critical
    { BASE_E[w]=r; for(int k=0;k<2*L;k++) if(!(k&1)||w[k/2]=='1') BASE_B[key3(w,k/2,k&1)]=B[k]; } } }
struct Tables{ // one per thread; baseTables() first
  unordered_map<string,vector<u64>> E;            // E[w][p] = places of the last step with the first on p
  typedef Block3 T3; unordered_map<string,T3> B; size_t used=0; // B[w v lf]: (first, v) -> places of the last step
  const vector<u64>& ends(const string&w){ auto b=BASE_E.find(w); if(b!=BASE_E.end()) return b->second; auto it=E.find(w); if(it!=E.end()) return it->second; Sz S=size_(w); int n=S.n(),L=w.size(); vector<u64> r(S.s[0],0); NEED(n>FULL); for(int c=1;c<L;c++){ string x=w.substr(0,c),y=w.substr(c); Sz A=size_(x); const vector<u64> X=ends(x); const vector<u64>&Y=ends(y); int zs=(c-1)&1,us=c&1,ls=(L-1)&1; int P=A.s[zs],Q=S.s[us]-A.s[us]; for(int p=0;p<A.s[0];p++) for(u64 m=X[p];m;m&=m-1){ int z=__builtin_ctzll(m); int d=P-1-z; if(d<Q) r[p]|=Y[d]<<A.s[ls]; d=Q-1-z; if(d>=0) r[p+S.s[0]-A.s[0]]|=Y[d]; } }
    used+=r.size()+8; return E[w]=r; }
  const T3& block(const string&w,int v,int lf){ string k=key3(w,v,lf); auto b=BASE_B.find(k); if(b!=BASE_B.end()) return b->second; auto it=B.find(k); if(it!=B.end()) return it->second; Sz S=size_(w); int L=w.size(),vs=(v+lf)&1,ls=(L-1)&1; NEED(S.s[0]<64&&S.s[1]<64); T3 r{S.s[0],S.s[vs],S.s[ls],{}}; r.m.assign(r.F*r.V,0);
    for(int c=1;c<L;c++){ string x=w.substr(0,c),y=w.substr(c); Sz A=size_(x); int zs=(c-1)&1,us=c&1; int P=A.s[zs],Q=S.s[us]-A.s[us],Bv=S.s[vs]-A.s[vs]; if((v>=c?A.n():S.n()-A.n())>NE) continue;
      if(v>=c){ const T3 Y=block(y,v-c,lf); const vector<u64>&X=ends(x); for(int p=0;p<A.s[0];p++) for(u64 m=X[p];m;m&=m-1){ int z=__builtin_ctzll(m),d=P-1-z; if(d<Q) for(int e=0;e<Y.V;e++) r.m[p*r.V+e+A.s[vs]]|=Y.at(d,e)<<A.s[ls]; d=Q-1-z; if(d>=0) for(int e=0;e<Y.V;e++) r.m[(p+S.s[0]-A.s[0])*r.V+e]|=Y.at(d,e); } }
      else { const T3 X=block(x,v,lf); const vector<u64>&Y=ends(y); for(int p=0;p<X.F;p++) for(int e=0;e<X.V;e++) for(u64 m=X.at(p,e);m;m&=m-1){ int z=__builtin_ctzll(m),d=P-1-z; if(d<Q) r.m[p*r.V+e]|=Y[d]<<A.s[ls]; d=Q-1-z; if(d>=0) r.m[(p+S.s[0]-A.s[0])*r.V+e+Bv]|=Y[d]; } } }
    used+=r.m.size()+20; return B[k]=r; }
  void trim(size_t lim=25000000){ if(used>lim){ E.clear(); B.clear(); used=0; } }
  // the labellings themselves
  Lab endsLab(const string&w,int p,int q){ Sz S=size_(w); int n=S.n(),L=w.size(); Lab o; if(n<=FULL){ NEED(searchAll(w,[&](const Lab&a){ if(a.st[0]!=p||a.st[L-1]!=q) return false; o=a; return true; })); return o; }
    for(int c=1;c<L;c++){ string x=w.substr(0,c),y=w.substr(c); Sz A=size_(x); vector<u64> X=ends(x),Y=ends(y); int zs=(c-1)&1,us=c&1,ls=(L-1)&1; int P=A.s[zs],Q=S.s[us]-A.s[us],dp=S.s[0]-A.s[0]; if(p<A.s[0]) for(u64 m=X[p];m;m&=m-1){ int z=__builtin_ctzll(m),d=P-1-z; if(d<Q&&q>=A.s[ls]&&(Y[d]>>(q-A.s[ls])&1)) return join(x,endsLab(x,p,z),y,endsLab(y,d,q-A.s[ls]),true); } if(p>=dp&&p-dp<A.s[0]) for(u64 m=X[p-dp];m;m&=m-1){ int z=__builtin_ctzll(m),d=Q-1-z; if(d>=0&&(Y[d]>>q&1)) return join(x,endsLab(x,p-dp,z),y,endsLab(y,d,q),false); } } NEED(!"endsLab"); }
  Lab blockLab(const string&w,int v,int lf,int p,int c0,int q){ Sz S=size_(w); int L=w.size(),vs=(v+lf)&1,ls=(L-1)&1; Lab o; if(S.n()<=FULL){ NEED(searchAll(w,[&](const Lab&a){ if(a.st[0]!=p||a.st[L-1]!=q||(lf?a.le[v]:a.st[v])!=c0) return false; o=a; return true; })); return o; }
    for(int c=1;c<L;c++){ string x=w.substr(0,c),y=w.substr(c); Sz A=size_(x); int zs=(c-1)&1,us=c&1; int P=A.s[zs],Q=S.s[us]-A.s[us],dv=S.s[vs]-A.s[vs],dp=S.s[0]-A.s[0]; if((v>=c?A.n():S.n()-A.n())>NE) continue;
      for(int low=0;low<2;low++){ int px=low?p:p-dp,qy=low?q-A.s[ls]:q; if(px<0||px>=A.s[0]||qy<0) continue; int cc=v>=c?(low?c0-A.s[vs]:c0):(low?c0:c0-dv); if(cc<0) continue; u64 X; if(v>=c) X=ends(x)[px]; else { const T3&T=block(x,v,lf); if(cc>=T.V) continue; X=T.at(px,cc); }
        for(u64 m=X;m;m&=m-1){ int z=__builtin_ctzll(m),d=low?P-1-z:Q-1-z; if(d<0||d>=Q) continue; u64 Y; if(v<c) Y=ends(y)[d]; else { const T3&T=block(y,v-c,lf); if(cc>=T.V) continue; Y=T.at(d,cc); } if(!(Y>>qy&1)) continue; Lab a=v>=c?endsLab(x,px,z):blockLab(x,v,lf,px,cc,z),b=v>=c?blockLab(y,v-c,lf,d,cc,qy):endsLab(y,d,qy); return join(x,a,y,b,low); } } } NEED(!"blockLab"); }
};
// ---- the box of a use and Lemma 1 for one window
struct Box{ int g,h,R,O; }; // steps before / after v's step, nodes on v's side / on the other
static const Box BX[5]={{14,14,19,23},{14,14,19,23},{13,13,15,23},{17,17,19,29},{16,16,20,28}}; // uses A B D E F
// known letters outside B, read outward: 1.., or a further bare step after the one or two at the start
inline bool outsideOK(const string&o){ size_t i=0; while(i<o.size()&&o[i]=='0') i++; if(i==0) return !o.empty(); return o.find('0',i)!=string::npos; }
inline bool freeB(const string&b,int v){ for(size_t i=1;i+1<b.size();i++) if(b[i]=='0'&&(int)i!=v) return true; return false; }
// uses (bits) for which the window b with v at step v serves: A first step on place 0,1; B last step on place 0,1; D nothing; E last step at depth 0,1; F first at depth 0,1 and last on place 0,1
inline int serves(Tables&T,const string&b,int v,int lf,int want){ int L=b.size(); if(v<1||v>L-2) return 0; Sz S=size_(b); int vs=(v+lf)&1,g=v,h=L-1-v; int r=0; for(int u=0;u<5;u++) if(want>>u&1&&g<=BX[u].g&&h<=BX[u].h&&S.s[vs]<=BX[u].R&&S.s[!vs]<=BX[u].O) r|=1<<u; if(!r||S.s[vs]<=10||S.s[0]<2||S.s[(L-1)&1]<2) return 0; bool fr=freeB(b,v); if(!fr&&(b[0]=='0'||b[L-1]=='0')) return 0; const auto&t=T.block(b,v,lf); const u64 EV=0x5555555555555555ull;
  for(int u=0;u<5;u++) if(r>>u&1){ int miss=0,cap=fr?1:0; for(int c=7;c<=10&&miss<=cap;c++) for(int pa=0;pa<2;pa++){ u64 m=0; for(int a=pa;a<t.F;a+=2){ if(u==0&&a>1) break; if(u==4&&a<t.F-2) continue; m|=t.at(a,c); } if(u==1||u==4) m&=3; if(u==3) m&=3ull<<(t.G-2); for(int pf=0;pf<2;pf++) if(!(m&(pf?~EV:EV))){ if(!fr){ int D=(S.s[0]-1)*(S.s[1]-1)+pa+pf+((b[v]=='0'&&!lf)?c:0); if(D&1) continue; } miss++; } } if(miss>cap) r&=~(1<<u); } return r; }
