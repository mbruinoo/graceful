// ENDV=k: vertex number k (A0 B1 w2 p_i = 2+i) must be on an end slot of the final line.
// Copy of ../families/chainsearch.cpp with one change: ENDB=1 in the environment requires B on an end slot of the final line.
// chain search for T(a,b,L): L and D steps, any slots. symmetric leaves inserted in index order.
// usage: ./ch a b L K seed [maxD [CORE]]  -> prints up to K chains (random DFS order), each as step list and final line
// CORE: comma-separated vertex names (A,B,w,p1..,x,y) of a path; its zigzag is the start line, the rest is inserted freely.
// Build: g++ -O2 -o ch chainsearch.cpp   Example: ./ch 2 2 4 3 1 99 p4,p3,p2,p1,w,A
#include <bits/stdc++.h>
using namespace std;
int a,b,L,n; vector<int> par; vector<string> nm; vector<int> cls; // cls: 0 x,1 y, -1 other
vector<vector<int>> adj; mt19937 rng;
int K, found=0, maxD; int endB=getenv("ENDB")?1:0; int endV=getenv("ENDV")?atoi(getenv("ENDV")):-1; long nodes=0; unordered_set<unsigned long long> dead;
vector<int> line; vector<int> pos; vector<string> steps; int nD=0;
bool graceful(){ int m=line.size(); vector<char> s(m,0);
  for(int i=0;i<m;i++){int v=line[i]; for(int u:adj[v]) if(u<v && pos[u]>=0){int d=abs(pos[u]-i); if(d<1||d>=m||s[d]) return false; s[d]=1;}}
  return true;}
unsigned long long hsh(){unsigned long long h=1469598103934665603ULL; for(int v:line){int c = cls[v]>=0? 1000+cls[v]: v; h=(h^c)*1099511628211ULL;} return h*31+nD;}
void setpos(){ for(auto&p:pos)p=-1; for(int i=0;i<(int)line.size();i++) pos[line[i]]=i; }
vector<int> cand(){ // placeable vertices: parent-adjacent placed; for x / y only lowest unplaced
  vector<int> c; set<int> seenc;
  for(int v=0;v<n;v++) if(pos[v]<0){ bool ok=false; for(int u:adj[v]) if(pos[u]>=0) ok=true; if(!ok) continue;
    if(cls[v]>=0){ if(seenc.count(cls[v])) continue; seenc.insert(cls[v]); } c.push_back(v);} return c;}
string tok(int v,int s){ return nm[v]+"@"+to_string(s);}
bool dfs(){
  nodes++; int m=line.size(); if(m==n){ if(endB && pos[1]!=0 && pos[1]!=n-1) return false; if(endV>=0 && pos[endV]!=0 && pos[endV]!=n-1) return false; found++;
    for(auto&s:steps) printf("%s ",s.c_str()); printf("| "); for(int v:line) printf("%s ",nm[v].c_str()); printf("\n"); return found>=K; }
  unsigned long long h=hsh(); if(dead.count(h)) return false; int f0=found;
  vector<int> c=cand(); vector<pair<int,int>> mv; // single
  for(int v:c) for(int s=0;s<=m;s++) mv.push_back({v,s});
  shuffle(mv.begin(),mv.end(),rng);
  for(auto [v,s]:mv){ line.insert(line.begin()+s,v); setpos(); if(graceful()){ steps.push_back(tok(v,s)); if(dfs()) return true; steps.pop_back(); }
    line.erase(line.begin()+s); setpos(); }
  if(nD<maxD){ // D steps: two new leaves, both on old vertices
    vector<array<int,4>> dm; for(int i=0;i<(int)c.size();i++) for(int j=0;j<(int)c.size();j++){ int v=c[i],u=c[j];
      if(v==u){ if(cls[v]<0) continue; // two of same class: next two
        int u2=-1; for(int z=v+1;z<n;z++) if(cls[z]==cls[v]&&pos[z]<0){u2=z;break;} if(u2<0) continue; u=u2; }
      else if(v>u) continue;
      // u must not be child of v
      if(par[u]==v||par[v]==u) continue;
      for(int s1=0;s1<=m+1;s1++) for(int s2=0;s2<=m+1;s2++) if(s1!=s2) { if(v==c[j] && false) ; dm.push_back({v,s1,u,s2}); } }
    shuffle(dm.begin(),dm.end(),rng);
    for(auto [v,s1,u,s2]:dm){ if(cls[v]>=0 && cls[v]==cls[u] && s1<s2) continue; // same class: canonical
      vector<int> sv=line; // insert in slot order of new line
      if(s1<s2){ line.insert(line.begin()+s1,v); line.insert(line.begin()+s2,u);} else { line.insert(line.begin()+s2,u); line.insert(line.begin()+s1,v);} 
      setpos(); if(graceful()){ nD++; steps.push_back("D("+tok(v,s1)+","+tok(u,s2)+")"); if(dfs()) return true; steps.pop_back(); nD--; }
      line=sv; setpos(); }
  }
  if(found==f0) dead.insert(h); return false; }
int main(int argc,char**argv){ a=atoi(argv[1]); b=atoi(argv[2]); L=atoi(argv[3]); K=atoi(argv[4]); rng.seed(atoi(argv[5])); maxD=argc>6?atoi(argv[6]):99;
  // A0 B1 w2 p 3..L+2 x y
  n=3+L+a+b; par.assign(n,-1); nm.resize(n); cls.assign(n,-1); adj.assign(n,{});
  nm[0]="A";nm[1]="B";nm[2]="w"; par[0]=2; par[1]=2; for(int i=1;i<=L;i++){nm[2+i]="p"+to_string(i); par[2+i]=i==1?2:1+i;}
  for(int j=0;j<a;j++){int v=3+L+j; nm[v]="x"; par[v]=0; cls[v]=0;} for(int j=0;j<b;j++){int v=3+L+a+j; nm[v]="y"; par[v]=1; cls[v]=1;}
  for(int v=0;v<n;v++) if(par[v]>=0){adj[v].push_back(par[v]); adj[par[v]].push_back(v);}
  pos.assign(n,-1);
  // starts: every edge, both orientations
  vector<pair<int,int>> E; for(int v=0;v<n;v++) if(par[v]>=0){E.push_back({v,par[v]});}
  shuffle(E.begin(),E.end(),rng);
  if(argc>7){ string core=argv[7]; vector<int> Q; // core path names separated by ,
    string t; stringstream ss(core); while(getline(ss,t,',')){ int f=-1; for(int v=0;v<n;v++) if(nm[v]==t && pos[v]<0 && find(Q.begin(),Q.end(),v)==Q.end()){f=v;break;} Q.push_back(f);} 
    int M=Q.size(); line.assign(M,-1); for(int i=0;i<M;i++){ int sl = i%2==0? i/2 : M-1-i/2; line[sl]=Q[i]; } setpos(); if(!graceful()){fprintf(stderr,"core not graceful\n"); return 1;}
    steps={"core"}; dfs(); fprintf(stderr,"found %d nodes %ld\n",found,nodes); return 0; }
  for(auto [u,v]:E){ if(cls[u]>=0 && u!=3+L && u!=3+L+a) continue; line={u,v}; setpos(); steps={nm[u]+nm[v]}; if(dfs()) break; }
  fprintf(stderr,"found %d nodes %ld\n",found,nodes);
}
