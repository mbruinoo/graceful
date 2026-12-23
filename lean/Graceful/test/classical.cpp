// Tests of the classical statements in lean/Graceful/Classical/ on every small tree.  Table: Classical/STATUS.md.
// Written from the Lean statements; shares no code with src/ or tools/.
//   g++ -O2 -fopenmp -o classical classical.cpp
//   ./classical trees N M    all trees: depth sets to N nodes, all graceful labellings to M nodes (M <= N)
//   ./classical pairs K      two-tree constructions, every pair of labelled trees with at most K nodes each
//   ./classical paths N      paths to N nodes
//   ./classical kotzig E D   gracefully labelled trees to E edges; move graph, exact diameter to D edges
//   Every failure is printed.  Exit code 2 if a statement fails that is not marked "(before repair)".
//   ./classical graphs E     all graphs with E edges and lengths 1..E on the labels 0..E
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <map>
#include <set>
#include <algorithm>
#include <functional>
#include <unordered_map>
using namespace std; typedef unsigned u32; typedef vector<vector<int>> Adj;
struct Test{string name;long long cases=0,fails=0;vector<string> bad;};
static vector<Test> tests; static map<string,int> tid;
static void rec(const string&nm,bool ok,function<string()> why=[]{return string();}){
  auto it=tid.find(nm);int i;if(it==tid.end()){i=tests.size();tid[nm]=i;tests.push_back(Test());tests[i].name=nm;}else i=it->second;
  tests[i].cases++;if(!ok){tests[i].fails++;tests[i].bad.push_back(why());}}
static int unexpected=0;
static void report(){for(auto&t:tests){bool old=t.name.find("(before repair)")!=string::npos;printf("%-42s cases %9lld  failures %7lld%s\n",t.name.c_str(),t.cases,t.fails,t.fails&&!old?"  UNEXPECTED":"");
    for(auto&x:t.bad)printf("      fails: %s\n",x.c_str());if(t.fails&&!old)unexpected++;}
  printf(unexpected?"%d STATEMENTS FAIL UNEXPECTEDLY\n":"no unexpected failure\n",unexpected);}
static string show(const Adj&a){string s;char b[32];for(int i=0;i<(int)a.size();i++)for(int j:a[i])if(i<j){sprintf(b,"%d-%d ",i,j);s+=b;}return to_string(a.size())+" nodes: "+s;}
// ---- rooted trees, interned by the sorted list of their branches
struct VH{size_t operator()(const vector<int>&k)const{size_t h=k.size();for(int x:k)h=(h^x)*0x9E3779B97F4A7C15ull,h^=h>>29;return h;}};
static unordered_map<vector<int>,int,VH> ids; static vector<vector<int>> kids; static vector<int> rn; static vector<u32> D,G;
static int intern(vector<int> k){sort(k.begin(),k.end());auto it=ids.find(k);if(it!=ids.end())return it->second;
  int i=kids.size();ids[k]=i;kids.push_back(k);int n=1;for(int c:k)n+=rn[c];rn.push_back(n);D.push_back(0);G.push_back(0);return i;}
static int rid(const Adj&a,int v,int p){vector<int>k;for(int w:a[v])if(w!=p)k.push_back(rid(a,w,v));return intern(k);}
static vector<int> allIds(const Adj&a){int m=a.size();vector<int>o{0},p(m,-1),dn(m),up(m,-1),r(m);for(int i=0;i<(int)o.size();i++)for(int w:a[o[i]])if(w!=p[o[i]]){p[w]=o[i];o.push_back(w);}
  for(int i=m-1;i>=0;i--){int v=o[i];vector<int>k;for(int w:a[v])if(w!=p[v])k.push_back(dn[w]);dn[v]=intern(k);}
  for(int v:o){vector<int>k;for(int w:a[v])k.push_back(w==p[v]?up[v]:dn[w]);r[v]=intern(k);for(int w:a[v])if(w!=p[v]){vector<int>q;bool cut=false;for(int x:k){if(!cut&&x==dn[w])cut=true;else q.push_back(x);}up[w]=intern(q);}}return r;}
