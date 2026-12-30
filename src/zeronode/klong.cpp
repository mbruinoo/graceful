// The k longest edges. A "choice" puts the lengths N, N-1, .., N-k+1 (N = n-1) on k edges with numbers on their ends
// (N-1 always as (0,N-1); x -> N-x gives the other case). For every choice in every tree read, is there a graceful labelling?
// g++ -O3 -march=native -o klong klong.cpp ; ./klong k [minNonLeaf] [sample] < trees   (line: n p1 .. p_{n-1})
// INNER=1: only choices whose longest edge joins two non-leaf nodes.
// Out: "H n nonleaf | parents | node=number .." for choices the search did not settle (hand these to settle_k.py);
// at the end "S nonleaf choices parity unsettled" and totals.  A found labelling is checked before it counts.
#include <bits/stdc++.h>
using namespace std; typedef uint64_t u;
int n,N,K; vector<int> A[64]; int lab[64]; u usedL,usedD; long nodes,lim; mt19937 rng(1);
bool set_(int v,int x){ if(usedL>>x&1) return false; u d=usedD; for(int w:A[v]) if(lab[w]>=0){ int l=abs(x-lab[w]); if(d>>l&1) return false; d|=1ull<<l; }
  usedD=d; usedL|=1ull<<x; lab[v]=x; return true; }
bool go(int l){ while(l>0 && usedD>>l&1) l--; if(!l) return true; if(++nodes>lim) return false;
  struct C{int v,x,w,y;}; C c[512]; int m=0;
  for(int v=0;v<n;v++) if(lab[v]<0){ bool leaf=A[v].size()==1; int p=-1,cnt=0; for(int w:A[v]) if(lab[w]>=0){p=w;cnt++;} if(!cnt) continue;
    if(leaf){ bool dup=false; for(int t=0;t<v;t++) if(lab[t]<0&&A[t].size()==1&&A[t][0]==p){dup=true;break;} if(dup) continue; }
    for(int w:A[v]) if(lab[w]>=0) for(int x:{lab[w]+l,lab[w]-l}) if(x>=0&&x<=N&&!(usedL>>x&1)&&m<500) c[m++]={v,x,-1,0}; }
  shuffle(c,c+m,rng);
  int first=m;
  for(int v=0;v<n;v++) if(lab[v]<0) for(int w:A[v]) if(lab[w]<0){ bool near=false; for(int t:A[v]) near|=lab[t]>=0; for(int t:A[w]) near|=lab[t]>=0; if(near&&l>n/2) continue;
    for(int x=0;x+l<=N;x++) if(!(usedL>>x&1)&&!(usedL>>(x+l)&1)&&m<512) c[m++]={v,x,w,x+l}; }
  shuffle(c+first,c+m,rng);
  for(int i=0;i<m;i++){ u L=usedL,D=usedD; bool ok=set_(c[i].v,c[i].x); if(ok&&c[i].w>=0) ok=set_(c[i].w,c[i].y);
    if(ok && (usedD>>l&1) && go(l-1)) return true;
    usedL=L; usedD=D; lab[c[i].v]=-1; if(c[i].w>=0) lab[c[i].w]=-1; if(nodes>lim) return false; }
  return false; }
bool solve(){ int fix[64]; memcpy(fix,lab,sizeof lab); u L=usedL,D=usedD;
  for(int r=0;r<60;r++){ nodes=0; lim=r<40?20*n:400*n; if(go(N)){ // check
        u a=0,b=0; for(int v=0;v<n;v++){ assert(lab[v]>=0); a|=1ull<<lab[v]; for(int w:A[v]) if(w<v) b|=1ull<<abs(lab[v]-lab[w]); }
        assert(__builtin_popcountll(a)==n && __builtin_popcountll(b)==N); memcpy(lab,fix,sizeof lab); usedL=L; usedD=D; return true; }
    memcpy(lab,fix,sizeof lab); usedL=L; usedD=D; }
  return false; }
bool parity(){ int se=0,so=0; bool ae=true,ao=true; for(int v=0;v<n;v++){ bool ev=A[v].size()%2==0; if(lab[v]<0){ (ev?ae:ao)=false; } else (ev?se:so)+=lab[v]; }
  return (ae && se%2) || (ao && (n*N/2-so)%2); }
int main(int argc,char**argv){ K=atoi(argv[1]); int minm=argc>2?atoi(argv[2]):0; int sample=argc>3?atoi(argv[3]):0;
  map<int,array<long,3>> S; string line; long trees=0; mt19937 pick(7);
  while(getline(cin,line)){ stringstream s(line); if(!(s>>n)) continue; N=n-1; for(int i=0;i<n;i++) A[i].clear(); vector<int> par;
    for(int i=1,p;i<n;i++){ s>>p; par.push_back(p); A[i].push_back(p); A[p].push_back(i); }
    int nl=0; for(int i=0;i<n;i++) nl+=A[i].size()>1; if(nl<minm) continue; trees++;
    set<vector<int>> ch; for(int i=0;i<n;i++) lab[i]=-1; usedL=usedD=0;
    function<void(int)> rec=[&](int j){ if(j==K){ ch.insert(vector<int>(lab,lab+n)); return; } int l=N-j; if(usedD>>l&1){ return; }
      for(int i=0;i+l<=N;i++){ if(j<2&&i>0) continue; int a=i,b=i+l; int pa=-1,pb=-1; for(int v=0;v<n;v++){ if(lab[v]==a)pa=v; if(lab[v]==b)pb=v; }
        auto put=[&](int v,int x,int w,int y){ u L=usedL,D=usedD; bool ok=set_(v,x); if(ok&&w>=0) ok=set_(w,y); if(ok&&(usedD>>l&1)) rec(j+1);
          usedL=L; usedD=D; if(lab[v]==x&&!(L>>x&1)) lab[v]=-1; if(w>=0&&!(L>>y&1)&&lab[w]==y) lab[w]=-1; };
        if(pa>=0&&pb>=0) continue;
        if(pa>=0){ for(int w:A[pa]) if(lab[w]<0) put(w,b,-1,0); }
        else if(pb>=0){ for(int w:A[pb]) if(lab[w]<0) put(w,a,-1,0); }
        else for(int v=0;v<n;v++) if(lab[v]<0) for(int w:A[v]) if(lab[w]<0) put(v,a,w,b); } };
    rec(0);
    vector<vector<int>> list(ch.begin(),ch.end()); if(sample && (int)list.size()>sample){ shuffle(list.begin(),list.end(),pick); list.resize(sample); }
    if(getenv("INNER")){ vector<vector<int>> t; for(auto&c:list){ bool ok=true; for(int i=0;i<n;i++) if((c[i]==0||c[i]==N)&&A[i].size()==1) ok=false; if(ok) t.push_back(c); } list=t; }
    for(auto&c:list){ usedL=usedD=0; for(int i=0;i<n;i++) lab[i]=-1; bool ok=true; for(int i=0;i<n;i++) if(c[i]>=0) ok&=set_(i,c[i]); assert(ok);
      S[nl][0]++; if(parity()){ S[nl][1]++; continue; }
      if(!solve()){ S[nl][2]++; printf("H %d %d |",n,nl); for(int p:par) printf(" %d",p); printf(" |"); for(int i=0;i<n;i++) if(c[i]>=0) printf(" %d=%d",i,c[i]); puts(""); fflush(stdout); } } }
  for(auto&[m,a]:S) printf("S %d %ld %ld %ld\n",m,a[0],a[1],a[2]); printf("T trees %ld\n",trees); }
