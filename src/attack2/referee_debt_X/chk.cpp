// Referee X: enumerate all growth placements of spider S_k (k legs of length 2), test each step of the lower bound.
#include <bits/stdc++.h>
using namespace std;
int k,m;
long long nb=0; map<string,long long> fails, tested; long long worstD=0;
vector<array<int,2>> br; // br[i] bracket of length m-i : feet (parent,new) ; first: (0,m)
vector<int> deg; 
bool diamOK(){ // quick prune only via degrees
  int big=0; for(int v=0;v<=m;v++){ if(deg[v]>=3) big++; if(deg[v]>k) return false;} return big<=1;}
void F(const char*s,bool ok){ tested[s]++; if(!ok){ fails[s]++; } }
void analyse(){
  // final spider check
  int cen=-1; for(int v=0;v<=m;v++) if(deg[v]==k) cen=v; // k>=3
  if(cen<0) return;
  for(int v=0;v<=m;v++) if(v!=cen&&deg[v]>2) return;
  // adjacency
  vector<vector<int>> adj(m+1); for(auto&b:br){adj[b[0]].push_back(b[1]);adj[b[1]].push_back(b[0]);}
  // every nbr of centre has degree 2 (and tips degree1)
  for(int v:adj[cen]) if(deg[v]!=2) return;
  nb++;
  int c=cen;
  // debts
  vector<int> used(m+1,0); vector<int> step(m+1,-1); // step at which label placed (length), first bracket both m
  int D=0; vector<int> debt(m+1,0);
  {
    used[br[0][0]]=used[br[0][1]]=1; step[br[0][0]]=step[br[0][1]]=m;
    for(int i=1;i<m;i++){int L=m-i;int a=br[i][0],b=br[i][1];int lo=min(a,b),hi=max(a,b);int c2=0;for(int z=lo+1;z<hi;z++)c2+=used[z];debt[L]=c2;D=max(D,c2);used[b]=1;step[b]=L;}
  }
  worstD=max<long long>(worstD,D);
  // reflect helper later. Compute unused counts after each step
  // state after step L: used iff step[v]>=L
  auto left=[&](int z,int L){int c2=0;for(int v=0;v<z;v++) if(step[v]<L) c2++; return c2;};
  auto right=[&](int z,int L){int c2=0;for(int v=z+1;v<=m;v++) if(step[v]<L) c2++; return c2;};
  // step 1 & 2
  for(int i=1;i<m;i++){int L=m-i;int p=br[i][0],y=br[i][1];int lo=min(p,y),hi=max(p,y);
    int out=0; for(int v=0;v<=m;v++) if((v<lo||v>hi)&&step[v]<L) out++;
    F("1 outside<=D",out<=D);
    if(y>p) F("2 child right: left(p)<=D,right(y)<=D",left(p,L)<=D&&right(y,L)<=D);
    else F("2 child left: right(p)<=D,left(y)<=D",right(p,L)<=D&&left(y,L)<=D);
  }
  // centre-parent brackets
  vector<int> cpL, cpDir; // L, dir (+1 right)
  int cbirth=0;
  for(int i=0;i<m;i++){int L=m-i;int p=br[i][0],y=br[i][1];
    if(i>0 && p==c){cpL.push_back(L);cpDir.push_back(y>p?1:-1);} }
  F("4 centre parent in >=k-1 brackets",(int)cpL.size()>=k-1);
  // step 3
  {int Lr=-1,Ll=-1; bool ok=true;
   for(size_t a=0;a<cpL.size();a++)for(size_t b=0;b<cpL.size();b++) if(cpDir[a]==1&&cpDir[b]==-1){
     int mn=min(cpL[a],cpL[b]); if(mn>2*D+1) ok=false;
     int Lat=mn; // after later step
     if(!(left(c,Lat)<=D&&right(c,Lat)<=D)) ok=false;
     if(!(Lat-1==left(c,Lat)+right(c,Lat))) ok=false; }
   F("3 opposite directions => min<=2D+1 (and sides<=D, sum=L-1)",ok);
   int nr=0,nl=0; for(size_t a=0;a<cpL.size();a++) if(cpL[a]>=2*D+2){ if(cpDir[a]==1)nr++; else nl++; }
   F("3 long centre brackets same direction",nr==0||nl==0);
   if(nl>0&&nr>0) return;
   // reflect if left
   bool refl = (nl>0);
   int Lm=m;
   auto R=[&](int v){return refl? m-v : v;};
   // rebuild reflected structure: positions pos' = R(pos)
   // A = centre-parent steps >=2D+2
   vector<int> A; for(size_t a=0;a<cpL.size();a++) if(cpL[a]>=2*D+2) A.push_back(cpL[a]);
   sort(A.begin(),A.end());
   F("4 |A|>=k-2D-2",(int)A.size()>=k-2*D-2);
   int cc=R(c);
   // reflected step[]: step of label v' = step[R(v')]
   auto stp=[&](int v){return step[R(v)];};
   auto leftR=[&](int z,int L){int c2=0;for(int v=0;v<z;v++) if(stp(v)<L) c2++; return c2;};
   auto rightR=[&](int z,int L){int c2=0;for(int v=z+1;v<=m;v++) if(stp(v)<L) c2++; return c2;};
   // tip of mid at c+L (reflected)
   map<int,int> ell, rr; vector<int> Ap;
   for(int L:A){int x=cc+L; F("4 mid=c+L born right in refl.",x<=m && stp(x)==L);
     if(!(x<=m&&stp(x)==L)) continue;
     F("4 right(x_L)<=D after step L",rightR(x,L)<=D);
     // tip: neighbour of x other than centre
     int tip=-1; for(int u:adj[R(x)]) if(u!=c) tip=R(u);
     int l=stp(tip); F("4 tip placed later (l<L), tip new at step l",l<L && abs(tip-x)==l);
     if(tip>x){ F("5 tip right => l<=2D+1", l<=2*D+1); }
     if(l>=2*D+2){ F("5 l>=2D+2 => tip left",tip<x); ell[L]=l; rr[L]=L-l; F("5 r>0 and tip=c+r",L-l>0&&tip==cc+L-l); Ap.push_back(L);} }
   int n=Ap.size();
   F("5 |A'|>=k-4D-3",n>=k-4*D-3);
   { set<int> s1,s2; for(int L:Ap){s1.insert(ell[L]);s2.insert(rr[L]);} F("5 distinct l, r",(int)s1.size()==n&&(int)s2.size()==n);}
   // step 6
   set<int> Aset(A.begin(),A.end());
   map<int,int> s;
   for(int L:Ap){ int sL=min(rr[L],ell[L]); s[L]=sL; int l=ell[L],r=rr[L];
     int cnt=0; bool inside=true;
     for(int Lp=L-sL+1;Lp<L;Lp++) if(Aset.count(Lp)){cnt++; int pos=cc+Lp; if(!(pos>cc+r&&pos<cc+L)) inside=false; if(!(stp(pos)>l)) inside=false; }
     F("6 counted mids strictly inside and used before step l",inside);
     F("6 (P) #A cap (L-s,L) <=D",cnt<=D);
     // direct debt of bracket at step l <= D (sanity: equals debt[l])
     F("6 debt of tip bracket<=D",debt[l]<=D);
   }
   // step 7
   {bool ok=true; for(int tau=-2;tau<=2*m;tau++){int c2=0; for(int L:Ap) if(tau>L-s[L]&&tau<L) c2++; if(c2>D+1) ok=false;} F("7 each tau in <=D+1 intervals",ok);}
   // step 8
   {long long S=0,S1=0; bool inr=true; for(int L:Ap){S+=s[L];S1+=s[L]-1; if(!(L-s[L]>=1&&L<=2*k)) inr=false;}
    F("8 intervals within (0,2k)",inr);
    F("8 sum(s-1)<=(D+1)(2k-1)",S1<=(long long)(D+1)*(2*k-1));
    bool ok=true; for(int x=0;x<=2*m;x++){int c2=0;for(int L:Ap) if(s[L]<=x)c2++; if(c2>2*x) ok=false;} F("8 #(s<=x)<=2x",ok);
    F("8 sum s>=n^2/4",4*S>=(long long)n*n);
    F("8 n^2/4-n<=(D+1)(2k-1)",(long long)n*n-4*n<=4LL*(D+1)*(2*k-1));
   }
  }
  // final
  { double rhs=4.0*D+5+sqrt(4.0*(D+1)*(2*k-1)+4); F("FINAL k<=4D+5+sqrt(...)",k<=rhs+1e-9);
    F("FINAL D>=? (k-?)",true);}
}
vector<char> usedv; 
void dfs(int L){
  if(L==0){analyse();return;}
  int idx=m-L;
  for(int p=0;p<=m;p++) if(usedv[p]) for(int d=-1;d<=1;d+=2){int y=p+d*L; if(y<0||y>m||usedv[y])continue;
    usedv[y]=1;deg[p]++;deg[y]++;br[idx]={p,y};
    if(diamOK()) dfs(L-1);
    usedv[y]=0;deg[p]--;deg[y]--; }
}
int main(int argc,char**argv){k=atoi(argv[1]);m=2*k;br.assign(m,{0,0});deg.assign(m+1,0);usedv.assign(m+1,0);
  br[0]={0,m};usedv[0]=usedv[m]=1;deg[0]=deg[m]=1;dfs(m-1);
  printf("k=%d builds=%lld maxD(over builds, worst)=%lld\n",k,nb,worstD);
  for(auto&t:tested) printf("  %-62s tested %lld fails %lld\n",t.first.c_str(),t.second,fails[t.first]);
}