static void unroll(int id,int p,Adj&a){int v=a.size();a.push_back({});if(p>=0){a[p].push_back(v);a[v].push_back(p);}for(int c:kids[id])unroll(c,v,a);}
static Adj unroll(int id){Adj a;unroll(id,-1,a);return a;}
static vector<int> dist(const Adj&a,int v){vector<int>d(a.size(),-1),q{v};d[v]=0;for(size_t i=0;i<q.size();i++)for(int w:a[q[i]])if(d[w]<0){d[w]=d[q[i]]+1;q.push_back(w);}return d;}
static int farOf(const Adj&a,int v){int f=0;for(int d:dist(a,v))f+=d%2==0;return f;}
static int diam(const Adj&a){int m=0;for(int v=0;v<(int)a.size();v++)for(int d:dist(a,v))m=max(m,d);return m;}
static bool caterpillar(const Adj&a){int n=a.size();if(n<=2)return true;for(int v=0;v<n;v++){int k=0;for(int w:a[v])k+=a[w].size()>1;if(a[v].size()>1&&k>2)return false;}return true;}
static vector<int> centre(const Adj&a){int e=1e9;vector<int>r;for(int v=0;v<(int)a.size();v++){auto d=dist(a,v);int m=*max_element(d.begin(),d.end());if(m<e){e=m;r.clear();}if(m==e)r.push_back(v);}return r;}
static Adj subdivide(const Adj&a){int n=a.size();Adj b(n);for(int i=0;i<n;i++)for(int j:a[i])if(i<j){int k=b.size();b.push_back({i,j});b[i].push_back(k);b[j].push_back(k);}return b;}
static bool isStar(const Adj&a,const vector<int>&S){int m=S.size();if(m<=2)return true;int e=0,big=0;set<int>s(S.begin(),S.end());for(int v:S){int d=0;for(int w:a[v])d+=s.count(w);e+=d;big=max(big,d);}return big==m-1&&e==2*(m-1);}
static vector<vector<int>> comps(const Adj&a,int c){vector<vector<int>>r;for(int w:a[c]){vector<int>q{w};vector<int>par{c};for(size_t i=0;i<q.size();i++)for(int x:a[q[i]])if(x!=par[i]){q.push_back(x);par.push_back(q[i]);}r.push_back(q);}return r;}
// ---- union-find enumeration of all labelled trees
static thread_local int n,A,B,par_[32],eu[32],ev[32];
static int fd(int x){while(par_[x]!=x)x=par_[x];return x;}
static Adj cur(){Adj a(n);for(int i=0;i<n-1;i++){a[eu[i]].push_back(ev[i]);a[ev[i]].push_back(eu[i]);}return a;}
static thread_local function<void()> hit;
static void arec(int s){if(s==n-1){hit();return;}for(int i=max(0,s-B+1);i<A&&i<=s;i++){int x=fd(i),y=fd(A+s-i);if(x==y)continue;par_[x]=y;eu[s]=i;ev[s]=A+s-i;arec(s+1);par_[x]=x;}}
static void grec(int l){if(!l){hit();return;}for(int i=0;i+l<n;i++){int x=fd(i),y=fd(i+l);if(x==y)continue;par_[x]=y;eu[l-1]=i;ev[l-1]=i+l;grec(l-1);par_[x]=x;}}
static void allAlpha(int nn,function<void()> f){n=nn;hit=f;for(A=1;A<n;A++){B=n-A;for(int i=0;i<n;i++)par_[i]=i;arec(0);}} // nodes 0..A-1 and A..n-1 are the classes, by position
static void allGraceful(int nn,function<void()> f){n=nn;hit=f;for(int i=0;i<n;i++)par_[i]=i;grec(n-1);}
static bool vbTest(int a,int b,int E){if(a<b)swap(a,b);for(int r=2;2*r<=E;r++)for(int x=0;x<=min(r-1,b);x++)if(!(r%2&&x%2)&&a==(b+2-x)*(r-1)-x)return true;return false;} // Van Bussel Thm 3
static int alphaSize(const Adj&a){int m=a.size();auto d=dist(a,0);vector<int>P,Q;for(int i=0;i<m;i++)(d[i]%2?Q:P).push_back(i);vector<int>p(m);sort(P.begin(),P.end());int best=0;
  vector<int>x(P.size()),y(Q.size());for(size_t i=0;i<x.size();i++)x[i]=i;
  vector<pair<int,int>>e;for(int i:P)for(int j:a[i])e.push_back({i,j});
  do{for(size_t i=0;i<x.size();i++)p[P[i]]=x[i];for(size_t i=0;i<y.size();i++)y[i]=i;
    do{for(size_t i=0;i<y.size();i++)p[Q[i]]=y[i];u32 s=0;for(auto&t:e)s|=1u<<(p[t.first]+p[t.second]);best=max(best,__builtin_popcount(s));if(best==m-1)return best;}while(next_permutation(y.begin(),y.end()));
  }while(next_permutation(x.begin(),x.end()));return best;}

