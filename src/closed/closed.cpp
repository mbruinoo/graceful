// closed.cpp : exact search for closed builds.
// stdin: one tree per line, "a-b a-b ...". env: MODE=a|p|b|d (one node | one node, only on x or y | bundle of children on one node | at most BX,BY blocks, one node)
//   MODE=c: one-node steps after any closed start on a caterpillar subtree with a node on label 0 (start size up to CAT, default 9)
//   PEEL=1: accept a build only if its last node, taken out with its slot closed, leaves a graceful line (drops the memo: small trees only)
//   ROOTS=all|max|0 (node 0 only)|3 (degree 3 or more)   MAXST=state cap per (tree,root) (0 = none)  SHOW=1 print a build  RND=seed shuffles moves (finder)  RST=restarts
// Start: one node on label 0. State: labels -> what each placed node still has to receive (a multiset of rooted subtree types), plus unused lengths.
// Output per tree: "<res> <n> <edges> | root:res ..." res 1 found, 0 none (exhausted), ? capped.
#include <bits/stdc++.h>
using namespace std; typedef unsigned __int128 B; typedef vector<int> V;
static char MODE='a'; static int BX=1,BY=1; static long MAXST=0; static int SHOW=0,RST=1; static unsigned RND=0; static int PEEL=0,CAT=9;
struct S{                         // one rooted tree
  map<V,int> tid; vector<V> kids;                       // rooted type -> children types (sorted)
  map<V,int> rid; vector<V> rem; vector<map<int,int>> nx; // remaining multiset ids
  int R(const V&v){auto it=rid.find(v); if(it!=rid.end())return it->second; int k=rem.size(); rid[v]=k; rem.push_back(v); nx.push_back({}); return k;}
  int nxt(int r,int c){auto it=nx[r].find(c); if(it!=nx[r].end())return it->second; V w=rem[r]; w.erase(find(w.begin(),w.end(),c)); int k=R(w); nx[r][c]=k; return k;}
  vector<V> adj; int n,m; vector<int> lab; B X,Y; unordered_set<string> dead; long st; bool cap; mt19937 rng;
  vector<array<int,3>> trail;                            // (label, parent label, 1 = last of its step)
  int type(int v,int p){V k; for(int u:adj[v]) if(u!=p) k.push_back(type(u,v)); sort(k.begin(),k.end()); auto it=tid.find(k); if(it!=tid.end())return it->second; int id=kids.size(); tid[k]=id; kids.push_back(k); return id;}
  static int blocks(B x){return __builtin_popcountll((unsigned long long)(x&~(x<<1)))+__builtin_popcountll((unsigned long long)((x&~(x<<1))>>64));}
  static int lo(B x){unsigned long long a=x; return a?__builtin_ctzll(a):64+__builtin_ctzll((unsigned long long)(x>>64));}
  static int hi(B x){unsigned long long a=x>>64; return a?127-__builtin_clzll(a):63-__builtin_clzll((unsigned long long)x);}
  string key(){string s; s.reserve(2*n+16); for(int i=0;i<=m;i++){int v=lab[i]+1; s.push_back(v&255); s.push_back(v>>8);} s.append((char*)&Y,16); return s;}
  void put(int s,int w,int c){int l=abs(s-w); lab[s]=R(kids[c]); lab[w]=nxt(lab[w],c); X&=~((B)1<<s); Y&=~((B)1<<l); trail.push_back({s,w,0});}
  bool peels(){ auto z=trail.back(); set<int> d; for(size_t i=0;i+1<trail.size();i++){int a=trail[i][0],b=trail[i][1]; a-=a>z[0]; b-=b>z[0]; if(!d.insert(abs(a-b)).second) return false;} return true; }
  // variant c: label set {0..p-1} u {P+1..m}, lengths outside [q,q+r-1]; grow a connected start node by node, then go()
  bool cater(){ map<int,V> a; for(auto&t:trail){a[t[0]].push_back(t[1]);a[t[1]].push_back(t[0]);} for(auto&v:a){int c=0; for(int u:v.second) c+=a[u].size()>1; if(v.second.size()>1&&c>2) return false;} return true; }
  bool grow(B sx,B sy,size_t i,int last){          // sx, sy: labels and lengths still to be used by the start
    if(!sx) return cater()&&go();
    vector<int> q{0}; for(auto&t:trail) q.push_back(t[0]);
    for(;i<q.size();i++,last=-1){ int w=q[i]; V c=rem[lab[w]]; c.erase(unique(c.begin(),c.end()),c.end());
      for(int s=last+1;s<=m;s++) if((sx>>s&1)&&(sy>>abs(s-w)&1)) for(int t:c){ auto l=lab; B x=X,y=Y; put(s,w,t); trail.back()[2]=0;
        if(grow(sx&~((B)1<<s),sy&~((B)1<<abs(s-w)),i,s)) return true; lab=l;X=x;Y=y;trail.pop_back(); } }
    return false; }
  bool start(){ for(int k=2;k<=CAT&&k<=n;k++) for(int p=1;p<=k;p++) for(int q=1;q<=k;q++){ int r=n-k; B x=0,y=0; for(int i=1;i<p;i++)x|=(B)1<<i; for(int i=p+r;i<=m;i++)x|=(B)1<<i;
      for(int i=1;i<q;i++)y|=(B)1<<i; for(int i=q+r;i<=m;i++)y|=(B)1<<i; if(grow(x,y,0,-1)) return true; } return false; }
  bool go(){
    if(!X) return !PEEL||peels(); if(MAXST&&st>=MAXST){cap=true;return false;}
    string k=key(); if(!PEEL&&!dead.insert(k).second) return false; st++;
    vector<int> sl=lab; B sX=X,sY=Y; size_t tl=trail.size();
    auto undo=[&]{lab=sl;X=sX;Y=sY;trail.resize(tl);};
    vector<pair<int,int>> mv;                            // label, parent
    if(MODE!='d'){ int p=lo(X),P=hi(X),q=lo(Y),Q=hi(Y); set<pair<int,int>> t;
      for(int s:{p,P}) for(int l:{q,Q}) for(int w:{s-l,s+l}) if(w>=0&&w<=m&&lab[w]>=0&&(MODE!='p'||w==p-q||w==p+Q)) t.insert({s,w}); mv.assign(t.begin(),t.end()); }
    else for(int s=0;s<=m;s++) if(X>>s&1){ B x=X&~((B)1<<s); if(x&&blocks(x)>BX) continue;
      for(int w=0;w<=m;w++) if(lab[w]>=0&&rem[lab[w]].size()){int l=abs(s-w); if(!(Y>>l&1)) continue; B y=Y&~((B)1<<l); if(y&&blocks(y)>BY) continue; mv.push_back({s,w});} }
    if(RND) shuffle(mv.begin(),mv.end(),rng);
    for(auto&z:mv){ V c=rem[sl[z.second]]; c.erase(unique(c.begin(),c.end()),c.end()); if(RND) shuffle(c.begin(),c.end(),rng);
      for(int t:c){ put(z.first,z.second,t); trail.back()[2]=1; if(go()) return true; undo(); if(cap) return false; } }
    if(MODE=='b'){ int p=lo(X),P=hi(X),r=P-p+1;
      for(int w=0;w<=m;w++) if(lab[w]>=0){ int d=rem[lab[w]].size(); if(d<2) continue;
        for(int i=0;i<=d;i++) for(int j=0;i+j<=d&&i+j<=r;j++) if(i+j>=2){ V L; for(int a=0;a<i;a++)L.push_back(p+a); for(int a=0;a<j;a++)L.push_back(P-a);
          B y=Y; bool ok=true; for(int s:L){int l=abs(s-w); if(!(y>>l&1)){ok=false;break;} y&=~((B)1<<l);} if(!ok||(y&&blocks(y)>1)) continue;
          if(w==p-lo(Y)||w==p+hi(Y)) continue;           // on x or y a bundle is a run of one-node steps
          function<bool(size_t)> f=[&](size_t a)->bool{ if(a==L.size()){trail.back()[2]=1; return go();}
            V c=rem[lab[w]]; c.erase(unique(c.begin(),c.end()),c.end()); for(int t:c){ auto l2=lab;B x2=X,y2=Y;size_t t2=trail.size(); put(L[a],w,t); if(f(a+1))return true; lab=l2;X=x2;Y=y2;trail.resize(t2); if(cap)return false;} return false;};
          if(f(0)) return true; undo(); if(cap) return false; } } }
    return false; }
  int solve(int root){ tid.clear();kids.clear();rid.clear();rem.clear();nx.clear(); int T=type(root,-1); int best=0;
    for(int a=0;a<RST;a++){ rng.seed(RND+a); lab.assign(n,-1); lab[0]=R(kids[T]); X=0; for(int i=1;i<=m;i++) X|=(B)1<<i; Y=X; dead.clear(); st=0; cap=false; trail.clear();
      if(MODE=='c'?start():go()) return 1; if(!cap) return 0; best=2; } return best; }
};
int main(){ auto g=[](const char*k,const char*d){const char*v=getenv(k);return string(v?v:d);}; MODE=g("MODE","a")[0]; BX=stoi(g("BX","2"));BY=stoi(g("BY","2")); MAXST=stol(g("MAXST","0")); SHOW=stoi(g("SHOW","0")); RND=stoul(g("RND","0")); RST=stoi(g("RST","1")); PEEL=stoi(g("PEEL","0")); CAT=stoi(g("CAT","9")); string RO=g("ROOTS","all"); bool FIRST=g("FIRST","0")=="1";
  string line; while(getline(cin,line)){ if(line.empty())continue; S z; int mx=0; vector<pair<int,int>> E; stringstream ss(line); string e; while(ss>>e){int a,b; if(sscanf(e.c_str(),"%d-%d",&a,&b)==2){E.push_back({a,b});mx=max(mx,max(a,b));}}
    z.n=mx+1;z.m=mx;z.adj.assign(z.n,{}); for(auto&x:E){z.adj[x.first].push_back(x.second);z.adj[x.second].push_back(x.first);} size_t D=0; for(auto&a:z.adj)D=max(D,a.size());
    // one root per rooted shape
    set<string> seen; function<string(int,int)> cn=[&](int v,int p){vector<string>k;for(int u:z.adj[v])if(u!=p)k.push_back(cn(u,v));sort(k.begin(),k.end());string s="(";for(auto&a:k)s+=a;return s+")";};
    string out; int any=0,cp=0; for(int v=0;v<z.n;v++){ if(RO=="max"&&z.adj[v].size()!=D)continue; if(RO=="0"&&v)continue; if(RO=="3"&&z.adj[v].size()<3)continue; if(!seen.insert(cn(v,-1)).second)continue; int r=z.solve(v); any|=r==1; cp|=r==2;
      out+=" "+to_string(v)+":"+(r==1?"1":r==2?"?":"0")+(z.adj[v].size()==D?"M":""); if(r==1&&SHOW){out+="[";for(auto&t:z.trail)out+=to_string(t[1])+">"+to_string(t[0])+(t[2]?" ":"+");out+="]";} if(r==1&&FIRST)break; }
    printf("%c %d %s |%s\n",any?'1':cp?'?':'0',z.n,line.c_str(),out.c_str()); fflush(stdout); } }
