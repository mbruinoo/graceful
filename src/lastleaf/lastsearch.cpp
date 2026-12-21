// lastsearch.cpp: src/pairrule/bigsearch.cpp with a prescribed LAST leaf.
// env X=v (required): the leaf v may only be added by the last move of the chain;
// env LAST=T: the last move must be a T2 insert of v; LAST=A (default): T2 insert of v, or an N move with v as one of
// its two leaves. Everything else as in bigsearch (with STARTS=-1 and a cap never hit the answer is exhaustive).
// stdin: one tree per line, edges "a-b a-b ..." (vertices 0..n-1). argv: MODE CAP [STARTS] [SEED]
//   MODE letters: T (T2 only), D (N pairs with different parents), M (every N pair diametral in the new tree),
//                 1 (at most one N move), - (plain T2 + N)
//   STARTS: number of start edges tried (centre edge first, then random), each with the full cap; -1 = every start edge
//           up to symmetry (with a cap that is never hit this is an exhaustive decision).
//   env MINDIST=d: every N pair at tree distance >= d; env NBUD=b: at most b N moves (the count is part of the state)
// output per tree: n, found (1/0), nodes used, number of N moves on the chain found.
#include <bits/stdc++.h>
using namespace std;
int MINDIST=0, NBUD=1000; int n; vector<vector<int>> A; vector<pair<int,int>> TE; string MODE; bool fT,fD,fM,f1; long CAP; mt19937 rng;
vector<unsigned long long> rh; // rooted hash of child c below parent p: key c*n+p (computed lazily)
map<long,unsigned long long> RH;
unsigned long long rootedHash(int c,int p){ long key=(long)c*n+p; auto it=RH.find(key); if(it!=RH.end()) return it->second;
  vector<unsigned long long> ch; for(int y:A[c]) if(y!=p) ch.push_back(rootedHash(y,c)); sort(ch.begin(),ch.end());
  unsigned long long h=1469598103934665603ULL; for(auto x:ch){ h^=x+0x9e3779b97f4a7c15ULL+(h<<6)+(h>>2); h*=1099511628211ULL; } h^=ch.size()*0x632be59bd9b4e019ULL; RH[key]=h; return h; }
struct St { vector<int> at; vector<int> pos; int nN; };
long nodes; unordered_set<unsigned long long> dead;
unsigned long long stHash(const St&s){ unsigned long long h=1, h2=1; int m=s.at.size(); for(int i=0;i<m;i++){ h=h*1000003ULL+s.at[i]+1; h2=h2*1000003ULL+s.at[m-1-i]+1; } return min(h,h2) ^ (NBUD<1000? (unsigned long long)(s.nN+1)*0x9e3779b97f4a7c15ULL : 0ULL); }
// placed edges as (a,b) slots
void brackets(const St&s,vector<pair<int,int>>&B){ B.clear(); for(auto&e:TE){ int a=s.pos[e.first], b=s.pos[e.second]; if(a>=0&&b>=0) B.push_back({min(a,b),max(a,b)}); } }
int XV=-1; char LASTM='A'; int CTX=0; // CTX: 0 = T2 insert, 1 = N move
vector<int> unplacedKids(const St&s,int v){ vector<int> r; set<unsigned long long> hs; int m=s.at.size();
  for(int y:A[v]) if(s.pos[y]<0){
    if(y==XV){ bool ok = CTX==0 ? (m==n-1) : (LASTM=='A' && (m==n-2 || m==n-1)); if(!ok) continue; }
    else if(XV>=0 && s.pos[XV]<0 && ((CTX==0 && m==n-1) || (CTX==1 && m>=n-1))) continue; auto h=rootedHash(y,v); if(hs.insert(h).second) r.push_back(y);} return r; }
