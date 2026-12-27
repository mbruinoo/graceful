// Reader B's own check for ../luiz_questions_27dec.md.   sh run.sh   (sizes in parallel, under a minute)
// ./classify LAST NF FIRST: lobsters on FIRST..LAST nodes; the family F to NF nodes
// The thesis definitions (pp. 19, 91, 92) tested on the bare tree; the letters 0 L P C of our notes are used only in ours().
// Trees: built from rooted trees by the centroid, so each tree comes once and no isomorphism test is needed.
// F: built forwards (all trees T' with 4k nodes and degrees 1, 3; one new node on every edge), not by undoing.
#include <bits/stdc++.h>
using namespace std;
typedef vector<pair<int,int>> E; typedef vector<vector<int>> Adj;
struct R{ vector<const R*> kid; int n; };                       // rooted tree, at most 2 children
static vector<vector<R*>> rooted; static bool ODD=false;        // ODD: only degrees 1 and 3 (0 or 2 children)
static void makeRooted(int N){ rooted.assign(N+1,{}); if(N>=1) rooted[1].push_back(new R{{},1});
 for(int n=2;n<=N;n++){ if(!ODD) for(auto a:rooted[n-1]) rooted[n].push_back(new R{{a},n});
  for(int a=1;2*a<=n-1;a++){int b=n-1-a; for(size_t i=0;i<rooted[a].size();i++) for(size_t j=(a==b?i:0);j<rooted[b].size();j++) rooted[n].push_back(new R{{rooted[a][i],rooted[b][j]},n}); } } }
static int put(const R*r,int up,E&e,int&c){ int v=c++; if(up>=0) e.push_back({up,v}); for(auto k:r->kid) put(k,v,e,c); return v; }
template<class F> static void freeTrees(int n,F f){               // every tree on n>=3 nodes, degrees <=3 (or 1,3), once
 if(n%2==0){ auto&S=rooted[n/2]; for(size_t i=0;i<S.size();i++) for(size_t j=i;j<S.size();j++){E e;int c=0;int u=put(S[i],-1,e,c);int v=put(S[j],-1,e,c);e.push_back({u,v});f(e);} }
 int mx=(n-1)/2; auto go=[&](vector<const R*> k){E e;int c=1;for(auto r:k)put(r,0,e,c);f(e);};
 if(!ODD) for(int a=1;a<=mx;a++){int b=n-1-a; if(b<a||b>mx) continue; for(size_t i=0;i<rooted[a].size();i++) for(size_t j=(a==b?i:0);j<rooted[b].size();j++) go({rooted[a][i],rooted[b][j]});}
 for(int a=1;a<=mx;a++) for(int b=a;b<=mx;b++){int d=n-1-a-b; if(d<b||d>mx) continue;
  for(size_t i=0;i<rooted[a].size();i++) for(size_t j=(a==b?i:0);j<rooted[b].size();j++) for(size_t k=(b==d?j:0);k<rooted[d].size();k++) go({rooted[a][i],rooted[b][j],rooted[d][k]});}}
static Adj adj(const E&e){Adj g(e.size()+1);for(auto[u,v]:e){g[u].push_back(v);g[v].push_back(u);}return g;}
static void bfs(const Adj&g,int s,vector<int>&d,vector<int>&p){d.assign(g.size(),-1);p.assign(g.size(),-1);vector<int>q{s};d[s]=0;for(size_t i=0;i<q.size();i++)for(int u:g[q[i]])if(d[u]<0){d[u]=d[q[i]]+1;p[u]=q[i];q.push_back(u);}}
// all spines: paths between two nodes at distance diam
static vector<vector<int>> spines(const Adj&g){int n=g.size(),D=0;vector<vector<int>>d(n),p(n),out;for(int s=0;s<n;s++){bfs(g,s,d[s],p[s]);D=max(D,*max_element(d[s].begin(),d[s].end()));}
 for(int s=0;s<n;s++)for(int t=s+1;t<n;t++)if(d[s][t]==D){vector<int>P;for(int x=t;x>=0;x=p[s][x])P.push_back(x);out.push_back(P);}return out;}
