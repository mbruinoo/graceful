// Chain search for T(a,b,L) (single and two-leaf inserts, graceful at every step), like ../families1/csearch.cpp,
// but the final line must have a port (WRITEUP.md section 1):
//   PORT=1  a B-port (then every further y is a single insert at that gap)
//   PORT=2  an A-port and a B-port that survive the insert words xxxyyy, yyyxxx, xyxyxy (so x's and y's both grow)
//   PORT=3  an A-pair-port (two gaps taking one x each in a two-leaf step, again and again) and a B-port: words
//           PPPyyy, yyyPPP, PyPyPy, P = one two-leaf step of two x's (each gap may follow its x on either side)
// usage: PORT=2 ./pcs a b L K seed [maxD]     vertices: A0 B1 w2 p_i=2+i, then x's, then y's
#include "ports.h"
int a,b,L,n; vector<int> par; vector<string> nm; vector<int> cls; vector<vector<int>> adj; mt19937 rng;
int K, found=0, maxD, PORT=1; long nodes=0; unordered_set<unsigned long long> dead;
vector<int> line, pos; vector<string> steps; int nD=0;
bool graceful(){ int m=line.size(); vector<char> s(m,0);
  for(int i=0;i<m;i++){int v=line[i]; for(int u:adj[v]) if(u<v && pos[u]>=0){int d=abs(pos[u]-i); if(d<1||d>=m||s[d]) return false; s[d]=1;}}
  return true;}
unsigned long long hsh(){unsigned long long h=1469598103934665603ULL; for(int v:line){int c = cls[v]>=0? 1000+cls[v]: v; h=(h^c)*1099511628211ULL;} return h*31+nD;}
void setpos(){ for(auto&p:pos)p=-1; for(int i=0;i<(int)line.size();i++) pos[line[i]]=i; }
vector<int> cand(){ vector<int> c; set<int> seenc;
  for(int v=0;v<n;v++) if(pos[v]<0){ bool ok=false; for(int u:adj[v]) if(pos[u]>=0) ok=true; if(!ok) continue;
    if(cls[v]>=0){ if(seenc.count(cls[v])) continue; seenc.insert(cls[v]); } c.push_back(v);} return c;}
string tok(int v,int s){ return nm[v]+"@"+to_string(s);}
// simulate a word of inserts at the two ports; ports are tracked as (gap index, side)
bool simulate(vector<int> ln, vector<int> pr, int gA, int gB, const string& w){
  int nx=pr.size();
  for(char c:w){ int hub = c=='x'?0:1; int g = c=='x'?gA:gB; int h=find(ln.begin(),ln.end(),hub)-ln.begin();
    if(!isPort(ln,pr,g,h)) return false;
    int v=nx++; pr.push_back(hub); ln.insert(ln.begin()+g,v);
    // other gap shifts right if at or after g (the new dot sits at slot g)
    if(c=='x'){ if(g>h) gA=g+1; if(gB>g || (gB==g && false)) gB++; else if(gB==g) gB = (g>h? g: g+1); }
    else { if(g>h) gB=g+1; if(gA>g) gA++; else if(gA==g) gA = (g>h? g: g+1); }
    if(!gracefulL(ln,pr)) return false; }
  return true; }
// pair-port simulation: gaps g1<g2 for x's; after the step each gap stays left of its new dot (mode bit 0) or moves right of it
bool simPair(vector<int> ln, vector<int> pr, int g1, int g2, int mode, int gB, const string& w){
  int nx=pr.size();
  for(char c:w){
    if(c=='y'){ int h=find(ln.begin(),ln.end(),1)-ln.begin(); if(!isPort(ln,pr,gB,h)) return false; int v=nx++; pr.push_back(1); ln.insert(ln.begin()+gB,v);
      int ng = gB<=h? gB: gB+1; if(g1>gB) g1++; if(g2>gB) g2++; gB=ng; if(!gracefulL(ln,pr)) return false; continue; }
    // two x's at g1<g2: new slots g1 and g2+1
    int v1=nx++, v2=nx++; pr.push_back(0); pr.push_back(0); ln.insert(ln.begin()+g1,v1); ln.insert(ln.begin()+g2+1,v2);
    if(!gracefulL(ln,pr)) return false;
    int n1 = (mode&1)? g1+1: g1; int n2 = (mode&2)? g2+2: g2+1;
    if(gB>g2) gB+=2; else if(gB>g1) gB+=1; g1=n1; g2=n2; }
  return true; }
