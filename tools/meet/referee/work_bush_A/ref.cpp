// Referee A's own checker for src/blocks/WRITEUP.md, Theorem 1. Shares no code with src/blocks.
//   ref lines  TABLE                every row of the table, from the definition only
//   ref replay TABLE                the finite argument that serves every word (co-induction, see bush_A.md section 3)
//   ref words  TABLE N [seed]       every word (order of bushes) with at most N nodes: build the whole line, test it
//   ref trees  TABLE N              every tree on at most N nodes (leaf-by-leaf generator, up to isomorphism), its family membership from the
//                                   definition, compared with the set of trees the words give; longest-path statistics
//   ref homes  TABLE                the finite argument from the home sets only;  ref exc TABLE L: words the start set does not serve
//   ref endless TABLE               an endless word on which one never lands on a home set
//   ref tip    TABLE K L            do two endings force different chains all the way back?
//   ref rand   TABLE COUNT NODES SEED   random words with COUNT trees of about NODES nodes (several mixtures)
#include <bits/stdc++.h>
using namespace std; typedef vector<int> V; typedef unsigned long long u64;
static void die(const string&s){printf("WRONG: %s\n",s.c_str());exit(1);}
struct G{int n=0;vector<pair<int,int>>e;V spine;};
vector<vector<int>> bushpar; vector<string> names; // parent list of each bush, node 0 on the spine
static V parse(const string&s){V par,st;for(char c:s)if(c=='('){par.push_back(st.empty()?-1:st.back());st.push_back(par.size()-1);}else st.pop_back();return par;}
static G build(const V&w){G g;for(int a:w){int b=g.n;for(size_t i=0;i<bushpar[a].size();i++){int p=bushpar[a][i];if(p>=0)g.e.push_back({b+p,b+(int)i});g.n++;}if(g.spine.size())g.e.push_back({g.spine.back(),b});g.spine.push_back(b);}return g;}
// the definition: slots 0..n-1 each once, differences 1..n-1 each once, n-1 edges, connected
static bool good(const G&g,const V&l){int n=g.n;if((int)l.size()!=n||(int)g.e.size()!=n-1)return false;vector<char>s(n),d(n);for(int x:l){if(x<0||x>=n||s[x])return false;s[x]=1;}
 for(auto&e:g.e){int k=abs(l[e.first]-l[e.second]);if(!k||d[k])return false;d[k]=1;}V u(n);iota(u.begin(),u.end(),0);function<int(int)>f=[&](int x){return u[x]==x?x:u[x]=f(u[x]);};int c=n;for(auto&e:g.e){int a=f(e.first),b=f(e.second);if(a!=b)u[a]=b,c--;}return c==1;}
struct Row{int low;V l;}; // low = number of slots below the throat
struct Nd{map<int,int>ch;map<pair<int,int>,Row>R;map<int,V>C;int ex[32]={0};unsigned cl=0;};
deque<Nd>T(1);int RT=1;unsigned START=0;vector<unsigned>HOME;int maxlen=0;size_t nR=0,nC=0;int bigR=0;
static void load(const char*f){ifstream in(f);string ln;while(getline(in,ln)){stringstream s(ln);string k;s>>k;if(k=="letters"){string a;while(s>>a){names.push_back(a);bushpar.push_back(parse(a));}}else if(k=="left")s>>RT;else if(k=="start")s>>START;else if(k=="home"){unsigned x;while(s>>x)HOME.push_back(x);}
 else{string w;s>>w;for(char&c:w)if(c==',')c=' ';stringstream q(w);V a;int x;while(q>>x)a.push_back(x);int u=0;for(int y:a){auto it=T[u].ch.find(y);if(it==T[u].ch.end()){T.emplace_back();T[u].ch[y]=T.size()-1;u=T.size()-1;}else u=it->second;}maxlen=max<int>(maxlen,a.size());
  int S,D=0;s>>S;if(k=="R")s>>D;V l;while(s>>x)l.push_back(x);G g=build(a);if(!good(g,l))die("row not graceful: "+ln);if(l[g.spine[0]]!=S)die("first node: "+ln);if(S<0||S>31)die("range");
  if(k=="C"){T[u].C[S]=l;T[u].cl|=1u<<S;nC++;continue;}
  // throat: number of low slots p with every bracket from below p to p or more
  int p=-1,cnt=0;for(int c=1;c<=g.n;c++){bool ok=true;for(auto&e:g.e)ok&=min(l[e.first],l[e.second])<c&&max(l[e.first],l[e.second])>=c;if(ok&&(g.n>1||c==1)){p=c;cnt++;}}
  if(cnt!=1)die("throat: "+ln);if(S>=p)die("first node not below the throat: "+ln);int e=l[g.spine.back()],d=e<p?p-1-e:e-p;if(d!=D)die("depth: "+ln);
  T[u].R[{S,D}]={p,l};T[u].ex[S]|=1u<<D;nR++;bigR=max(bigR,g.n);}}}
