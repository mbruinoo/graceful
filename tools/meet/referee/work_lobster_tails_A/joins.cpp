// samples for (a): random tail words, q >= 12, cut as in the statement, both pieces labelled by search, joined by the rule of SCAN.md 4, result tested from the definition.
// then the step n -> n+8 is done on labellings: the lengthened piece is labelled afresh, the other piece kept.   usage: joins n1 n2 samples seed
#include "common.h"
struct Solver{ const Tree&T; int n; vector<int> pl; u64 occ[2]; vector<char> used; mt19937&rng; long lim,cnt; int left; int newc;
 Solver(const Tree&t,mt19937&r):T(t),n(t.n),rng(r){}
 // place v at x; returns false if clash; log marks
 bool put(int v,int x,int t,vector<int>&mk){ pl[v]=x; occ[T.side[v]]|=1ull<<x; left--; for(int u:T.nb[v]) if(pl[u]>=0){int s=x+pl[u]; if(s<t||s>n-2||used[s]) {return false;} used[s]=1; mk.push_back(s);} return true;}
 void unput(int v,vector<int>&mk){ occ[T.side[v]]&=~(1ull<<pl[v]); pl[v]=-1; left++; for(int s:mk) used[s]=0; mk.clear(); }
 bool rec(int t){ while(t<n-1&&used[t]) t++; if(t==n-1) return left==0; if(++cnt>lim) return false;
  int a0=__builtin_ctzll(~occ[0]), b0=__builtin_ctzll(~occ[1]);
  if(a0<T.S[0]&&a0+T.S[1]-1<t) return false; if(b0<T.S[1]&&b0+T.S[0]-1<t) return false;
  struct C{int v,x,u,y; int key;}; vector<C> c;
  for(int x=0;x<n;x++) if(pl[x]>=0) for(int y:T.nb[x]) if(pl[y]<0){ int z=t-pl[x]; if(z<0||z>=T.S[T.side[y]]||(occ[T.side[y]]>>z&1)) continue; c.push_back({y,z,-1,0,(int)(rng()%100)}); }
  for(auto&e:T.ed) if(pl[e[0]]<0&&pl[e[1]]<0){ int A=T.side[e[0]]==0?e[0]:e[1],B=e[0]^e[1]^A; 
    for(int i=a0;i<T.S[0]&&t-i>=b0;i++) if(!(occ[0]>>i&1)&&t-i<T.S[1]&&!(occ[1]>>(t-i)&1)){ bool near=false; for(int z:{A,B}) for(int u:T.nb[z]) if(pl[u]>=0) near=true; for(int z:{A,B}) for(int u:T.nb[z]) for(int r:T.nb[u]) if(pl[r]>=0) near=true;
      c.push_back({A,i,B,t-i,(near?60:130)+(int)(rng()%100)}); } }
  sort(c.begin(),c.end(),[](const C&a,const C&b){return a.key<b.key;}); if(c.size()>12) c.resize(12);
  for(auto&k:c){ vector<int> m1,m2; bool ok=put(k.v,k.x,t,m1);
    if(ok&&k.u>=0){ if(put(k.u,k.y,t,m2)&&rec(t+1)) return true; unput(k.u,m2); }
    else if(ok&&rec(t+1)) return true;
    unput(k.v,m1); if(cnt>lim) return false; }
  return false; }
 bool run(int p,int q,long lim_,int tries){ assert(T.S[0]<=63&&T.S[1]<=63);
  for(int i=0;i<tries;i++){ pl.assign(n,-1); occ[0]=occ[1]=0; used.assign(n,0); left=n; cnt=0; lim=lim_; vector<int> m; if(!put(T.sp[0],p,0,m)||!put(T.sp.back(),q,0,m)) return false; if(rec(0)) return true; } return false; }
};
map<int,set<string>> TW; bool isTail(const string&w){ int n=nodes(w); auto it=TW.find(n); if(it==TW.end()){ auto v=tailwords(n); it=TW.emplace(n,set<string>(v.begin(),v.end())).first; } return it->second.count(w); }
unordered_map<string,shared_ptr<Tree>> TC; Tree& tr(const string&w){ auto&p=TC[w]; if(!p) p=make_shared<Tree>(w); return *p; }
bool instat(const Tree&T,int p,int q){ int f=T.side[0],l=T.side[T.sp.back()]; int P=T.S[f],Q=T.S[l]; if(p<0||q<0||p>=P||q>=Q) return false; if(f==l&&p==q) return false; int dp=P-1-p,dq=Q-1-q; if(!(min(p,q)<=2||min(dp,dq)<=2)) return false; if(p<4&&q<4) return false; if(dp<4&&dq<4) return false; return true; }
string longer(const string&w){ int bl=0,b=0; for(int s=0;s<(int)w.size();s++) if(w[s]!='1'){ int e=s; while(e+1<(int)w.size()&&w[e+1]!='1'&&w[e+1]!=w[e]) e++; if(e-s+1>bl){bl=e-s+1;b=s;} } string add; for(int k=0;k<4;k++) add+=w[b+k%2]; return w.substr(0,b)+add+w.substr(b); }
struct Cut{ string x,yr; int p,c1,c2,d; };
bool okcut(const Cut&c,int q){ if(!isTail(c.x)||!isTail(c.yr)) return false; Tree&X=tr(c.x),&Y=tr(c.yr); return instat(X,c.p,c.c1)&&instat(Y,c.c2,c.d)&&!excluded(X,c.p,c.c1)&&!excluded(Y,c.c2,c.d)&&(q>15||c.c2<=2||c.d<=2); }
// check that the two sizes and places really give target (w,p,q) by the joining rule
bool fits(const Cut&c,const string&w,int p,int q){ string y(c.yr.rbegin(),c.yr.rend()); if(c.x+y!=w||c.p!=p) return false; Tree&X=tr(c.x); int zs=X.side[X.sp.back()],G=(w.size()-1)&1; return c.c1+c.d==X.S[zs]-1&&c.c2+X.S[G]==q; }