bool finalOK(){ int m=line.size(); int hA=pos[0], hB=pos[1];
  vector<int> pr(n); for(int v=0;v<n;v++) pr[v]=par[v];
  if(PORT==1){ for(int g=0;g<=m;g++) if(isPort(line,pr,g,hB)) return true; return false; }
  if(PORT==3){ for(int gB=0;gB<=m;gB++) if(isPort(line,pr,gB,hB)) for(int g1=0;g1<=m;g1++) for(int g2=g1;g2<=m;g2++) for(int mode=0;mode<4;mode++)
      if(simPair(line,pr,g1,g2,mode,gB,"PPP")&&simPair(line,pr,g1,g2,mode,gB,"PPPyyy")&&simPair(line,pr,g1,g2,mode,gB,"yyyPPP")&&simPair(line,pr,g1,g2,mode,gB,"PyPyPy")){
        printf("pair gaps %d %d mode %d, gB=%d ",g1,g2,mode,gB); return true; }
    return false; }
  for(int gA=0;gA<=m;gA++) if(isPort(line,pr,gA,hA)) for(int gB=0;gB<=m;gB++) if(isPort(line,pr,gB,hB)){
    if(simulate(line,pr,gA,gB,"xxxyyy")&&simulate(line,pr,gA,gB,"yyyxxx")&&simulate(line,pr,gA,gB,"xyxyxy")){
      printf("ports gA=%d gB=%d ",gA,gB); return true; } }
  return false; }
bool dfs(){
  nodes++; int m=line.size(); if(m==n){ if(!finalOK()) return false; found++;
    for(auto&s:steps) printf("%s ",s.c_str()); printf("| "); for(int v:line) printf("%s ",nm[v].c_str()); printf("\n"); fflush(stdout); return found>=K; }
  unsigned long long h=hsh(); if(dead.count(h)) return false; int f0=found;
  vector<int> c=cand(); vector<pair<int,int>> mv;
  for(int v:c) for(int s=0;s<=m;s++) mv.push_back({v,s});
  shuffle(mv.begin(),mv.end(),rng);
  for(auto [v,s]:mv){ line.insert(line.begin()+s,v); setpos(); if(graceful()){ steps.push_back(tok(v,s)); if(dfs()) return true; steps.pop_back(); }
    line.erase(line.begin()+s); setpos(); }
  if(nD<maxD){ vector<array<int,4>> dm; for(int i=0;i<(int)c.size();i++) for(int j=0;j<(int)c.size();j++){ int v=c[i],u=c[j];
      if(v==u){ if(cls[v]<0) continue; int u2=-1; for(int z=v+1;z<n;z++) if(cls[z]==cls[v]&&pos[z]<0){u2=z;break;} if(u2<0) continue; u=u2; }
      else if(v>u) continue;
      if(par[u]==v||par[v]==u) continue;
      for(int s1=0;s1<=m+1;s1++) for(int s2=0;s2<=m+1;s2++) if(s1!=s2) dm.push_back({v,s1,u,s2}); }
    shuffle(dm.begin(),dm.end(),rng);
    for(auto [v,s1,u,s2]:dm){ if(cls[v]>=0 && cls[v]==cls[u] && s1<s2) continue;
      vector<int> sv=line;
      if(s1<s2){ line.insert(line.begin()+s1,v); line.insert(line.begin()+s2,u);} else { line.insert(line.begin()+s2,u); line.insert(line.begin()+s1,v);}
      setpos(); if(graceful()){ nD++; steps.push_back("D("+tok(v,s1)+","+tok(u,s2)+")"); if(dfs()) return true; steps.pop_back(); nD--; }
      line=sv; setpos(); } }
  if(found==f0) dead.insert(h); return false; }
int main(int argc,char**argv){ a=atoi(argv[1]); b=atoi(argv[2]); L=atoi(argv[3]); K=atoi(argv[4]); rng.seed(atoi(argv[5])); maxD=argc>6?atoi(argv[6]):99;
  if(getenv("PORT")) PORT=atoi(getenv("PORT"));
  n=3+L+a+b; par.assign(n,-1); nm.resize(n); cls.assign(n,-1); adj.assign(n,{});
  nm[0]="A";nm[1]="B";nm[2]="w"; par[0]=2; par[1]=2; for(int i=1;i<=L;i++){nm[2+i]="p"+to_string(i); par[2+i]=i==1?2:1+i;}
  for(int j=0;j<a;j++){int v=3+L+j; nm[v]="x"; par[v]=0; cls[v]=0;} for(int j=0;j<b;j++){int v=3+L+a+j; nm[v]="y"; par[v]=1; cls[v]=1;}
  for(int v=0;v<n;v++) if(par[v]>=0){adj[v].push_back(par[v]); adj[par[v]].push_back(v);}
  pos.assign(n,-1);
  vector<pair<int,int>> E; for(int v=0;v<n;v++) if(par[v]>=0){E.push_back({v,par[v]});}
  shuffle(E.begin(),E.end(),rng);
  for(auto [u,v]:E){ if(cls[u]>=0 && u!=3+L && u!=3+L+a) continue; line={u,v}; setpos(); steps={nm[u]+"-"+nm[v]}; if(dfs()) break; }
  fprintf(stderr,"found %d nodes %ld\n",found,nodes); }
