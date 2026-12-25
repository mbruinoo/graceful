// Referee A on INNER3.md: common part. Written from aprime_24dec.md section 1, 2 and SLOPE.md; shares no code with src/catpos.
// Letters: string of '0' (bare) and '1' (leafed). Side of step i = i mod 2 inside the word looked at.
// Places of one side are kept in 64-bit masks (sides checked to be <= 64); sums are kept in byte arrays.
#pragma once
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;
typedef uint64_t u64; typedef uint32_t u32; typedef unsigned char u8;
#define CHECK(c) do{ if(!(c)){ fprintf(stderr,"CHECK %s:%d %s\n",__FILE__,__LINE__,#c); abort(); } }while(0)
static const int NT=25;
static thread_local int PEN=0; // extra threshold for pieces above NT nodes, only for measuring how much room there is
inline int mu(int m){ return 26*m/100-3+PEN; }
struct Two{ int s[2]; int n()const{return s[0]+s[1];} };
inline Two sizes(const char*w,int L){ Two r{{0,0}}; for(int i=0;i<L;i++){ r.s[i&1]++; if(w[i]=='1') r.s[!(i&1)]++; } return r; }
inline bool no3(const string&w){ return w.find("000")==string::npos; }
// parity rule (aprime section 2): is the demand (first on p, last on q) allowed? -1 = place not asked for (then that end is unknown)
inline bool allowed(const char*w,int L,const Two&S,int p,int q){
  int side1=(L-1)&1; int f1=-1,f2=-1; // forced places of step 1 and step L-2
  if(L>=3){ if(w[0]=='0'&&p>=0){ if(p==0) f1=0; else if(p==S.s[0]-1) f1=S.s[1]-1; }
            if(w[L-1]=='0'&&q>=0){ int ns=!side1; if(q==0) f2=0; else if(q==S.s[side1]-1) f2=S.s[ns]-1; } }
  int D=((S.s[0]-1)&1)&((S.s[1]-1)&1);
  for(int i=0;i<L;i++){ int deg=(i>0)+(i<L-1)+(w[i]=='1'); if(deg!=2) continue; int x=-1; if(i==0) x=p; else if(i==L-1) x=q; else { if(i==1&&f1>=0) x=f1; if(i==L-2&&f2>=0) x=f2; } if(x<0) return true; D^=x&1; }
  return D==0; }
// what the text may use for a middle piece: A'-26 and its three images (inside out, read backwards)
inline bool claimA(const char*w,int L,const Two&S,int p,int q){ int n=S.n(); if(n<17) return false; int F=S.s[0],G=S.s[(L-1)&1]; if(p<0||q<0||p>=F||q>=G) return false; int th=n<=38?4:mu(n);
  auto one=[&](int a,int A,int b,int B){ return (a<=1&&b>=th)||(a>=A-2&&B-1-b>=th); };
  return (one(p,F,q,G)||one(q,G,p,F))&&allowed(w,L,S,p,q); }
