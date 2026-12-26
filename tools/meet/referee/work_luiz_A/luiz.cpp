// Referee check for notes/luiz_questions_26dec.md.  g++ -O2 -o luiz luiz.cpp && ./luiz 18  (20: about 4 min on 4 shards)
// Shards: ./luiz N FIRST i m checks sizes FIRST..N, trees with index = i mod m (tree growth is repeated in each).
// Trees grown leaf by leaf (no words used). Everything about the thesis is computed on the tree itself:
// legs = components left when the spine's edges go; endings on both ends; F = "un-subdivide and count".
#include <bits/stdc++.h>
using namespace std; typedef vector<vector<int>> G; typedef vector<int> V;
static string enc(const G&g,int v,int p){vector<string>c;for(int u:g[v])if(u!=p)c.push_back(enc(g,u,v));sort(c.begin(),c.end());string s="(";for(auto&x:c)s+=x;return s+")";}
static string canon(const G&g){int n=g.size();V d(n),q;for(int i=0;i<n;i++){d[i]=g[i].size();if(d[i]<=1)q.push_back(i);}int left=n;V cur=q;
 while(left>2){V nx;left-=cur.size();for(int v:cur)for(int u:g[v])if(--d[u]==1)nx.push_back(u);cur=nx;}
 string b;for(int v:cur){string s=enc(g,v,-1);if(b.empty()||s<b)b=s;}return b;}
static bool lobster(const G&g){int n=g.size();vector<char>on(n,1);for(int r=0;r<2;r++){V rm;for(int i=0;i<n;i++)if(on[i]){int d=0;for(int u:g[i])d+=on[u];if(d<=1)rm.push_back(i);}for(int i:rm)on[i]=0;}
 for(int i=0;i<n;i++)if(on[i]){int d=0;for(int u:g[i])d+=on[u];if(d>2)return false;}return true;}
static G unword(const string&w){G g(1);auto add=[&](int p){g.push_back({});int v=g.size()-1;g[p].push_back(v);g[v].push_back(p);return v;};int s=0;
 for(char c:w){s=add(s);if(c=='L')add(s);if(c=='P')add(add(s));if(c=='C'){int a=add(s);add(a);add(a);}}add(s);return g;}
// F: contract every degree-2 node (all other nodes odd degree, no two 2s adjacent, no even other degree), T' has 4k nodes
static bool inF(const G&g){int n=g.size(),odd=0;for(int i=0;i<n;i++){if(g[i].size()==2){for(int u:g[i])if(g[u].size()%2==0)return false;}else{if(g[i].size()%2==0)return false;odd++;for(int u:g[i])if(g[u].size()!=2)return false;}}return odd%4==0&&odd>0;}
struct Cls{bool y;int fb;string word;};
static void classes(const G&g,vector<Cls>&out){int n=g.size();vector<V>P;int best=0;
 for(int s=0;s<n;s++){V st;function<void(int,int)>go=[&](int v,int p){st.push_back(v);if((int)st.size()>best){best=st.size();P.clear();}if((int)st.size()==best)P.push_back(st);for(int u:g[v])if(u!=p)go(u,v);st.pop_back();};go(s,-1);}
 for(auto&p:P){int t=p.size();vector<char>sp(n,0);for(int v:p)sp[v]=1;string w;bool y=false;
  for(int i=0;i<t;i++){int legs=0;char c='0';for(int u:g[p[i]])if(!sp[u]){legs++;// component size and shape
     int sz=0,mx=0;function<void(int,int)>go=[&](int v,int q){sz++;mx=max(mx,(int)g[v].size());for(int x:g[v])if(x!=q)go(x,v);};go(u,p[i]);
     if(sz==1)c='1';else if(sz==2)c='2';else if(sz==3&&mx==3)c='Y',y=true;else{puts("LEG NOT IN HIS LIST");exit(1);}}
   if(legs>1||((i==0||i==t-1)&&legs)){puts("BAD LEG COUNT");exit(1);}w+=c;}
  auto fbd=[&](const string&a){if(a.size()>=4&&a[2]=='2'&&(a[1]=='0'||a[1]=='1'))return 1;if(a.size()>=5&&a[3]=='2'&&a[1]=='1'&&a[2]=='1')return 1;return 0;};
  string r(w.rbegin(),w.rend());out.push_back({y,fbd(w)+fbd(r),w});}}
