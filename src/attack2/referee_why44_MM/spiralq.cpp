// Referee MM. Fast spiral test (README Spiral Lemma: valid iff shadows = {a,b,e}).
// modes:
//  brute m1 m2           : all spiral deals for m in [m1,m2]: prints "m a b c"
//  direct m1 m2          : same set computed from the definition (O(m) per triple) -- only for small m, to validate the fast test
//  cand file m1 m2       : evaluate candidate file; prints "idx m a b c" for each candidate (P,Q) giving a valid spiral deal at m
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
static int hs[3], nh;
static inline int cntle(int v){int c=0;for(int i=0;i<3;i++) if(hs[i]<=v)c++;return c;}
static inline int xk(int i){ int v=i; for(;;){ int nv=i+cntle(v); if(nv==v) return v; v=nv; } }
// shadow of hole index t given m, holes sorted in hs
static inline int shadowOf(int m,int t){
  int n=m-2; int nlo=(n+1)/2; int h=hs[t];
  int maxLo=xk(nlo-1), minHi=(nlo<n)?xk(nlo):INT_MAX;
  int cl=t, cg=2-t; int f;
  if(h<maxLo){ int j=h-cl; f=xk(n-j); }
  else if(nlo<n && h>minHi){ int j=(m-h)-cg; f=xk(j); }
  else f=maxLo;
  return abs(f-h);
}
static inline bool isdeal(int m,int a,int b,int c){
  if(a<1||b<1||c<1||a>m||b>m||c>m||a==b||a==c||b==c) return false;
  int e=abs(c-b); if(e>=b||e==a||e<1) return false;
  hs[0]=a;hs[1]=b;hs[2]=c; sort(hs,hs+3);
  int sh[3]; for(int t=0;t<3;t++) sh[t]=shadowOf(m,t);
  int tg[3]={a,b,e}; sort(tg,tg+3); sort(sh,sh+3);
  return sh[0]==tg[0]&&sh[1]==tg[1]&&sh[2]==tg[2];
}
static bool directdeal(int m,int a,int b,int c){
  if(a<1||b<1||c<1||a>m||b>m||c>m||a==b||a==c||b==c) return false;
  int e=abs(c-b); if(e>=b||e==a||e<1) return false;
  vector<int> X; for(int x=0;x<=m;x++) if(x!=a&&x!=b&&x!=c) X.push_back(x);
  int n=X.size(); vector<int> p; p.push_back(X[0]); int lo=1,hi=n-1; bool up=true;
  while(lo<=hi){ if(up){p.push_back(X[hi--]);} else {p.push_back(X[lo++]);} up=!up; }
  vector<char> seen(m+1,0); for(int v:p){ if(seen[v]) return false; seen[v]=1;}
  vector<int> ds; for(size_t i=1;i<p.size();i++) ds.push_back(abs(p[i]-p[i-1]));
  for(size_t i=0;i+1<ds.size();i++) if(ds[i]<=ds[i+1]) return false;
  vector<char> ls(m+2,0); for(int d:ds){ if(d<1||d>m||ls[d]) return false; ls[d]=1;}
  for(int d:{a,b,e}){ if(ls[d]) return false; ls[d]=1;}
  for(int d=1;d<=m;d++) if(!ls[d]) return false;
  return true;
}
int main(int argc,char**argv){
  string mode=argv[1];
  if(mode=="brute"||mode=="direct"){
    int m1=atoi(argv[2]),m2=atoi(argv[3]);
    for(int m=m1;m<=m2;m++){
      for(int b=2;b<=m;b++) for(int c=1;c<=m;c++){ if(c==b) continue; int e=abs(c-b); if(e>=b) continue;
        for(int a=1;a<=m;a++){
          bool ok = mode=="brute"? isdeal(m,a,b,c) : directdeal(m,a,b,c);
          if(ok) printf("%d %d %d %d\n",m,a,b,c);
        }}
    }
  } else if(mode=="cand"){
    ifstream f(argv[2]); int m1=atoi(argv[3]),m2=atoi(argv[4]);
    vector<array<ll,7>> C; ll v[7]; while(f>>v[0]>>v[1]>>v[2]>>v[3]>>v[4]>>v[5]>>v[6]){ array<ll,7> r; for(int i=0;i<7;i++) r[i]=v[i]; C.push_back(r);}    
    for(size_t i=0;i<C.size();i++){ auto&r=C[i]; ll den=r[6];
      for(int m=m1;m<=m2;m++){
        ll x[3]; bool ok=true;
        for(int k=0;k<3;k++){ ll nu=r[k]*m+r[3+k]; if(nu%den){ok=false;break;} x[k]=nu/den; }
        if(!ok) continue;
        if(isdeal(m,(int)x[0],(int)x[1],(int)x[2])) printf("%zu %d %lld %lld %lld\n",i,m,x[0],x[1],x[2]);
      }
    }
  }
}