// Statement N, 18 nodes or more: last step on q, first step free. zero-one^k: even places only
inline bool zo(const char*w,int L){ if(w[0]!='0') return false; for(int i=1;i<L;i++) if(w[i]!='1') return false; return true; }
inline bool oz(const char*w,int L){ if(w[L-1]!='0') return false; for(int i=0;i<L-1;i++) if(w[i]!='1') return false; return true; }
struct Table{ // rows: for each first place the mask of last places; labellings FOUND (complete to 14 nodes, joins above, A'-26 and N added)
  vector<int> at; vector<u32> r; 
  static u32 key(const char*w,int L){ u32 k=1; for(int i=0;i<L;i++) k=k<<1|(w[i]=='1'); return k; }
  const u32* row(const char*w,int L)const{ int a=at[key(w,L)]; CHECK(a>=0); return &r[a]; }
  static void complete(const string&w,const Two&S,u32*M){ int L=w.size(),n=S.n(); u8 us[2][64]={},su[64]={}; int p0=0;
    function<void(int,int)> go=[&](int i,int pr){ if(i==L){ M[p0]|=1u<<pr; return; } int k=i&1; for(int x=0;x<S.s[k];x++){ if(us[k][x]||(i&&su[x+pr])) continue; if(!i)p0=x; us[k][x]=1; if(i)su[x+pr]=1;
        if(w[i]=='1'){ for(int y=0;y<S.s[!k];y++) if(!us[!k][y]&&!su[x+y]){ us[!k][y]=1;su[x+y]=1; go(i+1,x); us[!k][y]=0;su[x+y]=0; } } else go(i+1,x);
        us[k][x]=0; if(i)su[x+pr]=0; } }; go(0,0); (void)n; }
  void build(){ at.assign(1<<26,-1); vector<vector<string>> W(NT+1); function<void(string&,int)> gen=[&](string&s,int n){ if(n) W[n].push_back(s); for(int c=0;c<2;c++) if(n+1+c<=NT){ if(!c&&s.size()>=2&&s[s.size()-1]=='0'&&s[s.size()-2]=='0') continue; s.push_back('0'+c); gen(s,n+1+c); s.pop_back(); } }; string s; gen(s,0);
    for(int n=1;n<=NT;n++) for(auto&w:W[n]){ at[key(w.data(),w.size())]=r.size(); r.resize(r.size()+sizes(w.data(),w.size()).s[0]); }
    for(int n=1;n<=NT;n++){
      #pragma omp parallel for schedule(dynamic,64)
      for(size_t z=0;z<W[n].size();z++){ const string&w=W[n][z]; int L=w.size(); Two S=sizes(w.data(),L); u32*M=&r[at[key(w.data(),L)]]; int F=S.s[0],ls=(L-1)&1,G=S.s[ls]; if(n<=14){ complete(w,S,M); continue; }
        for(int c=1;c<L;c++){ Two A=sizes(w.data(),c); int zs=(c-1)&1,us=c&1; int Bu=S.s[us]-A.s[us]; const u32*X=row(w.data(),c),*Y=row(w.data()+c,L-c); 
          for(int p=0;p<A.s[0];p++) for(u32 m=X[p];m;m&=m-1){ int pz=__builtin_ctz(m); int u=A.s[zs]-1-pz; if(u<Bu) M[p]|=Y[u]<<A.s[ls]; u=Bu-1-pz; if(u>=0) M[p+S.s[0]-A.s[0]]|=Y[u]; } }
        for(int p=0;p<F;p++) for(int q=0;q<G;q++) if(claimA(w.data(),L,S,p,q)) M[p]|=1u<<q; } } }
  u32 last(const char*w,int L)const{ Two S=sizes(w,L); const u32*R=row(w,L); u32 m=0; for(int p=0;p<S.s[0];p++) m|=R[p]; if(S.n()>=18&&L>1) for(int q=0;q<S.s[(L-1)&1];q++) if(!zo(w,L)||!(q&1)) m|=1u<<q; return m; }
};
static Table TB;
// block round v: labellings found, as (place of first step, place of v, place of last step). Complete to EXN nodes, joins with the table above that.
struct Trip{ int F,V,G; vector<u64> m; u64&at(int a,int c){ return m[a*V+c]; } u64 at(int a,int c)const{ return m[a*V+c]; } };
static int EXN=11;
// every block of at most N nodes, complete search, one pass a word for all v and both kinds; shared by all threads (read only afterwards)
static unordered_map<string,Trip> CB; static int CBN=0;
static void completeBlocks(int N){ vector<string> W; function<void(string&,int)> gen=[&](string&s,int n){ if(n) W.push_back(s); for(int c=0;c<2;c++) if(n+1+c<=N){ s.push_back('0'+c); if(no3(s)) gen(s,n+1+c); s.pop_back(); } }; string s0; gen(s0,0); sort(W.begin(),W.end(),[](const string&a,const string&b){ Two x=sizes(a.data(),a.size()),y=sizes(b.data(),b.size()); return x.n()>y.n(); });
  #pragma omp parallel for schedule(dynamic,1)
  for(size_t z=0;z<W.size();z++){ const string&w=W[z]; int L=w.size(); Two S=sizes(w.data(),L); vector<Trip> T(2*L); for(int v=0;v<L;v++) for(int lf=0;lf<=(w[v]=='1');lf++){ Trip&q=T[2*v+lf]; q.F=S.s[0]; q.V=S.s[(v&1)^lf]; q.G=S.s[(L-1)&1]; q.m.assign(q.F*q.V,0); }
    u8 us[2][32]={},su[40]={}; int st[32],le[32]; function<void(int)> go=[&](int i){ if(i==L){ for(int v=0;v<L;v++){ T[2*v].at(st[0],st[v])|=1ull<<st[L-1]; if(w[v]=='1') T[2*v+1].at(st[0],le[v])|=1ull<<st[L-1]; } return; } int k=i&1; for(int x=0;x<S.s[k];x++){ if(us[k][x]||(i&&su[x+st[i-1]])) continue; st[i]=x; us[k][x]=1; if(i)su[x+st[i-1]]=1; if(w[i]=='1'){ for(int y=0;y<S.s[!k];y++) if(!us[!k][y]&&!su[x+y]){ us[!k][y]=1;su[x+y]=1;le[i]=y; go(i+1); us[!k][y]=0;su[x+y]=0; } } else go(i+1); us[k][x]=0; if(i)su[x+st[i-1]]=0; } }; go(0);
    #pragma omp critical
    for(int v=0;v<L;v++) for(int lf=0;lf<=(w[v]=='1');lf++) CB[w+char(65+v)+char('0'+lf)]=T[2*v+lf]; } CBN=N; }