typedef vector<pair<int,unsigned>>St; // cuts: (trie node of the letters since the cut, depths available at the cut)
// add letter a: new state without the new cut; M = depths of the new last node; served = some last piece or ring ends here
static St go(const St&s,int a,unsigned&M,bool&served){St t;M=0;served=false;for(auto&c:s){auto it=T[c.first].ch.find(a);if(it==T[c.first].ch.end())continue;int v=it->second;t.push_back({v,c.second});for(int i=0;i<32;i++)if(c.second>>i&1){M|=T[v].ex[i];if(T[v].cl>>i&1)served=true;}}if(M)served=true;return t;}
static bool tails(const St&s,int k){if(k<=0)return true;for(size_t a=0;a<names.size();a++){unsigned M;bool sv;St t=go(s,a,M,sv);if(!sv)return false;if(M)t.push_back({0,M});if(!tails(t,k-1))return false;}return true;}
static void replay(bool homes=false){long tot=0;int k=names.size();vector<unsigned>src;if(!homes)src.push_back(START);for(unsigned h:HOME)src.push_back(h);int used=0;vector<char>reach(HOME.size());
 for(size_t q=0;q<src.size();q++){set<pair<St,int>>seen;vector<pair<St,V>>F{{{{0,src[q]}},V()}};int lw=0;while(!F.empty()){auto x=F.back();F.pop_back();for(int a=0;a<k;a++){tot++;unsigned M;bool sv;St t=go(x.first,a,M,sv);V w=x.second;w.push_back(a);int len=w.size();lw=max(lw,len);
   // words shorter than RT after a landing were served from the older cuts (tails) before the landing was made
   if(!sv&&((q==0&&!homes)||len>=RT)){string z;for(int c:w)z+=names[c]+" ";die("not served from "+to_string(src[q])+": "+z);}
   if(M){t.push_back({0,M});bool land=false;for(size_t h=0;h<HOME.size();h++)if((HOME[h]&M)==HOME[h]){land=true;}
     if(land&&sv&&tails(t,RT-1)){for(size_t h=0;h<HOME.size();h++)if((HOME[h]&M)==HOME[h]){reach[h]=1;break;}continue;}}
   if(t.empty())die("dead state");
   sort(t.begin(),t.end());if(seen.insert({t,min(len,RT)}).second)F.push_back({t,w});}}
  printf("  from set %u: closed, %zu states, longest stretch without a landing %d\n",src[q],seen.size(),lw);used++;}
 printf("replay: %ld cases, every word served, 0 exceptions (start set %u%s, r = %d)\n",tot,START,homes?" not looked at":"",RT);}
mt19937 rng(1);
// builds the whole line: masks at every cut, then a random chain backwards, then pieces laid from the outside in
static bool whole(const V&w,G&g,V&l,int*npieces=0,int*maxd=0){int n=w.size();vector<unsigned>D(n+1);D[0]=START;struct Ch{int i,s,d;Nd*u;};vector<vector<Ch>>in(n+1);
 for(int i=0;i<n;i++)if(D[i]){int u=0;for(int j=i;j<n;j++){auto it=T[u].ch.find(w[j]);if(it==T[u].ch.end())break;u=it->second;for(auto&r:T[u].R)if(D[i]>>r.first.first&1){D[j+1]|=1u<<r.first.second;in[j+1].push_back({i,r.first.first,r.first.second,&T[u]});}if(j==n-1)for(auto&r:T[u].C)if(D[i]>>r.first&1)in[n].push_back({i,r.first,-1,&T[u]});}}
 if(in[n].empty())return false;vector<pair<int,Ch>>P;int j=n;Ch c=in[n][rng()%in[n].size()];while(true){P.push_back({j,c});if(!c.i)break;V k;for(size_t z=0;z<in[c.i].size();z++)if(in[c.i][z].d==c.s)k.push_back(z);if(k.empty())die("chain");j=c.i;c=in[j][k[rng()%k.size()]];}
 reverse(P.begin(),P.end());g=build(w);l.assign(g.n,-1);int A=0,B=g.n-1,base=0,last=-1;bool lastlow=false;
 for(auto&x:P){int b=x.second.i,e=x.first;Nd*u=x.second.u;bool end=x.second.d<0;const V&r=end?u->C[x.second.s]:u->R[{x.second.s,x.second.d}].l;int m=r.size(),p=end?m:u->R[{x.second.s,x.second.d}].low;bool mir=last>=0&&lastlow;int nl=mir?m-p:p; // slots used on the low side
  if(end&&B-A+1!=m)die("last piece size");for(int q=0;q<m;q++){int y=mir?m-1-r[q]:r[q];if(end)l[base+q]=A+y;else l[base+q]=y<nl?A+y:B-(m-1-y);}
  if(!end){A+=nl;B-=m-nl;}last=g.spine[e-1];lastlow=l[last]<A;base+=m;if(maxd&&!end)*maxd=max(*maxd,x.second.d);}
 if(npieces)*npieces=P.size();return true;}