// 2-distant from the spine: every node within 2 of it (thesis p. 19)
static bool within2(const Adj&g,const vector<int>&P){vector<int>d(g.size(),9),q=P;for(int x:P)d[x]=0;for(size_t i=0;i<q.size();i++)for(int u:g[q[i]])if(d[u]==9){d[u]=d[q[i]]+1;q.push_back(u);}return *max_element(d.begin(),d.end())<=2;}
// legs: components with an edge after the spine's edges are removed. kind[i]: 0 none, 1 = P2, 2 = P3 (end on the spine), 3 = K1,3 (leaf on the spine)
static vector<int> legs(const Adj&g,const vector<int>&P){int n=g.size();set<pair<int,int>>cut;for(size_t i=1;i<P.size();i++){cut.insert({P[i-1],P[i]});cut.insert({P[i],P[i-1]});}
 vector<int>K;for(int s:P){vector<int>q{s};vector<char>in(n,0);in[s]=1;map<int,int>deg;for(size_t i=0;i<q.size();i++)for(int u:g[q[i]])if(!cut.count({q[i],u})){deg[q[i]]++;if(!in[u]){in[u]=1;q.push_back(u);}}
  int mx=0;for(auto&x:deg)mx=max(mx,x.second);int m=q.size();int k=-1;if(m==1)k=0;else if(deg[s]!=1)k=-1;else if(m==2)k=1;else if(m==3)k=2;else if(m==4&&mx==3)k=3;if(k<0){puts("LEG OF ANOTHER KIND");exit(1);}K.push_back(k);}return K;}
static int forb(vector<int>K){int c=0;for(int r=0;r<2;r++){int t=K.size();bool a=t>=3&&K[2]==2&&(K[1]==0||K[1]==1),b=t>=4&&K[3]==2&&K[1]==1&&K[2]==1;c+=a||b;reverse(K.begin(),K.end());}return c;}
static string enc(const Adj&g,int v,int p){vector<string>c;for(int u:g[v])if(u!=p)c.push_back(enc(g,u,v));sort(c.begin(),c.end());string s="(";for(auto&x:c)s+=x;return s+")";}
static string canon(const Adj&g){auto S=spines(g);auto&P=S[0];int t=P.size();string a=enc(g,P[t/2],-1),b=enc(g,P[(t-1)/2],-1);return min(a,b);}
static bool matching(Adj g){int n=g.size();vector<char>on(n,1);int left=n;while(left){int v=-1,u=-1;for(int i=0;i<n&&v<0;i++)if(on[i]){int d=0;for(int x:g[i])if(on[x]){d++;u=x;}if(d==0)return false;if(d==1)v=i;}on[v]=on[u]=0;left-=2;}return true;} // a leaf must take its neighbour
// alpha-labelling, complete: lengths n-1, n-2, ..., 1 in turn; labels below k on one colour class. Returns 1 found (tested), 0 none, -1 gave up.
struct Al{ const Adj*g;int n,k;vector<int>lab,at,col;long nodes,lim;mt19937 rng{7};
 bool rec(int d){ if(d==0) return true; if(++nodes>lim) return false; int r=d<n?rng()%n:0; for(int z=0;z<n;z++){int i=(z+r)%n; if(i>=k||i+d<k||i+d>=n) continue; int j=i+d,x=at[i],y=at[j];
   if(x>=0&&y>=0){ bool ad=false; for(int u:(*g)[x]) ad|=u==y; if(ad&&rec(d-1)) return true; }
   else if(x>=0){ for(int u:(*g)[x]) if(lab[u]<0){lab[u]=j;at[j]=u;bool ok=rec(d-1);if(ok)return true;lab[u]=-1;at[j]=-1; if(nodes>lim) return false;} }
   else if(y>=0){ for(int u:(*g)[y]) if(lab[u]<0){lab[u]=i;at[i]=u;bool ok=rec(d-1);if(ok)return true;lab[u]=-1;at[i]=-1; if(nodes>lim) return false;} }
   else for(int a=0;a<n;a++) if(!col[a]&&lab[a]<0) for(int b:(*g)[a]) if(lab[b]<0){lab[a]=i;at[i]=a;lab[b]=j;at[j]=b;bool ok=rec(d-1);if(ok)return true;lab[a]=lab[b]=-1;at[i]=at[j]=-1; if(nodes>lim) return false;}
  } return false; }
 int run(const Adj&G0){ Adj G=G0; g=&G;n=G.size();vector<int>d,p;bfs(G,0,d,p);col.resize(n);k=0;for(int i=0;i<n;i++){col[i]=d[i]%2;k+=!col[i];} const vector<int> col0=col;
  for(long L=300;;L=L<200000?L*1.15:L*8){lim=L; // restart with the nodes renamed at random; the last, unlimited pass is a complete search
   vector<int> pi(n); iota(pi.begin(),pi.end(),0); shuffle(pi.begin(),pi.end(),rng); vector<int> c2(n); for(int u=0;u<n;u++){c2[pi[u]]=col0[u];G[pi[u]].clear();} for(int u=0;u<n;u++)for(int v:G0[u])G[pi[u]].push_back(pi[v]); col=c2;
   nodes=0;lab.assign(n,-1);at.assign(n,-1);if(rec(n-1)){ set<int>s(lab.begin(),lab.end()),q; int lo=-1,hi=n; for(int u=0;u<n;u++)for(int v:G[u])if(lab[u]<lab[v]){q.insert(lab[v]-lab[u]);lo=max(lo,lab[u]);hi=min(hi,lab[v]);}
    if((int)s.size()!=n||*s.begin()!=0||*s.rbegin()!=n-1||(int)q.size()!=n-1||*q.rbegin()!=n-1||lo>=hi){puts("BAD LABELLING");exit(1);} return 1;}
   if(nodes<=lim) return 0; if(L>4000000000L) return -1; } } };