bool lab(const string&w,int p,int q,vector<int>&o,mt19937&g){ Tree T(w); Solver s(T,g); for(long L=300;L<=30000;L*=3) if(s.run(p,q,L,40)){o=s.pl;return true;} return false; }
bool join(const Cut&c,int q,mt19937&g,vector<int>&px,vector<int>&py,int&open){ if(px.empty()&&!lab(c.x,c.p,c.c1,px,g)){open++;return true;} if(py.empty()&&!lab(c.yr,c.c2,c.d,py,g)){open++;return true;} string y(c.yr.rbegin(),c.yr.rend()); Tree X(c.x),YR(c.yr),W(c.x+y); vector<int> P(W.n);
 for(int v=0;v<X.n;v++) P[v]=px[v]; vector<vector<int>> sy(y.size()),sw(W.w.size()); for(int v=0;v<YR.n;v++) sy[YR.step[v]].push_back(v); for(int v=0;v<W.n;v++) sw[W.step[v]].push_back(v);
 for(size_t i=0;i<y.size();i++){ auto&a=sy[y.size()-1-i],&b=sw[c.x.size()+i]; for(size_t z=0;z<a.size();z++) P[b[z]]=py[a[z]]+X.S[W.side[b[z]]]; } return good(W,P,c.p,q)&&graceful(W,P); }
int main(int a,char**v){ int n1=atoi(v[1]),n2=atoi(v[2]),N=atoi(v[3]); mt19937 g(atoi(v[4])); int ok=0,bad=0,open=0; for(int z=0;z<N;z++){ int n=n1+g()%(n2-n1+1); auto W=tailwords(n); string w=W[g()%W.size()]; Tree T(w); int gs=(w.size()-1)&1,p=g()%3,q=12+g()%(T.S[gs]-12); if(excluded(T,p,q)) continue; vector<Cut> cs; for(size_t k=4;k+4<=w.size();k++){ string x=w.substr(0,k); int m=nodes(x); if(m<19||n-m<19) continue; string yr(w.rbegin(),w.rend()-k); if(!isTail(x)||!isTail(yr)) continue; Tree&X=tr(x); int zs=(k-1)&1; for(int d=0;d<X.S[zs];d++){ Cut c{x,yr,p,X.S[zs]-1-d,q-X.S[gs],d}; if(okcut(c,q)&&fits(c,w,p,q)) cs.push_back(c);} }
  if(cs.empty()){ printf("NO CUT %s %d %d\n",w.c_str(),p,q); bad++; continue; } Cut c=cs[g()%cs.size()]; vector<int> px,py; if(!join(c,q,g,px,py,open)) {bad++;continue;} ok++; if(px.empty()||py.empty()) continue;
  Cut e=c; int qq=q; vector<int> ex,ey; if(q<=15){ e.yr=longer(e.yr); ex=px; } else {} if(!join(e,q,g,ex,ey,open)) bad++; Cut f=c; f.x=longer(f.x); f.c1+=4; qq+=4; vector<int> fx,fy=py; if(!join(f,qq,g,fx,fy,open)) bad++; else ok++; }
 printf("joined and tested %d, false %d, piece not labelled in time %d\n",ok,bad,open); }