static u64 mixh(u64 x){x+=0x9e3779b97f4a7c15ull;x=(x^x>>30)*0xbf58476d1ce4e5b9ull;x=(x^x>>27)*0x94d049bb133111ebull;return x^x>>31;}
typedef vector<V>Adj;static Adj adj(const G&g){Adj a(g.n);for(auto&e:g.e)a[e.first].push_back(e.second),a[e.second].push_back(e.first);return a;}
static string enc(const Adj&a,int u,int q){vector<string>s;for(int v:a[u])if(v!=q)s.push_back(enc(a,v,u));sort(s.begin(),s.end());string o="(";for(auto&x:s)o+=x;return o+")";}
static string canon(const Adj&a){int n=a.size();V dg(n);vector<int>L;for(int i=0;i<n;i++){dg[i]=a[i].size();if(dg[i]<=1)L.push_back(i);}int left=n;while(left>2){left-=L.size();V M;for(int u:L)for(int v:a[u])if(--dg[v]==1)M.push_back(v);L=M;}string s=enc(a,L[0],-1);if(L.size()>1)s=min(s,enc(a,L[1],-1));return s;}
template<class F>static void words(int N,F f){V w;function<void(int)>rec=[&](int left){for(size_t a=0;a<names.size();a++){int z=bushpar[a].size();if(z>left)continue;w.push_back(a);f(w,N-left+z);rec(left-z);w.pop_back();}};rec(N);}
int main(int c,char**v){string m=v[1];load(v[2]);printf("table: %zu rings, %zu last pieces, all rows right from the definition; longest ring %d nodes, %d letters; home:",nR,nC,bigR,maxlen);for(unsigned h:HOME){printf(" {");for(int i=0;i<32;i++)if(h>>i&1)printf("%d",i);printf("}");}puts("");
 if(!START||names.empty()||!nR)die("empty table");
 if(m=="replay")replay();
 if(m=="homes")replay(true); // only the home sets (when the start set has exceptions)
 if(m=="words"){int N=atoi(v[3]);if(c>4)rng.seed(atoi(v[4]));V cnt(N+1);int mp=0,md=0;words(N,[&](const V&w,int n){G g;V l;int np=0;string z;if(!whole(w,g,l,&np,&md)){for(int a:w)z+=names[a]+" ";die("no line for "+z);}if(!good(g,l)||g.n!=n){for(int a:w)z+=names[a]+" ";die("bad line for "+z);}mp=max(mp,np);cnt[n]++;});for(int n=1;n<=N;n++)printf("%d nodes: %d words, each built and tested\n",n,cnt[n]);printf("0 wrong; most pieces %d, deepest hand-over %d\n",mp,md);}
 if(m=="rand"){int K=atoi(v[3]),Z=atoi(v[4]);rng.seed(atoi(v[5]));int big=0,md=0,mp=0;for(int k=0;k<K;k++){vector<double>p(names.size());for(auto&x:p)x=pow((rng()%1000+1)/1000.0,k%3==0?1:k%3==1?4:0.0001);if(k%4==3)p[0]+=5;discrete_distribution<int>d(p.begin(),p.end());V w;int z=0;while(true){int a=d(rng);if(z+(int)bushpar[a].size()>Z)break;w.push_back(a);z+=bushpar[a].size();}G g;V l;if(!whole(w,g,l,&mp,&md)||!good(g,l))die("random");big=max(big,g.n);}printf("%d random trees, largest %d nodes, 0 wrong\n",K,big);}
 // tip: P = u^k, u one or two letters; endings T1, T2: the last cut of P where some chain of pieces for P T1 and some chain for P T2 have the same
 // depth. Up to there the two lines can use the same rings.
 if(m=="tip"){int K=atoi(v[3]),TL=atoi(v[4]),k=names.size();vector<V>Us,Ts{V()};for(int a=0;a<k;a++){Us.push_back({a});for(int b=0;b<k;b++)if(a!=b)Us.push_back({a,b});}
  for(size_t i=0;i<Ts.size();i++)if((int)Ts[i].size()<TL)for(int a=0;a<k;a++){V t=Ts[i];t.push_back(a);Ts.push_back(t);}
  auto nm=[&](const V&w){string z;for(int a:w)z+=names[a]+" ";return z.empty()?string("(nothing)"):z;};int worst=0;
  for(auto&u:Us){V P;while((int)P.size()<K)P.insert(P.end(),u.begin(),u.end());map<vector<unsigned>,V>sig;
   for(auto&t:Ts){V w=P;w.insert(w.end(),t.begin(),t.end());int n=w.size();vector<unsigned>F(n+1),B(n+1);F[0]=START;for(int i=0;i<n;i++)if(F[i]){int q=0;for(int j=i;j<n;j++){auto it=T[q].ch.find(w[j]);if(it==T[q].ch.end())break;q=it->second;for(int s=0;s<32;s++)if(F[i]>>s&1)F[j+1]|=T[q].ex[s];}}
     B[n]=~0u;for(int i=n-1;i>=0;i--){int q=0;for(int j=i;j<n;j++){auto it=T[q].ch.find(w[j]);if(it==T[q].ch.end())break;q=it->second;for(int s=0;s<32;s++)if(T[q].ex[s]&B[j+1])B[i]|=1u<<s;if(j==n-1)B[i]|=T[q].cl;}}
     vector<unsigned>g;for(int i=1;i<=(int)P.size();i++)g.push_back(F[i]&B[i]);sig.emplace(g,t);}
   for(auto i=sig.begin();i!=sig.end();++i)for(auto j=next(i);j!=sig.end();++j){int z=P.size()-1;while(z>=0&&!(i->first[z]&j->first[z]))z--;int back=P.size()-1-z;if(back>worst){worst=back;printf("(%s)*: endings %s| %s: last common cut and depth %d letters before the end of the period part%s\n",nm(u).c_str(),nm(i->second).c_str(),nm(j->second).c_str(),back,z<0?" (NONE)":"");}}}
  printf("tip: %zu periods, words of %d letters, %zu endings of at most %d letters; most letters to go back: %d\n",Us.size(),K,Ts.size(),TL,worst);}
 // endless: an explicit endless word on which no landing is possible from a set (a cycle in the state graph), with the depths along one period
 if(m=="endless"){vector<unsigned>src{START};for(unsigned h:HOME)src.push_back(h);for(unsigned h0:src){map<St,int>id;vector<St>q;vector<vector<pair<int,int>>>E;vector<int>par,pa;auto get=[&](St t,int p,int a){auto r=id.emplace(t,q.size());if(r.second)q.push_back(t),E.emplace_back(),par.push_back(p),pa.push_back(a);return r.first->second;};get({{0,h0}},-1,-1);
   for(size_t i=0;i<q.size();i++)for(size_t a=0;a<names.size();a++){unsigned M;bool sv;St t=go(q[i],a,M,sv);bool land=false;if(M){t.push_back({0,M});for(unsigned h:HOME)land|=(h&M)==h;if(land)land=sv&&tails(t,RT-1);}if(!land){sort(t.begin(),t.end());int z=get(t,i,a);E[i].push_back({(int)a,z});}}
   // shortest cycle
   int best=1e9;V bw,bp;for(size_t s=0;s<q.size();s++){map<int,pair<int,int>>from;vector<int>o{(int)s};bool ok=false;for(size_t i=0;i<o.size()&&!ok&&o.size()<4000;i++)for(auto&e:E[o[i]]){if(e.second==(int)s){V w{e.first};for(int x=o[i];x!=(int)s;x=from[x].first)w.push_back(from[x].second);reverse(w.begin(),w.end());if((int)w.size()<best){best=w.size();bw=w;bp.clear();for(int x=s;par[x]>=0;x=par[x])bp.push_back(pa[x]);reverse(bp.begin(),bp.end());}ok=true;break;}if(!from.count(e.second)&&e.second!=(int)s){from[e.second]={o[i],e.first};o.push_back(e.second);}}if(best==1)break;}
   printf("from %u: %zu states;",h0,q.size());if(best>1e8){puts(" no cycle");continue;}printf(" endless word without a landing:");for(int a:bp)printf(" %s",names[a].c_str());printf(" then for ever");for(int a:bw)printf(" %s",names[a].c_str());puts("");
   St t{{0,h0}};V w=bp;for(int k=0;k<40;k++)for(int a:bw)w.push_back(a);printf("   depths at the cuts (last 12):");for(size_t i=0;i<w.size();i++){unsigned M;bool sv;t=go(t,w[i],M,sv);if(M)t.push_back({0,M});if(i+12>=w.size()){printf(" {");for(int d=0;d<32;d++)if(M>>d&1)printf("%d",d);printf("}");}}puts("");}}
 if(m=="exc"){int Lm=atoi(v[3]);V w;map<string,int>ex;long tot=0;function<void(St)>rec=[&](St s){for(size_t a=0;a<names.size();a++){unsigned M;bool sv;St t=go(s,a,M,sv);if(M)t.push_back({0,M});w.push_back(a);tot++;if(!sv){string z;for(int c:w)z+=names[c]+" ";printf("  not served: %s\n",z.c_str());}if((int)w.size()<Lm)rec(t);w.pop_back();}};rec({{0,START}});printf("exc: %ld words to %d letters\n",tot,Lm);
  // state graph from the start (landings cut to one home set, whose own replay is run separately): which states can still meet an unserved word
  map<St,int>id;vector<vector<pair<int,int>>>E;vector<vector<int>>X;vector<St>q;auto get=[&](St s){sort(s.begin(),s.end());auto r=id.emplace(s,q.size());if(r.second)q.push_back(s),E.emplace_back(),X.emplace_back();return r.first->second;};get({{0,START}});
  for(size_t i=0;i<q.size();i++)for(size_t a=0;a<names.size();a++){unsigned M;bool sv;St t=go(q[i],a,M,sv);if(!sv)X[i].push_back(a);if(M){t.push_back({0,M});bool land=false;for(unsigned h:HOME)land|=(h&M)==h;if(land&&sv&&tails(t,RT-1))continue;}int z=get(t);E[i].push_back({a,z});}
  vector<char>co(q.size());bool c2=true;for(size_t i=0;i<q.size();i++)co[i]=!X[i].empty();while(c2){c2=false;for(size_t i=0;i<q.size();i++)if(!co[i])for(auto&e:E[i])if(co[e.second])co[i]=1,c2=true;}
  for(size_t i=0;i<q.size();i++)if(co[i]){printf("  state %zu:",i);for(auto&e:E[i])if(co[e.second])printf(" %s->%d",names[e.first].c_str(),e.second);for(int a:X[i])printf(" UNSERVED on %s",names[a].c_str());puts("");}
  // home sets alone
  START=HOME.empty()?1:HOME[0];}
 if(m=="trees"){int N=atoi(v[3]);vector<unordered_set<string>>W(N+1);words(N,[&](const V&w,int n){W[n].insert(canon(adj(build(w))));});vector<Adj>cur{Adj(1)};
  for(int n=1;n<=N;n++){if(n>1){unordered_set<string>s;vector<Adj>nx;for(auto&a:cur)for(int u=0;u<n-1;u++){Adj b=a;b.push_back({u});b[u].push_back(n-1);if(s.insert(canon(b)).second)nx.push_back(b);}cur.swap(nx);}
   long fam=0,mis=0,every=0,none=0;string ex1,ex2;for(auto&a:cur){V par(n),dep(n),sz(n);int best=-1;vector<pair<int,bool>>res;bool any=false;for(int s=0;s<n;s++){V o{s};par[s]=-1;dep[s]=0;for(size_t i=0;i<o.size();i++)for(int x:a[o[i]])if(x!=par[o[i]])par[x]=o[i],dep[x]=dep[o[i]]+1,o.push_back(x);
      for(int t=s;t<n;t++){vector<char>on(n);for(int x=t;x>=0;x=par[x])on[x]=1;fill(sz.begin(),sz.end(),1);bool ok=true;for(int i=n-1;i>=0;i--){int x=o[i];if(on[x])ok&=sz[x]<=4;else sz[par[x]]+=sz[x];}any|=ok;res.push_back({dep[t],ok});best=max(best,dep[t]);}}
     bool e=true,some=false;for(auto&r:res)if(r.first==best){e&=r.second;some|=r.second;}string k=canon(a);bool inw=W[n].count(k);if(inw!=any)mis++;if(any){fam++;if(e)every++;else if(ex1.empty())ex1=k;if(!some){none++;if(ex2.empty())ex2=k;}}}
   printf("n=%d: %zu trees, in the family %ld, given by words %zu, mismatches %ld | every longest path is a spine %ld%s%s | no longest path is %ld %s\n",n,cur.size(),fam,W[n].size(),mis,every,ex1.empty()?"":", first exception ",ex1.c_str(),none,ex2.c_str());fflush(stdout);if(mis)die("family");}}
}