// alpha in sum form: 1 found, 0 none (complete), -1 gave up
struct S{int n;V ord,par,side,pl;int sz[2];unsigned us[2];unsigned long long used;long long lim,st;mt19937 rng;bool rnd;
 int go(int i){if(i==n)return 1;if(++st>lim)return -1;int v=ord[i],s=side[v],k=sz[s],o=rnd?rng()%k:0;for(int j=0;j<k;j++){int x=(o+j)%k;if(us[s]>>x&1)continue;int sm=-1;if(i){sm=x+pl[par[v]];if(used>>sm&1)continue;used|=1ull<<sm;}us[s]|=1u<<x;pl[v]=x;int r=go(i+1);if(r)return r;us[s]&=~(1u<<x);if(i)used&=~(1ull<<sm);}return 0;}
 int run(const G&g){n=g.size();for(int tr=0;;tr++){rnd=true;ord.clear();par.assign(n,-1);side.assign(n,0);pl.assign(n,0);sz[0]=sz[1]=0;
  ord.push_back(rng()%n);for(int i=0;i<(int)ord.size();i++){int v=ord[i];sz[side[v]]++;V a=g[v];shuffle(a.begin(),a.end(),rng);for(int u:a)if(u!=par[v]){par[u]=v;side[u]=1-side[v];ord.push_back(u);}}
  us[0]=us[1]=0;used=0;st=0;lim=tr<4000?20000:(n<=15?(long long)4e10:0);if(!lim)return -1;int r=go(0);if(r==1){ // verify as labels
    V lab(n);for(int v=0;v<n;v++)lab[v]=side[v]?sz[0]+pl[v]:sz[0]-1-pl[v];set<int>L(lab.begin(),lab.end()),D;for(int v=0;v<n;v++)for(int u:g[v])if(v<u){D.insert(abs(lab[u]-lab[v]));if((lab[u]<sz[0])==(lab[v]<sz[0])){puts("WRONG");exit(1);}}
    if((int)L.size()!=n||*L.begin()!=0||*L.rbegin()!=n-1||(int)D.size()!=n-1||*D.rbegin()!=n-1){puts("WRONG");exit(1);}return 1;}
  if(r==0)return 0;}}};