St insertV(const St&s,int g,int v){ St t=s; t.at.insert(t.at.begin()+g,v); for(size_t i=g;i<t.at.size();i++) t.pos[t.at[i]]=i; return t; }
int distIn(const St&s,int a,int b,int&diam){ // distance a-b in placed subtree and its diameter
  auto bfs=[&](int src){ vector<int> d(n,-1); d[src]=0; vector<int> q={src}; for(size_t i=0;i<q.size();i++) for(int y:A[q[i]]) if(s.pos[y]>=0&&d[y]<0){d[y]=d[q[i]]+1;q.push_back(y);} return d; };
  auto da=bfs(a); int far=a; for(int v=0;v<n;v++) if(da[v]>da[far]) far=v; auto df=bfs(far); diam=*max_element(df.begin(),df.end()); return da[b]; }
void moves(const St&s,vector<St>&out){
  int m=s.at.size(); vector<pair<int,int>> B; brackets(s,B);
  vector<int> k(m+1,0), mn(m+1,INT_MAX); for(auto&b:B) for(int g=b.first+1; g<=b.second; g++){ k[g]++; mn[g]=min(mn[g],b.second-b.first); }
  for(int g=0;g<=m;g++){ if(k[g]>0 && mn[g]!=m-k[g]) continue;
    int d=m-k[g];
    for(int p: {g-d, g+d-1}) if(p>=0&&p<m){ if(p<g && g-p!=d) continue; if(p>=g && p+1-g!=d) continue;
      CTX=0; for(int c: unplacedKids(s,s.at[p])){ St t=insertV(s,g,c); out.push_back(t); } }
    if(fT) continue; if(f1 && s.nN>=1) continue; if(s.nN>=NBUD) continue;
    int D=m-1-k[g]; if(D<1) continue;
    for(int p: {g-D, g+D-1}) if(p>=0&&p<m){ if(p<g && g-p!=D) continue; if(p>=g && p+1-g!=D) continue;
      CTX=1; for(int c1: unplacedKids(s,s.at[p])){ St t=insertV(s,g,c1); int m1=m+1;
        vector<pair<int,int>> B1; brackets(t,B1);
        vector<int> kl(m1+2,0), kd(m1+2,0), ko(m1+2,0); int nlong=0;
        for(auto&b:B1){ int L=b.second-b.first; vector<int>&arr = L>=D+2? kl : (L==D? kd : ko); if(L>=D+2) nlong++; arr[b.first+1]++; arr[b.second+1]--; }
        int cl=0,cd=0,co=0;
        for(int g2=0; g2<=m1; g2++){ cl+=kl[g2]; cd+=kd[g2]; co+=ko[g2]; if(!(cl==nlong && cd==1 && co==0)) continue;
          int e=D+2;
          for(int q: {g2-e, g2+e-1}) if(q>=0&&q<m1){ if(q<g2 && g2-q!=e) continue; if(q>=g2 && q+1-g2!=e) continue;
            int par2=t.at[q]; int par1=s.at[p]; if(fD && par2==par1) continue;
            CTX=1; for(int c2: unplacedKids(t,par2)){ if(XV>=0 && t.pos[XV]<0 && c2!=XV && c1!=XV && (int)t.at.size()==n-1) continue; St u=insertV(t,g2,c2); u.nN=s.nN+1;
              if(fM || MINDIST>0){ int diam; int dd=distIn(u,c1,c2,diam); if(fM && dd!=diam) continue; if(dd<MINDIST) continue; }
              out.push_back(u); } } }
      } }
  }
}
int score(const St&s){ // number of placed vertices with an unplaced child that admit a T2 insert now
  int m=s.at.size(); vector<pair<int,int>> B; brackets(s,B); vector<int> k(m+1,0), mn(m+1,INT_MAX);
  for(auto&b:B) for(int g=b.first+1; g<=b.second; g++){ k[g]++; mn[g]=min(mn[g],b.second-b.first); }
  set<int> ok; for(int g=0;g<=m;g++){ if(k[g]>0 && mn[g]!=m-k[g]) continue; int d=m-k[g]; for(int p:{g-d,g+d-1}) if(p>=0&&p<m){ if(p<g && g-p!=d) continue; if(p>=g && p+1-g!=d) continue; for(int y:A[s.at[p]]) if(s.pos[y]<0){ ok.insert(s.at[p]); break; } } }
  int waiting=0; for(int i=0;i<m;i++){ for(int y:A[s.at[i]]) if(s.pos[y]<0){ waiting++; break; } }
  return ok.size()*1000 - (waiting-(int)ok.size())*10000; }