struct Blocks{ unordered_map<string,Trip> mem; size_t used=0;
  const Trip& get(const string&w,int v,int lf){ string k=w+char(65+v)+char('0'+lf); { auto g=CB.find(k); if(g!=CB.end()) return g->second; } auto it=mem.find(k); if(it!=mem.end()) return it->second; int L=w.size(); Two S=sizes(w.data(),L); CHECK(S.s[0]<=64&&S.s[1]<=64); int vs=(v&1)^lf; Trip T; T.F=S.s[0];T.V=S.s[vs];T.G=S.s[(L-1)&1]; T.m.assign(T.F*T.V,0); int n=S.n();
    if(n<=EXN){ u8 us[2][64]={},su[64]={}; int pv=0,p0=0; function<void(int,int)> go=[&](int i,int pr){ if(i==L){ T.at(p0,pv)|=1ull<<pr; return; } int k=i&1; for(int x=0;x<S.s[k];x++){ if(us[k][x]||(i&&su[x+pr])) continue; if(!i)p0=x; if(i==v&&!lf)pv=x; us[k][x]=1; if(i)su[x+pr]=1;
        if(w[i]=='1'){ for(int y=0;y<S.s[!k];y++) if(!us[!k][y]&&!su[x+y]){ us[!k][y]=1;su[x+y]=1; if(i==v&&lf)pv=y; go(i+1,x); us[!k][y]=0;su[x+y]=0; } } else go(i+1,x); us[k][x]=0; if(i)su[x+pr]=0; } }; go(0,0); }
    else for(int c=1;c<L;c++){ Two A=sizes(w.data(),c),B{{S.s[0]-A.s[0],S.s[1]-A.s[1]}}; int zs=(c-1)&1,us=c&1,ls=(L-1)&1; bool right=v>=c; if((right?A.n():B.n())>NT) continue;
      if(right){ const Trip Y=get(w.substr(c),v-c,lf); const u32*X=TB.row(w.data(),c); for(int u=0;u<Y.F;u++) for(int cc=0;cc<Y.V;cc++){ u64 f=Y.at(u,cc); if(!f) continue; int pz=A.s[zs]-1-u; if(pz>=0) for(int p=0;p<A.s[0];p++) if(X[p]>>pz&1) T.at(p,cc+A.s[vs])|=f<<A.s[ls]; pz=B.s[us]-1-u; if(pz>=0&&pz<A.s[zs]) for(int p=0;p<A.s[0];p++) if(X[p]>>pz&1) T.at(p+B.s[0],cc)|=f; } }
      else { const Trip X=get(w.substr(0,c),v,lf); const u32*Y=TB.row(w.data()+c,L-c); for(int p=0;p<X.F;p++) for(int cc=0;cc<X.V;cc++) for(u64 m=X.at(p,cc);m;m&=m-1){ int pz=__builtin_ctzll(m); int u=A.s[zs]-1-pz; if(u<B.s[us]) T.at(p,cc)|=(u64)Y[u]<<A.s[ls]; u=B.s[us]-1-pz; if(u>=0) T.at(p+B.s[0],cc+B.s[vs])|=(u64)Y[u]; } } }
    used+=T.m.size()+20; return mem[k]=T; }
};