static void trees(int N,int M){
  // every free tree once, grown by leaves; this also interns every rooted tree to N nodes, so the tables below are read-only
  vector<vector<int>> fr(N+1);map<int,int> asize;auto key=[&](const Adj&a){auto r=allIds(a);return *min_element(r.begin(),r.end());};
  fr[1]={intern({})};for(int k=2;k<=N;k++){set<int>s;for(int t:fr[k-1]){Adj a=unroll(t);for(int v=0;v<k-1;v++){Adj b=a;b.push_back({v});b[v].push_back(k-1);s.insert(key(b));}}fr[k].assign(s.begin(),s.end());}
  D[0]=G[0]=1;size_t interned=kids.size();
  // every labelling feeds the tables D (positions of the root) and G (graceful labels of the root)
  long long labs=0,glabs=0;vector<string> b1,b2,b3;
  #pragma omp parallel for collapse(2) schedule(dynamic) reduction(+:labs)
  for(int k=N;k>=2;k--)for(int a0=1;a0<32;a0++){if(a0>=k)continue;n=k;A=a0;B=n-A;hit=[&]{labs++;Adj a=cur();auto id=allIds(a);
      for(int v=0;v<n;v++){u32 bit=1u<<(v<A?v:v-A);if(!(D[id[v]]&bit)){
        #pragma omp atomic
        D[id[v]]|=bit;}}
      // Shiue-Lu, count for the s shortest edges (labels 1..s are the sums n-2, n-3, ...), and Lemma 2.6
      int dg[32]={0};bool ok=true,ok26=true;
      for(int s=1;s<n;s++){int e=n-1-s;dg[eu[e]]++;dg[ev[e]]++;int P=0,used=0;for(int v=0;v<n;v++){P+=dg[v]*(v<A?A-1-v:n-1-v);used+=dg[v]>0;}
        ok&=P==s*(s-1)/2;if(used-s>1){bool star=true;for(int j=e;j<n-1;j++)star&=!(dg[eu[j]]>1&&dg[ev[j]]>1);if(star)ok26=false;}}
      int S=0;for(int v=0;v<n;v++)S+=((int)a[v].size()-1)*(v<A?2*v-A+1:2*(v-A)-B+1);
      if(!ok||!ok26||S){
        #pragma omp critical
        {if(!ok)b1.push_back(show(a));if(!ok26)b2.push_back(show(a));if(S)b3.push_back(show(a));}}};
    for(int i=0;i<n;i++)par_[i]=i;arec(0);}
  {const char*nm[3]={"SL12 eq(3)","SL12 Lemma 2.6","balance identity"};vector<string>*bb[3]={&b1,&b2,&b3};for(int i=0;i<3;i++){for(auto&x:*bb[i])rec(nm[i],false,[&]{return x;});rec(nm[i],true);tests[tid[nm[i]]].cases=labs;}}
  #pragma omp parallel for collapse(2) schedule(dynamic) reduction(+:glabs)
  for(int k=M;k>=2;k--)for(int f0=0;f0<32;f0++){if(k<3?f0>0:f0>1)continue;n=k;hit=[&]{glabs++;Adj a=cur();auto id=allIds(a);for(int v=0;v<n;v++){u32 bit=1u<<v;if(!(G[id[v]]&bit)){
        #pragma omp atomic
        G[id[v]]|=bit;}}};
    for(int i=0;i<n;i++)par_[i]=i;par_[0]=n-1;eu[n-2]=0;ev[n-2]=n-1;if(k<3){grec(n-2);continue;}int i=f0,j=f0+n-2;par_[fd(i)]=fd(j);eu[n-3]=i;ev[n-3]=j;grec(n-3);} // split on the edge of length n-2
  if(kids.size()!=interned){puts("a labelled tree was not in the list of trees");exit(1);}
  printf("alpha-labellings (both names of the classes) to %d nodes: %lld; graceful labellings to %d nodes: %lld\n",N,labs,M,glabs);
  auto dset=[&](const Adj&a,int v){return D[rid(a,v,-1)];};auto gset=[&](const Adj&a,int v){return G[rid(a,v,-1)];};
  vector<long long> noA(N+1),no0c(N+1),no0u(N+1),q21(N+1),deg3(N+1);
  for(int k=1;k<=N;k++)for(int t:fr[k]){Adj a=unroll(t);auto w=[&]{return show(a);};int di=diam(a);bool cat=caterpillar(a),al=D[t]!=0;noA[k]+=!al;
    int lv=0,mx=0;for(auto&x:a){lv+=x.size()==1;mx=max(mx,(int)x.size());}
    if(cat)rec("R67 Thm 2 caterpillar",al,w);
    if(cat){vector<int>ec;for(int v=0;v<k;v++){auto d=dist(a,v);ec.push_back(*max_element(d.begin(),d.end()));}for(int v=0;v<k;v++){bool ok=ec[v]==di;for(int x:a[v])ok|=ec[x]==di;if(ok)rec("HH01 end of a caterpillar on 0",dset(a,v)&1,w);}}
    if(mx<=3&&!al&&k<=13)rec("BCMRS12 deficit 1 at degree 3",alphaSize(a)==k-2,w);
    if(di==4&&!cat)rec("R67 Thm 3 / HKR82 Thm 4.1",!al,w);
    if(k<=6)rec("R67 smallest tree without",al,w);
    {auto d=dist(a,0);bool any=false;for(int side=0;side<2;side++){bool ok=true;int m=0;for(int v=0;v<k;v++){if(d[v]%2==side){m++;ok&=a[v].size()%2==1;}else ok&=a[v].size()%2==0;}
        any|=ok&&((m*(m-1)/2+k*(k-1)/2)%2);}
      if(any)rec("BCMRS12 parity property",!al,w);if(mx<=3&&k>=15){rec("BCMRS12 Question 6.2.1",any==!al,w);}}
    if(di==4){bool has=false;for(int c:centre(a)){int leg=0;for(int x:a[c])leg+=a[x].size()>=2;has|=leg>=3;}if(has)rec("SL12 Cor 2.1",!al,w);}
    for(int c=0;c<k;c++){auto C=comps(a,c);bool st=true;vector<int>e;for(auto&S:C){st&=isStar(a,S);e.push_back(S.size()-1);}if(!st||C.empty())continue;sort(e.rbegin(),e.rend());int two=e[0]+(e.size()>1?e[1]:0);
      if(e.size()<2){rec("SL12 Thm 2.3, 1 branch (before repair)",!al,w);continue;}if(two<farOf(a,c)-1)rec("SL12 Thm 2.3",!al,w);}
    {// comet S_{k,q}: a node whose branches are bare paths of q nodes
      for(int c=0;c<k;c++){int K=a[c].size();if(K<3)continue;auto C=comps(a,c);int q=C[0].size();bool ok=true;for(auto&S:C){ok&=(int)S.size()==q;for(int v:S)ok&=a[v].size()<=2;}if(!ok)continue;
        if(K>4*(q-1))rec(q==1?"SL12 Thm 2.2, q=1 (before repair)":"SL12 Thm 2.2",!al,w);if(q==3)rec("SL12 Cor 2.2",al==(K<=4),w);
        if(q==2&&k<=13)rec("RS95 Cor 9",alphaSize(a)==(5*(k-1)+4)/6,w);}}
    // subdivisions
    if(2*k-1<=N&&k>=2){Adj b=subdivide(a);u32 da=dset(b,0);bool odd=true;for(auto&x:a)odd&=x.size()%2;if(odd&&k%4==0)rec("HKR82 Thm 3.3",!da,w);
      if(di==3){vector<int>c=centre(a);int r=a[c[0]].size()-1,s=a[c[1]].size()-1;rec("HKR82 Thm 3.2",(da!=0)==(abs(r-s)<=1),w);}
      if(2*k-1<=M)rec("BF98 Thm 3 subdivision",gset(b,0)!=0,w);}
    if(k<=min(N,12)){asize[t]=al?k-1:alphaSize(a);int s=asize[t];rec("RS95 Thm 14 not rounded (before repair)",7*s>=5*k,[&]{return show(a)+" size "+to_string(s);});rec("RS95 Thm 14 rounded down",s>=5*k/7,w);
      for(int v=1;v<k;v++){ // delete the edge above v (nodes are numbered from the root down)
        vector<int>q{v};int p=-1;for(int x:a[v])if(x<v)p=x;vector<int>pp{p};for(size_t i=0;i<q.size();i++)for(int x:a[q[i]])if(x!=pp[i]){q.push_back(x);pp.push_back(q[i]);}
        set<int>S(q.begin(),q.end());Adj P[2];vector<int>ix(k);for(int x=0;x<k;x++){int z=S.count(x);ix[x]=P[z].size();P[z].push_back({});}
        for(int x=0;x<k;x++)for(int y:a[x])if(S.count(x)==S.count(y))P[S.count(x)][ix[x]].push_back(ix[y]);
        rec("RS95 Lemma 1",s>=asize.at(key(P[0]))+asize.at(key(P[1])),w);}}
    // Theorem J in the wider form is checked through every last branch
    for(int c=0;c<k;c++)for(int x:a[c]){vector<int>rest;for(int y:a[c])if(y!=x)rest.push_back(rid(a,y,c));int X=intern(rest),C=rid(a,x,c),T=rid(a,c,-1);Adj aX=unroll(X),aC=unroll(C);int f=farOf(aX,0),nc=rn[C]-farOf(aC,0);
      u32 all=(1u<<f)-1;if(D[X]==all&&(D[C]&all)==all&&nc<=f)rec("Theorem J (wide)",D[T]==(1u<<farOf(a,c))-1,w);}
    // the note: Corollary 1, Lemma 4, Proposition 3 (wide node), Corollary V
    for(int c=0;c<k;c++){u32 T=D[rid(a,c,-1)];int m=a[c].size();vector<int>C,nc,F;for(int x:a[c]){int r=rid(a,x,c);C.push_back(r);Adj b=unroll(r);F.push_back(farOf(b,0));nc.push_back(rn[r]-F.back());}
      for(int i=0;i<m;i++){vector<int>rest;for(int j=0;j<m;j++)if(j!=i)rest.push_back(C[j]);int X=intern(rest),f=farOf(unroll(X),0);u32 both=D[X]&D[C[i]];
        for(int d=0;d<f;d++)if(both>>d&1)rec("note Cor. 1",f+nc[i]==farOf(a,c)&&(T>>(f-1-d)&1)&&(T>>(nc[i]+d)&1),w);}
      if(m==1)rec("note Lemma 4 leaf at an end position",(T&1)==(D[C[0]]&1),w);
      if(al){int f=farOf(a,c),kk=k-f-m,h=0;for(int x:a[c])h+=a[x].size()>=2;int e=h-2-kk;rec("note Prop. 3 wide node",e<=0||e*e<=2*kk*(f-1),w);if(kk==0)rec("note Prop. 3, k = 0",h<=2,w);}
      // Corollary V: ok[S] = the branches of S can be hung in some order that meets condition (i); t depends on S only
      vector<char>ok(1u<<m);vector<int>t(1u<<m);ok[0]=1;u32 full=(1u<<m)-1;bool last=false;for(u32 S=0;S<=full;S++)if(ok[S])for(int i=0;i<m;i++)if(!(S>>i&1)){u32 S2=S|1u<<i;t[S2]=t[S]+nc[i];if(D[C[i]]>>t[S]&1)ok[S2]=1;if(S2==full&&k<=M&&(G[C[i]]>>t[S]&1))last=true;}
      if(ok[full])rec("note Cor. V, alpha form",T&1,w);if(last)rec("note Cor. V, last branch graceful",G[rid(a,c,-1)]&1,w);}
    if(k>M)continue;
    bool gr=G[t]!=0;rec("graceful tree conjecture",gr,w);if(lv<5)rec("HKR82 Thm 2.5",gr,w);if(di==5)rec("HH01 diameter 5",gr,w);{int f=farOf(a,0);if(min(f,k-f)<=4)rec("HKR82 colour class <= 4",gr,w);}
    if(di==4){int c=centre(a)[0];bool ok=a[c].size()==3;for(int x:a[c])ok&=a[x].size()>=2;if(ok)rec("HKR82 Thm 4.2 (as read)",gset(a,c)&1,w);}
    // Van Bussel
    {vector<int>c=centre(a);bool z=false;for(int v:c)z|=gset(a,v)&1;no0c[k]+=!z;bool inD=false;if(di==4&&a[c[0]].size()==2){int x=a[a[c[0]][0]].size()-1,y=a[a[c[0]][1]].size()-1;inD=!vbTest(x,y,k-1);rec("VB04 Thm 3",z==!inD,w);}
      if(di<=4)rec("VB04 Thm 5",z==!inD,w);rec("VB04 Conjecture 4",z==!inD,w);
      // class D': some node w with a bare path (0 or more edges) to v; the rest is a D tree with centre w
      vector<int> bad;for(int v=0;v<k;v++)if(!(gset(a,v)&1))bad.push_back(v);no0u[k]+=!bad.empty();
      set<int> stuck;for(int v=0;v<k;v++){int p=-1,x=v;bool ok=false;while(true){vector<int>nb;for(int y:a[x])if(y!=p)nb.push_back(y);
            if(nb.size()==2){int s[2];bool st=true;for(int i=0;i<2;i++){int cc=a[nb[i]].size()-1;s[i]=cc;st&=cc>=1;for(int y:a[nb[i]])if(y!=x)st&=a[y].size()==1;}ok=st&&!vbTest(s[0],s[1],s[0]+s[1]+2);break;}
            if(nb.size()!=1)break;p=x;x=nb[0];}if(ok)stuck.insert(v);}
      rec("VB04 Conjecture 6",bad.empty()==stuck.empty(),w);if(di<=4&&stuck.empty())rec("VB04 Thm 7 (1)",bad.empty(),w);if(di<=4){if(0)rec("VB04 Thm 7 (1)",stuck.empty()?bad.empty():true,w);if(!stuck.empty())rec("VB04 Thm 7 (2)",[&]{set<int>o;for(int v:bad)o.insert(rid(a,v,-1));return o.size()==1;}(),w);}
      rec("stuck nodes = far ends of D'",bad==vector<int>(stuck.begin(),stuck.end()),w);}
  }
  // Kotzig 1973: replace an edge by a longer path; list what has no alpha-labelling
  int last=0;string ls;long long fam=0;for(int k=2;k<=7&&k<N;k++)for(int t:fr[k]){Adj a=unroll(t);for(int u=0;u<k;u++)for(int v:a[u])if(u<v){fam++;Adj b=a;int x=u,y=v;for(int L=2;(int)b.size()<N;L++){int z=b.size();b.push_back({x,y});*find(b[x].begin(),b[x].end(),y)=z;*find(b[y].begin(),b[y].end(),x)=z;x=z;
        if(!dset(b,0)&&L>=last){if(L>last)ls="";last=L;ls=show(a)+" edge "+to_string(u)+"-"+to_string(v);}}}}
  report();
  printf("trees without alpha-labelling, n=1..%d:",N);for(int k=1;k<=N;k++)printf(" %lld",noA[k]);
  printf("\nnot 0-centred, n=1..%d:",M);for(int k=1;k<=M;k++)printf(" %lld",no0c[k]);printf("\nnot 0-ubiquitous, n=1..%d:",M);for(int k=1;k<=M;k++)printf(" %lld",no0u[k]);
  printf("\nKotzig 1973 subdivision: %lld (tree to 7 nodes, edge) families followed to %d nodes; longest replacing path with no alpha-labelling has %d edges, e.g. %s\n",fam,N,last,ls.c_str());
}
struct L{int n;vector<pair<int,int>>e;int g;}; // g = largest label of the low class, -1 if not alpha
static vector<L> labelled(int K){vector<L>r;r.push_back({1,{},0});for(int k=2;k<=K;k++)allGraceful(k,[&]{L x{n,{},-1};int lo=0,hi=n;for(int i=0;i<n-1;i++){x.e.push_back({eu[i],ev[i]});lo=max(lo,eu[i]);hi=min(hi,ev[i]);}if(lo<hi)x.g=lo;r.push_back(x);});return r;}
static int good(int m,const vector<pair<int,int>>&e){ // 0 not graceful, 1 graceful, 2 alpha
  if((int)e.size()!=m-1)return 0;u32 s=0;vector<int>p(m);for(int i=0;i<m;i++)p[i]=i;function<int(int)>f=[&](int x){return p[x]==x?x:p[x]=f(p[x]);};int lo=0,hi=m;
  for(auto&x:e){int a=min(x.first,x.second),b=max(x.first,x.second);if(a<0||b>=m||a==b||(s>>(b-a)&1))return 0;s|=1u<<(b-a);if(f(a)==f(b))return 0;p[f(a)]=f(b);lo=max(lo,a);hi=min(hi,b);}return lo<hi?2:1;}