// ---- only here: the exceptions as README 43.3 writes them
static E ours(const string&w){E e;int c=1,s=0;auto add=[&](int p){e.push_back({p,c});return c++;};for(char x:w){s=add(s);if(x=='L')add(s);if(x=='P')add(add(s));if(x=='C'){int a=add(s);add(a);add(a);}}add(s);return e;}
int main(int ac,char**av){ int N=atoi(av[1]); int NF=ac>2?atoi(av[2]):47, N0=ac>3?atoi(av[3]):4;
 // F and lobsters, forwards
 map<string,int> Fl; ODD=true; makeRooted((NF+1)/4+1); puts("F: k, nodes, trees in F with largest degree <=3, of these lobsters, equal to (0P)^(2k-1) 0");
 for(int k=1;8*k-1<=NF;k++){ long tot=0,lob=0;bool eq=true; string w;for(int i=0;i<2*k-1;i++)w+="0P";w+="0";string want=canon(adj(ours(w))); freeTrees(4*k,[&](const E&e){tot++;E s;int c=e.size()+1;for(auto[u,v]:e){s.push_back({u,c});s.push_back({c,v});c++;}Adj g=adj(s);auto S=spines(g);
   if(!within2(g,S[0]))return;lob++;string x=canon(g);Fl[x]=g.size();eq&=x==want;for(auto&P:S){auto K=legs(g,P);if(forb(K)!=2||count(K.begin(),K.end(),3))puts("  F LOBSTER WITHOUT TWO FORBIDDEN ENDINGS OR WITH A Y-LEG");}});printf("%d %d %ld %ld %s\n",k,8*k-1,tot,lob,eq&&lob==1?"yes":"NO");}
 ODD=false; makeRooted(N/2+1);
 map<string,string> ex; for(string w:{"0PL","0CL","LCL","00CL","0PCL"}) if((int)ours(w).size()+1>=N0&&(int)ours(w).size()+1<=N) ex[canon(adj(ours(w)))]=w; string f="0P0"; while((int)ours(f).size()+1<=N){if((int)ours(f).size()+1>=N0)ex[canon(adj(ours(f)))]=f;f="0P0P"+f;}
 puts("n | trees deg<=3 | lobsters, largest deg 3 | in F | T4.4 class all/none | Q7.2 all/none | Q7.3 all/none | class depends on spine | undecided | with a perfect matching all/none"); long T72=0,T73=0; set<string> seen;
 for(int n=N0;n<=N;n++){ long tr=0,L=0,F=0,a=0,a0=0,b=0,b0=0,y=0,y0=0,dep=0,un=0,pm=0,pm0=0; vector<string> none; Al al;
  freeTrees(n,[&](const E&e){ tr++; Adj g=adj(e); size_t D=0;for(auto&x:g)D=max(D,x.size()); if(D!=3) return; auto S=spines(g); bool l=within2(g,S[0]); for(auto&P:S) if(within2(g,P)!=l){puts("LOBSTER DEPENDS ON SPINE");exit(1);} if(!l) return; L++;
   string cn=canon(g); bool inF=Fl.count(cn); F+=inF; set<int> cls; for(auto&P:S){auto K=legs(g,P);cls.insert(count(K.begin(),K.end(),3)?2:forb(K)<=1?0:1);} dep+=cls.size()>1;
   int r=al.run(g); if(r<0) un++; bool no=r==0; if(cls.count(0)){a++;a0+=no;} if(cls.count(1)&&!inF){b++;b0+=no;} if(cls.count(2)){y++;y0+=no;}
   if(matching(g)){pm++;pm0+=no;} if(no){seen.insert(cn);none.push_back(ex.count(cn)?ex[cn]:"NOT IN 43.3 LIST");} else if(ex.count(cn)) none.push_back("43.3 EXCEPTION HAS ONE: "+ex[cn]); });
  printf("%d | %ld | %ld | %ld | %ld/%ld | %ld/%ld | %ld/%ld | %ld | %ld | %ld/%ld ",n,tr,L,F,a,a0,b,b0,y,y0,dep,un,pm,pm0); for(auto&s:none)printf(" [%s]",s.c_str()); puts(""); fflush(stdout); if(n>=15){T72+=b;T73+=y;} }
 printf("Q7.2 trees %ld, Q7.3 trees %ld in this run (15 nodes or more); exceptions of 43.3 at these sizes: %zu, found without a labelling: %zu, sets %s\n",T72,T73,ex.size(),seen.size(),[&]{set<string>k;for(auto&x:ex)k.insert(x.first);return k==seen;}()?"equal":"DIFFER");
}