int foundN=-1;
bool dfs(const St&s){
  if((int)s.at.size()==n){ foundN=s.nN; return true; }
  if(++nodes>CAP) return false;
  auto h=stHash(s); if(dead.count(h)) return false;
  vector<St> c; moves(s,c);
  vector<pair<long,int>> ord; for(size_t i=0;i<c.size();i++) ord.push_back({-(long)score(c[i])*4 - (c[i].nN>s.nN? 1:0)*0 + (long)(rng()%3), (int)i});
  sort(ord.begin(),ord.end());
  for(auto&o:ord){ if(dfs(c[o.second])) return true; if(nodes>CAP) return false; }
  dead.insert(h); return false;
}
int main(int argc,char**argv){
  if(getenv("MINDIST")) MINDIST=atoi(getenv("MINDIST")); if(getenv("NBUD")) NBUD=atoi(getenv("NBUD"));
  if(getenv("X")) XV=atoi(getenv("X")); if(getenv("LAST")) LASTM=getenv("LAST")[0];
  MODE=argv[1]; CAP=atol(argv[2]); int STARTS= argc>3? atoi(argv[3]) : 1; rng.seed(argc>4? atoi(argv[4]) : 1);
  fT=MODE.find('T')!=string::npos; fD=MODE.find('D')!=string::npos; fM=MODE.find('M')!=string::npos; f1=MODE.find('1')!=string::npos;
  string line;
  while(getline(cin,line)){ if(line.empty()||line[0]=='#') continue; string s=line; for(char&ch:s) if(ch=='-') ch=' ';
    stringstream ss(s); int a,b; TE.clear(); n=0; while(ss>>a>>b){ TE.push_back({a,b}); n=max(n,max(a,b)+1);} A.assign(n,{}); for(auto&e:TE){A[e.first].push_back(e.second);A[e.second].push_back(e.first);} RH.clear();
    // centre edge
    auto bfs=[&](int src){ vector<int> d(n,-1); d[src]=0; vector<int> q={src}; for(size_t i=0;i<q.size();i++) for(int y:A[q[i]]) if(d[y]<0){d[y]=d[q[i]]+1;q.push_back(y);} return d; };
    auto d0=bfs(0); int u=max_element(d0.begin(),d0.end())-d0.begin(); auto du=bfs(u); int w=max_element(du.begin(),du.end())-du.begin(); auto dw=bfs(w);
    int c=-1; for(int v=0;v<n;v++) if(du[v]+dw[v]==du[w] && abs(du[v]-dw[v])<=1){ c=v; break; }
    vector<pair<int,int>> starts; for(int y:A[c]) { starts.push_back({c,y}); break; }
    if(STARTS<0){ starts.clear(); set<pair<unsigned long long,unsigned long long>> seenE; for(auto&e:TE){ auto h1=rootedHash(e.first,e.second), h2=rootedHash(e.second,e.first); auto key=make_pair(min(h1,h2),max(h1,h2)); if(seenE.insert(key).second) starts.push_back(e);} }
    else for(int i=1;i<STARTS;i++){ auto e=TE[rng()%TE.size()]; starts.push_back(e); }
    { vector<pair<int,int>> st2; for(auto&e:starts) if(e.first!=XV && e.second!=XV) st2.push_back(e); if(st2.empty()) for(auto&e:TE) if(e.first!=XV&&e.second!=XV){ st2.push_back(e); break; } starts=st2; }
    bool ok=false; long used=0; int si=0; bool hitcap=false;
    for(auto&e:starts){ St s; s.at={e.first,e.second}; s.pos.assign(n,-1); s.pos[e.first]=0; s.pos[e.second]=1; s.nN=0; nodes=0; dead.clear(); foundN=-1;
      ok=dfs(s); used+=nodes; if(nodes>CAP) hitcap=true; if(ok) break; si++; }
    printf("n %d found %d nodes %ld startsTried %d Nmoves %d capped %d\n",n,(int)ok,used,min(si+1,(int)starts.size()),foundN,(int)(!ok && hitcap)); fflush(stdout);
  }
}