static void pairs(int K){auto Ls=labelled(K);
  for(auto&X:Ls)if(X.g>=0)for(auto&Y:Ls){int s=X.g+1,n1=X.n,n2=Y.n,N=n1+n2;auto w=[&]{return "sizes "+to_string(n1)+", "+to_string(n2);};
    // Koh-Tan-Rogers, labels 1-based in the paper: t1 = label of u1, t2 = label of u2
    for(int t1=1;t1<=n1;t1++)for(int t2=1;t2<=n2;t2++){bool c1=t1-t2==s&&s<t1,c2=n2+t1-t2==s&&s>=t1;if(!c1&&!c2)continue;
      vector<pair<int,int>>e;auto up=[&](int x){return x<s?x:x+n2;};for(auto&p:X.e)e.push_back({up(p.first),up(p.second)});for(auto&p:Y.e)e.push_back({p.first+s,p.second+s});e.push_back({up(t1-1),t2-1+s});int q=good(N,e);
      if(Y.g>=0){rec("KTR79 Thm 8 graceful",q>=1,w);int s2=Y.g+1;if(c1?t2<=s2:t2>s2)rec("KTR79 Thm 8 interlaced",q==2,w);}else rec("KTR79 Thm 8, T2 only graceful",q>=1,w);}
    {vector<pair<int,int>>e;auto up=[&](int x){return x<s?x:x+n2-1;};for(auto&p:X.e)e.push_back({up(p.first),up(p.second)});for(auto&p:Y.e)e.push_back({p.first+s-1,p.second+s-1});int q=good(N-1,e);rec("KTR79 Thm 7 graceful",q>=1,w);if(Y.g>=0)rec("KTR79 Thm 7 interlaced",q==2,w);}
    // note, joining rule (b) = Chen-Lu-Yeh Thm 1: b at depth d in X (either class), c with label d in Y
    for(int b=0;b<n1;b++){int hi=b>=s,d=hi?b-s:s-1-b;if(d>=n2)continue;vector<pair<int,int>>e;auto up=[&](int x){return x<s?x:x+n2;};for(auto&p:X.e)e.push_back({up(p.first),up(p.second)});
      auto pl=[&](int y){return hi?s+y:s+n2-1-y;};for(auto&p:Y.e)e.push_back({pl(p.first),pl(p.second)});e.push_back({up(b),pl(d)});int q=good(N,e);rec("CLY97 Thm 1 alpha + graceful",q>=1,w);
      if(Y.g>=0&&d<=Y.g)rec("K73 joining at equal depth",q==2,w);}
    // Huang-Kotzig-Rosa Lemma 2.1: identify the two nodes on 0 (X turned inside out below the gap)
    {vector<pair<int,int>>e;auto up=[&](int x){return x<s?s-1-x:(n1+s-1-x)+n2-1;};for(auto&p:X.e)e.push_back({up(p.first),up(p.second)});for(auto&p:Y.e)e.push_back({p.first+s-1,p.second+s-1});int q=good(N-1,e);rec("HKR82 Lemma 2.1 graceful",q>=1,w);if(Y.g>=0)rec("HKR82 Lemma 2.1 alpha",q==2,w);}
  }report();}
