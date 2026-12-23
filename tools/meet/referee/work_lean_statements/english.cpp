// Second reader's test of the statements proved in lean/Graceful, written from the ENGLISH (note.md, README 39 and 41),
// not from the Lean text or from lean/Graceful/test/classical.cpp.
// Method (different from the worker's, who lists labelled trees edge by edge): list each tree once, then put the nodes
// on positions (alpha) or labels (graceful) one node at a time, and record what every node can take.
//   g++ -O2 -fopenmp -o english english.cpp && ./english 14 12
#include <bits/stdc++.h>
using namespace std; typedef unsigned U; typedef long long L;
struct T{int n;vector<int> par;vector<vector<int>> a;};
static map<vector<int>,int> ID;static vector<vector<int>> ch;static vector<int> sz,far_;static vector<char> pathLike;
static int mk(vector<int> k){sort(k.begin(),k.end());auto it=ID.find(k);if(it!=ID.end())return it->second;int i=ch.size();ID[k]=i;ch.push_back(k);
  int n=1,f=1;for(int c:k){n+=sz[c];f+=sz[c]-far_[c];}sz.push_back(n);far_.push_back(f);return i;}
static int code(const T&t,int v,int p){vector<int>k;for(int w:t.a[v])if(w!=p)k.push_back(code(t,w,v));return mk(k);}
static void add(T&t,int id,int p){int v=t.n++;t.a.push_back({});t.par.push_back(p);if(p>=0){t.a[p].push_back(v);t.a[v].push_back(p);}for(int c:ch[id])add(t,c,v);}
static T tree(int id){T t;t.n=0;add(t,id,-1);return t;}   // numbered so that a parent comes before its children
static L autR(int id){L r=1;map<int,int>m;for(int c:ch[id]){r*=autR(c);r*=++m[c];}return r;}
static map<string,array<L,3>> R;static map<string,string> W;           // cases, cases that say something, failures
static void rec(const string&s,bool hyp,bool ok,const string&w=""){auto&r=R[s];r[0]++;r[1]+=hyp;if(hyp&&!ok&&!r[2]++)W[s]=w;}
static string show(const T&t){string s;for(int v=1;v<t.n;v++)s+=to_string(t.par[v])+"-"+to_string(v)+" ";return s;}
int main(int c,char**v){int N=atoi(v[1]),M=atoi(v[2]);
  vector<vector<int>> fr(N+1);fr[1]={mk({})};
  for(int k=2;k<=N;k++){set<int>S;for(int id:fr[k-1]){T t=tree(id);for(int x=0;x<k-1;x++){T u=t;u.a.push_back({x});u.a[x].push_back(k-1);u.n++;int b=INT_MAX;for(int y=0;y<k;y++)b=min(b,code(u,y,-1));S.insert(b);}}fr[k].assign(S.begin(),S.end());}
  int K=ch.size();vector<U> D(K),G(K);D[0]=G[0]=1;
  struct Job{int k,id;};vector<Job>J;for(int k=N;k>=2;k--)for(int id:fr[k])J.push_back({k,id});
  double namedA=0,namedG=0;L na=0,balBad=0,wideBad=0,wideK=0,eqBad=0,wideCases=0,tight=0,endBad=0;
  #pragma omp parallel for schedule(dynamic) reduction(+:namedA,namedG,na,balBad,wideBad,wideK,eqBad,wideCases,tight,endBad)
  for(int j=0;j<(int)J.size();j++){T t;int n=J[j].k;t=tree(J[j].id);vector<int>id(n),col(n),d(n),p(n),x2(n);
    #pragma omp critical
    for(int i=0;i<n;i++)id[i]=code(t,i,-1);
    int sizeOf[2]={0,0};for(int i=0;i<n;i++){d[i]=t.a[i].size();col[i]=i?!col[t.par[i]]:0;sizeOf[col[i]]++;}
    L aut;{L a=autR(J[j].id);int orb=0;for(int i=0;i<n;i++)orb+=id[i]==id[0];aut=a*orb;}
    // equal sibling leaves in increasing order; weight = product of factorials
    double wt=1;vector<int> prev(n,-1);{map<int,int>last,cnt;for(int i=1;i<n;i++)if(d[i]==1){int q=t.par[i];if(last.count(q)){prev[i]=last[q];wt*=++cnt[q];}else cnt[q]=1;last[q]=i;}}
    vector<U> S(n);U usedP[2]={0,0},sums=0;
    bool isPath=*max_element(d.begin(),d.end())<=2;
    // wide-node data, once per tree: a = size of class, k = other class not joined, h = neighbours that are not leaves
    auto leaf=[&](){na++;for(int i=0;i<n;i++)S[i]|=1u<<p[i];
      L b=0;for(int i=0;i<n;i++)b+=(L)(d[i]-1)*(2*p[i]-(sizeOf[col[i]]-1));if(b)balBad++;
      for(int s=0;s<n;s++){L q=0;for(int i=1;i<n;i++){int z=t.par[i];int len=n-1-p[i]-p[z];if(len<=s)q+=(sizeOf[col[i]]-1-p[i])+(sizeOf[col[z]]-1-p[z]);}if(2*q!=(L)s*(s-1))eqBad++;}
      if(isPath){vector<int>e;for(int i=0;i<n;i++)if(d[i]==1)e.push_back(i);if(p[e[0]]!=sizeOf[col[e[1]]]-1-p[e[1]])endBad++;}};
    function<void(int)> go=[&](int i){if(i==n){leaf();return;}int k=col[i];for(int q=prev[i]>=0?p[prev[i]]+1:0;q<sizeOf[k];q++){if(usedP[k]>>q&1)continue;int s=0;if(i){s=q+p[t.par[i]];if(s>n-2||sums>>s&1)continue;sums|=1u<<s;}usedP[k]|=1u<<q;p[i]=q;go(i+1);usedP[k]&=~(1u<<q);if(i)sums&=~(1u<<s);}};
    L before=na;go(0);namedA+=2.0*(na-before)*wt/aut;
    for(int i=0;i<n;i++)if(S[i]){
      #pragma omp atomic
      D[id[i]]|=S[i];}
    if(na>before)for(int z=0;z<n;z++){int a=sizeOf[col[z]],k=sizeOf[!col[z]]-d[z],h=0;for(int y:t.a[z])h+=d[y]>1;double B=2+k+sqrt(2.0*k*(a-1));wideCases++;wideK+=k>0;tight+=h>B-1;if(h>B+1e-9)wideBad++;}
    if(n<=M){fill(S.begin(),S.end(),0);U ul=0,ue=0;L g=0;function<void(int)> gr=[&](int i){if(i==n){g++;for(int q=0;q<n;q++)S[q]|=1u<<p[q];return;}
        for(int q=prev[i]>=0?p[prev[i]]+1:0;q<n;q++){if(ul>>q&1)continue;int s=0;if(i){s=abs(q-p[t.par[i]]);if(ue>>s&1)continue;ue|=1u<<s;}ul|=1u<<q;p[i]=q;gr(i+1);ul&=~(1u<<q);if(i)ue&=~(1u<<s);}};
      gr(0);namedG+=g*wt/aut;for(int i=0;i<n;i++)
      {
      #pragma omp atomic
      G[id[i]]|=S[i];}}
  }
  printf("alpha-labellings with ordered classes, 2..%d nodes: %.0f; graceful labellings 2..%d nodes: %.0f\n",N,namedA,M,namedG);
  printf("placements tried %lld: balance wrong %lld, eq(3) wrong %lld, path ends wrong %lld\n",na,balBad,eqBad,endBad);
  printf("wide node: %lld pairs (tree with an alpha-labelling, node), k>0 in %lld, wrong %lld, within 1 of the bound %lld\n",wideCases,wideK,wideBad,tight);
  vector<L> nr(N+1),nf(N+1),lastJ(N+1),lastJf(N+1),cvE(N+1),cvD(N+1),cvF(N+1),zero(N+1),none(N+1);
  auto full=[&](int r){return D[r]==(1u<<far_[r])-1;};int L0=K;
  for(int r=0;r<L0;r++){int n=sz[r],f=far_[r];if(n<2)continue;T t=tree(r);nr[n]++;nf[n]+=full(r);string w=show(t);
    // reversal: the set is symmetric
    {U s=0;for(int i=0;i<f;i++)if(D[r]>>i&1)s|=1u<<(f-1-i);rec("depth set symmetric, below far",true,s==D[r]&&D[r]<(1u<<f),w);}
    // every way to see r as X with C hung on the root
    set<int> sc(ch[r].begin(),ch[r].end());bool J1=false,J2=false;for(int C:sc){vector<int>k=ch[r];k.erase(find(k.begin(),k.end(),C));int X=mk(k);int fx=far_[X],nc=sz[C]-far_[C];U all=(1u<<fx)-1;
      rec("far of joined = far X + near C",true,f==fx+nc);
      for(int q=0;q<fx;q++)rec("Corollary 1",(D[X]>>q&1)&&(D[C]>>q&1),(D[r]>>(fx-1-q)&1)&&(D[r]>>(nc+q)&1),w);
      bool hw=D[X]==all&&(D[C]&all)==all&&nc<=fx,hf=full(X)&&full(C)&&nc<=fx&&fx<=far_[C];
      rec("Theorem J, wide",hw,full(r),w);rec("Theorem J, both full",hf,full(r),w);J1|=hw;J2|=hf;
      rec("Theorem J without near C <= far X",D[X]==all&&(D[C]&all)==all,full(r),w);rec("Theorem J without D(C) wide enough",full(X)&&nc<=fx,full(r),w);
      if(n<=M)for(int q=0;q<fx;q++)rec("join, C only graceful: b keeps low label t",(D[X]>>q&1)&&(G[C]>>(fx-1-q)&1),G[r]>>q&1,w);
      if(k.empty())rec("Lemma 4",true,(D[r]&1)==(D[C]&1),w);}
    lastJ[n]+=J1;lastJf[n]+=J2;
    // Corollary V: all orders of the branches
    vector<int>o=ch[r];bool E=false,A=false,F=false;do{int s=0;bool ok=true,fl=true;for(size_t i=0;i<o.size()&&ok;i++){int C=o[i];bool last=i+1==o.size(),inD=s<far_[C]&&(D[C]>>s&1);fl&=full(C);
        if(last){bool g=n<=M&&s<sz[C]&&(G[C]>>s&1);int m=sz[C]-1-s;bool u=inD||(m>=0&&m<far_[C]&&(D[C]>>m&1));
          if(g)E=true;if(u)A=true;if(u&&fl)F=true;if(inD)rec("Corollary V, alpha",true,D[r]&1,w);}
        ok=inD;s+=sz[C]-far_[C];}}while(next_permutation(o.begin(),o.end()));
    if(n<=M)rec("Corollary V, last branch graceful",E,G[r]&1,w);cvE[n]+=E;cvD[n]+=A;cvF[n]+=F;zero[n]+=n<=M&&(G[r]&1);}
  for(int k=2;k<=N;k++)for(int id:fr[k]){T t=tree(id);bool al=D[id];none[k]+=!al;string w=show(t);vector<int>col(k),d(k);int m[2]={0,0};bool odd[2]={true,true},ev[2]={true,true};
    for(int i=0;i<k;i++){col[i]=i?!col[t.par[i]]:0;d[i]=t.a[i].size();m[col[i]]++;(d[i]%2?ev:odd)[col[i]]=false;}
    bool pp=false;for(int s=0;s<2;s++)pp|=odd[s]&&ev[!s]&&((m[s]*(m[s]-1)/2)%2!=(k*(k-1)/2)%2);rec("parity property: no alpha",pp,!al,w);
    int di=0;for(int s=0;s<k;s++){vector<int>q{s},e(k,-1);e[s]=0;for(size_t i=0;i<q.size();i++)for(int y:t.a[q[i]])if(e[y]<0){e[y]=e[q[i]]+1;q.push_back(y);}di=max(di,e[q.back()]);}
    bool cat=true;for(int i=0;i<k;i++){int b=0;for(int y:t.a[i])b+=d[y]>1;cat&=b<=2;}   // leaves off, degrees at most 2: the rest is a path
    rec("diameter 4: alpha exactly for caterpillars",di==4,al==cat,w);rec("diameter 4, not a caterpillar: no alpha",di==4&&!cat,!al,w);}
  puts("\n statement                                         cases     speaking    wrong");for(auto&x:R)printf("%-46s %9lld %11lld %8lld  %s\n",x.first.c_str(),x.second[0],x.second[1],x.second[2],W[x.first].c_str());
  puts("\n n  rooted  full  J last (wide)  J last (both full) | zero possible  Cor V exact  depth sets  all full | no alpha");
  for(int k=2;k<=N;k++)printf("%2d %7lld %6lld %6lld %6lld | %6lld %6lld %6lld %6lld | %lld\n",k,nr[k],nf[k],lastJ[k],lastJf[k],zero[k],cvE[k],cvD[k],cvF[k],none[k]);}