int main(int c,char**v){int N=atoi(v[1]),FIRST=c>2?atoi(v[2]):4,SI=c>4?atoi(v[3]):0,SM=c>4?atoi(v[4]):1;S s;s.rng.seed(1);map<string,string>ours;for(string w:{"0PL","0CL","LCL","00CL","0PCL"})ours[canon(unword(w))]=w;map<string,string>fam;for(int k=1;4*k+3<=N;k+=2){string w;for(int i=0;i<k;i++)w+="0P";fam[canon(unword(w+"0"))]=w+"0";}
 // compare the family with his F on long members and near misses as well
 for(int k=1;k<=60;k++){string w;for(int i=0;i<k;i++)w+="0P";bool f=inF(unword(w+"0"));if(f!=(k%2==1)){puts("FAMILY MISMATCH");return 1;}}
 // every tree drawn in Fig 4.2 with 8..12 nodes, typed from the page image as branches at the bottom node
 {vector<pair<string,G>>fig;auto mk=[&](string nm,vector<pair<int,int>>e){G g(e.size()+1);for(auto&x:e){g[x.first].push_back(x.second);g[x.second].push_back(x.first);}fig.push_back({nm,g});};
  mk("Fig4.2 #2 |V|=8",{{0,1},{1,2},{0,3},{3,4},{0,5},{5,6},{5,7}});
  mk("Fig4.2 #3 |V|=9",{{0,1},{1,2},{1,3},{0,4},{4,5},{0,6},{6,7},{6,8}});
  mk("Fig4.2 #4 |V|=10",{{0,1},{1,2},{1,3},{0,4},{4,5},{5,6},{0,7},{7,8},{7,9}});
  mk("Fig4.2 #5 |V|=10",{{0,1},{1,2},{1,3},{0,4},{4,5},{4,6},{0,7},{7,8},{7,9}});
  mk("Fig4.2 #6 |V|=12",{{0,1},{1,2},{1,3},{0,4},{4,5},{5,6},{4,7},{7,8},{0,9},{9,10},{9,11}});
  set<string>seen;for(auto&x:fig){string k=canon(x.second);printf("%s = %s\n",x.first.c_str(),ours.count(k)?ours[k].c_str():"NOT OURS");seen.insert(k);}printf("distinct %zu\n",seen.size());}
 puts("n  lobsters(max deg 3) inF ours-family Fmismatch | noY,<=1: tot no-alpha | noY,2: tot(minus F) no-alpha | Y: tot no-alpha | class depends on spine | open | wordset equal");
 map<string,G>cur;{G g(4);for(int i=1;i<4;i++){g[0].push_back(i);g[i].push_back(0);}cur[canon(g)]=g;} // K_{1,3}, 4 nodes
 // degree-3 lobsters: each with n>4 has a leaf whose removal keeps max degree 3, unless it is ... keep paths separately
 map<string,G>path;{G g(4);for(int i=0;i<3;i++){g[i].push_back(i+1);g[i+1].push_back(i);}path[canon(g)]=g;}
 map<int,set<string>>wd;function<void(string,int)>gen=[&](string w,int n){if(w.size()>=1){char a=w[0],b=w.back();if((a=='0'||a=='L')&&(b=='0'||b=='L')&&n+1<=N&&w!=string(w.size(),'0')){wd[n+1].insert(canon(unword(w)));}}
   for(auto x:{make_pair('0',1),make_pair('L',2),make_pair('P',3),make_pair('C',4)})if(n+x.second+1<=N)gen(w+x.first,n+x.second);};
 // words whose spine is a longest path: P/C not at v2 or v_{t-1}
 gen("",1);
 for(int n=4;n<=N;n++){long tot=0,f=0,fam_n=0,mis=0,a=0,an=0,b=0,bn=0,y=0,yn=0,dep=0,open=0,idx=0;
  if(n>=FIRST)for(auto&kv:cur){if(idx++%SM!=SI)continue;const G&g=kv.second;tot++;bool F=inF(g),O=fam.count(kv.first);f+=F;fam_n+=O;mis+=F!=O;vector<Cls>cl;classes(g,cl);set<pair<bool,int>>types;for(auto&x:cl)types.insert({x.y,x.fb});
   int cats=0;bool A=false,B=false,Y=false;for(auto&t:types){if(t.first)Y=true;else if(t.second<=1)A=true;else B=true;}cats=A+B+Y;dep+=cats>1;
   if(F&&(A||Y)){puts("F MEMBER WITH A Y-LEG OR <=1 FORBIDDEN");return 1;}
   int r=F&&n>15?0:s.run(g);if(r<0){open++;printf("OPEN %s\n",cl[0].word.c_str());}bool no=r==0;
   if(no&&!F){printf("  no alpha, n=%d, ours: %s, readings:",n,ours.count(kv.first)?ours[kv.first].c_str():"NOT LISTED");set<string>W;for(auto&x:cl)W.insert(x.word);for(auto&w:W)printf(" %s",w.c_str());puts("");}
   if(A){a++;an+=no;}if(B&&!F){b++;bn+=no;}if(Y){y++;yn+=no;}}
  if(n>=FIRST){set<string>mine;for(auto&kv:cur)mine.insert(kv.first);
  printf("%2d %7ld %ld %ld %ld | %ld %ld | %ld %ld | %ld %ld | %ld | %ld | %s\n",n,tot,f,fam_n,mis,a,an,b,bn,y,yn,dep,open,mine==wd[n]?"yes":"NO");fflush(stdout);}
  if(n==N)break;
  map<string,G>nx,np;for(auto*src:{&cur,&path})for(auto&kv:*src){G g=kv.second;for(int i=0;i<n;i++)if(g[i].size()<3){G h=g;h.push_back({i});h[i].push_back(n);if(!lobster(h))continue;bool d3=false;for(auto&x:h)d3|=x.size()==3;string k=canon(h);(d3?nx:np).emplace(k,h);}}
  cur.swap(nx);path.swap(np);}
}