static void paths(int N){for(int k=1;k<=N;k++){vector<u32>gs(k),ds(k);long long cnt=0;
    vector<int>dg(k),pr(k);for(int i=0;i<k;i++)pr[i]=i;Adj a(k);
    function<int(int)>f=[&](int x){while(pr[x]!=x)x=pr[x];return x;};int endsBad=0;
    function<void(int)>go=[&](int l){if(!l){cnt++;int s=0;while(k>1&&a[s].size()!=1)s++;vector<int>o{s};int p=-1;for(int i=0;i+1<k;i++){int x=o[i];int y=-1;for(int z:a[x])if(z!=p)y=z;p=x;o.push_back(y);}
        int lo=0,hi=k;for(int i=0;i+1<k;i++){int x=min(o[i],o[i+1]),y=max(o[i],o[i+1]);lo=max(lo,x);hi=min(hi,y);}
        for(int i=0;i<k;i++){gs[i]|=1u<<o[i];gs[k-1-i]|=1u<<o[i];if(lo<hi){int q=o[i]<=lo?o[i]:k-1-o[i];ds[i]|=1u<<q;ds[k-1-i]|=1u<<q;}}
        if(lo<hi){int u=o[0],v=o[k-1],F=lo+1;auto P=[&](int x){return x<F?x:k-1-x;};auto Ng=[&](int x){return x<F?F-1-x:x-F;};endsBad+=P(u)!=Ng(v);}return;}
      for(int i=0;i+l<k;i++){int j=i+l;if(a[i].size()>1||a[j].size()>1)continue;int x=f(i),y=f(j);if(x==y)continue;pr[x]=y;a[i].push_back(j);a[j].push_back(i);go(l-1);a[i].pop_back();a[j].pop_back();pr[x]=x;}};
    go(k-1);auto w=[&]{return "path of "+to_string(k)+" nodes";};
    rec("K73 Lemma 1 path ends",endsBad==0,w);
    for(int v=0;v<k;v++){int F=v%2?k/2:(k+1)/2;u32 all=(1u<<F)-1;u32 exp=all;if(k%4==1&&k>1&&(v==0||v==k-1))exp&=~(1u<<(k/4));if(k==6&&(v==1||v==4))exp&=~2u;
      u32 prt=exp;if(k==5&&v==2){prt&=~1u;exp&=~5u;}if(k==9&&v==4)exp&=~10u; // printed; repaired
      auto wv=[&]{return w()+", node "+to_string(v+1)+", missing from D: "+[&]{string s;for(int i=0;i<F;i++)if(!(ds[v]>>i&1))s+=to_string(i)+" ";return s;}();};
      rec("C07 Thm 2 printed (before repair)",ds[v]==prt,wv);rec("C07 Thm 2 repaired",ds[v]==exp,wv);rec("R77 graceful 0",gs[v]&1,wv);rec("R77 alpha 0 iff not centre of P5",(ds[v]&1)==!(k==5&&v==2),wv);
      for(int l=0;l<k;l++){bool h=gs[v]>>l&1;auto wl=[&]{return w()+", node "+to_string(v+1)+", label "+to_string(l);};
        if(k%2==0||k>=9)rec("FFG83",h,wl);else if(!h)printf("odd path of %d nodes: node %d never has label %d\n",k,v+1,l);
        bool larger=(k%2==0)||v%2==0;if(k%2==0||k%12==5||k%12==9||larger||2*l!=k-1){rec("C07 Thm 3 printed (before repair)",h,wl);if(!(k==5&&v==2&&l==2))rec("C07 Thm 3 repaired",h,wl);}}}
    rec("FFG83 as Cattell prints it (before repair)",false,[&]{return w()+": there is no label n";});
  }report();}
static void kotzig(int E,int DE){for(int m=1;m<=E;m++){vector<vector<int>>T;map<vector<int>,int>ix;allGraceful(m+1,[&]{vector<int>e(n-1);for(int i=0;i<m;i++)e[i]=eu[i];ix[e]=T.size();T.push_back(e);}); // e[l-1] = lower end of the edge of length l
    int K=T.size();string at=to_string(m)+" edges";auto w=[&]{return at;};auto tree=[&](const vector<int>&e){for(int i=0;i<=m;i++)par_[i]=i;for(int l=1;l<=m;l++){int x=fd(e[l-1]),y=fd(e[l-1]+l);if(x==y)return false;par_[x]=y;}return true;};
    auto nc=[&](const vector<int>&e){for(int i=1;i<=m;i++)for(int j=1;j<=m;j++){int a=e[i-1],b=a+i,c=e[j-1],d=c+j;if(a<c&&c<b&&b<d)return false;}return true;};
    vector<vector<int>>nb(K);vector<char>N(K);long long ncN=0;for(int i=0;i<K;i++){auto e=T[i];N[i]=nc(e);ncN+=N[i];bool one=false;for(int l=1;l<=m;l++){int o=e[l-1];for(int x=0;x+l<=m;x++)if(x!=o){e[l-1]=x;if(tree(e)){nb[i].push_back(ix.at(e));one|=l==1;}}e[l-1]=o;}
      rec(m==1?"K84 Thm 7, one edge (before repair)":"K84 Thm 7 edge of length 1",one,w);
      if(N[i]){vector<int>dg(m+1);for(int l=1;l<=m;l++){dg[T[i][l-1]]++;dg[T[i][l-1]+l]++;}rec(m==1?"K84 Lemma 1, one edge (before repair)":"K84 Lemma 1 one end is a leaf",(dg[0]==1)!=(dg[m]==1),w);
        rec("K84 Remark 3 caterpillar",[&]{Adj a(m+1);for(int l=1;l<=m;l++){a[T[i][l-1]].push_back(T[i][l-1]+l);a[T[i][l-1]+l].push_back(T[i][l-1]);}return caterpillar(a);}(),w);}}
    auto bfs=[&](int s,bool only,int&cnt){vector<int>d(K,-1),q{s};d[s]=0;for(size_t i=0;i<q.size();i++)for(int y:nb[q[i]])if(d[y]<0&&(!only||N[y])){d[y]=d[q[i]]+1;q.push_back(y);}cnt=q.size();return d[q.back()];};
    int c;bfs(0,false,c);rec("K84 Conjecture 1 connected",c==K,w);int s=0;while(!N[s])s++;bfs(s,true,c);rec("K84 Thm 6 non-crossing connected",c==ncN,w);rec("K84 Thm 6 count 2^(m-1)",ncN==1LL<<(m-1),w);
    int dm=-1;if(m<=DE){dm=0;for(int i=0;i<K;i++)dm=max(dm,bfs(i,false,c));rec("K84 Conj 1 diameter <= C(m,2)",dm<=m*(m-1)/2,w);rec("K84 diameter <= C(m+1,2)",dm<=m*(m+1)/2,w);}
    // Theorem 5: longest first, never stuck
    long long bad=0;for(int i=0;i<=m;i++)par_[i]=i;function<void(int)>g=[&](int l){if(!l)return;bool any=false;for(int x=0;x+l<=m;x++){int p=fd(x),q=fd(x+l);if(p==q)continue;any=true;par_[p]=q;g(l-1);par_[p]=p;}bad+=!any;};g(m);rec("K84 Thm 5 never stuck",bad==0,w);
    printf("%d edges: %d labelled trees, %lld non-crossing, diameter %d (C(m,2) = %d)\n",m,K,ncN,dm,m*(m-1)/2);}report();}
static void graphs(int E){for(int m=1;m<=E;m++){vector<int>dg(m+1);function<void(int)>g=[&](int l){if(!l){for(int x:dg)if(x%2)return;rec("R67 Lemma 1 Euler parity",m%4==0||m%4==3,[&]{return to_string(m)+" edges";});return;}
    for(int i=0;i+l<=m;i++){dg[i]++;dg[i+l]++;g(l-1);dg[i]--;dg[i+l]--;}};g(m);}report();}
int main(int c,char**v){string s=c>1?v[1]:"";auto i=[&](int k){return atoi(v[k]);};if(s=="trees")trees(i(2),i(3));else if(s=="pairs")pairs(i(2));else if(s=="paths")paths(i(2));else if(s=="kotzig")kotzig(i(2),i(3));else if(s=="graphs")graphs(i(2));else return puts("see the head of the file"),1;return unexpected?2:0;}
