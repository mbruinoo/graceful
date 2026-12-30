// extra modes of bredx.cpp: violate, settle, starts, state
// violate: fewest moves outside the bred rule (but still at the longest length that fits) needed to label each tree, and what those moves are
struct Vi{const Tree&t;const Root&r;unordered_set<u64>dead;long nodes=0;vector<string>how;
  bool go(St&s,int budget){if(s.k==t.n)return true;if(++nodes>3000000)return false;u64 k=key(t,r,s.x)+mix(budget+7);if(dead.count(k))return false;
    vector<Mv>all,br;moves(t,r,s,ANY,all);int top=moves(t,r,s,BRED,br);
    for(int pass=0;pass<2;pass++){if(pass&&!budget)break;for(auto&m:all){bool in=0;for(auto&b:br)in|=b.v==m.v&&b.y==m.y;if(in==(pass==1))continue;
      vector<int>F=s.F;int up=m.y>s.x[r.par[m.v]];int size=r.bl[m.v];
      bool upleaf=0,upany=0,dleaf=0;int small=1e9;for(auto&b:br){bool u=b.y>s.x[r.par[b.v]];upleaf|=u&&r.bl[b.v]==1;upany|=u;dleaf|=!u&&r.bl[b.v]==1;if(!u)small=min(small,r.bl[b.v]);}
      apply(t,r,s,m);bool ok=go(s,budget-pass);unapply(t,r,s,m,F);
      if(ok){if(pass){char z[160];snprintf(z,160,"%s %s of size %d although %s%s",up?"up":"down",size==1?"leaf":"branch",size,upleaf?"an upward leaf was there":upany?"an upward move was there":dleaf?"a downward leaf was there":"a smaller branch downward was there",m.l<top?" (below the longest)":"");how.push_back(z);}return true;}}}
    dead.insert(k);return false;}};
struct Key{int id;long operator()(const Tree&t,const Root&r,const St&s,const Mv&m,const vector<int>&dep,const vector<int>&when)const{
  int p=r.par[m.v];int up=m.y>s.x[p],nf=0;for(int w:r.kids[p])nf+=s.x[w]<0;
  switch(id){case 0:return -r.bl[m.v];case 1:return r.bl[m.v];case 2:return dep[m.v];case 3:return -dep[m.v];case 4:return when[p];case 5:return -when[p];case 6:return up;case 7:return -up;case 8:return nf;case 9:return -nf;case 10:return -abs(2*m.y-(t.n-1));default:return abs(2*m.y-(t.n-1));}}};
static const char*KN[]={"smallest branch","largest branch","deepest","shallowest","newest parent","oldest parent","up","down","parent with most free children","parent with fewest","number nearest the middle","number nearest an end"};
static const char*SN[]={"centre","end of a longest path","node with most neighbours","leaf next to the most-neighbours node","neighbour of an end of a longest path"};
static vector<int>bfs(const Tree&t,int s){vector<int>d(t.n,-1),q{s};d[s]=0;for(size_t i=0;i<q.size();i++)for(int u:t.g[q[i]])if(d[u]<0){d[u]=d[q[i]]+1;q.push_back(u);}return d;}
static array<int,5> startsof(const Tree&t){ // ties among candidates broken by rooted shape code
  auto pick=[&](vector<int>c){int b=c[0];u64 bc=~0ULL;for(int v:c){u64 k=root(t,v).code;if(k<bc){bc=k;b=v;}}return b;};
  int n=t.n;vector<int>ecc(n);int D=0;for(int v=0;v<n;v++){auto d=bfs(t,v);ecc[v]=*max_element(d.begin(),d.end());D=max(D,ecc[v]);}
  size_t md=0;for(auto&a:t.g)md=max(md,a.size());int mn=*min_element(ecc.begin(),ecc.end());
  vector<int>A,Bv,C;for(int v=0;v<n;v++){if(ecc[v]==mn)A.push_back(v);if(ecc[v]==D)Bv.push_back(v);if(t.g[v].size()==md)C.push_back(v);}
  array<int,5>S;S[0]=pick(A);S[1]=pick(Bv);S[2]=pick(C);vector<int>L;for(int u:t.g[S[2]])if(t.g[u].size()==1)L.push_back(u);S[3]=L.empty()?pick(t.g[S[2]]):pick(L);S[4]=t.g[S[1]][0];return S;}
static bool fixedplay(const Tree&t,const Root&r,int a,int b){St s=start(t,r);vector<Mv>m;vector<int>dep=bfs(t,r.s),when(t.n,0);
  while(s.k<t.n){moves(t,r,s,BRED,m);if(m.empty())return false;Key ka{a},kb{b};tuple<long,long,u64>best{LONG_MIN,LONG_MIN,0};int bi=0;
    for(size_t i=0;i<m.size();i++){tuple<long,long,u64>z{ka(t,r,s,m[i],dep,when),kb(t,r,s,m[i],dep,when),mix(r.shape[m[i].v]*131+m[i].y)};if(z>best){best=z;bi=i;}}
    when[m[bi].v]=s.k;apply(t,r,s,m[bi]);}
  return true;}
static int more(const string&mode,vector<Tree>&T,int c,char**v){
  if(mode=="violate"){map<string,int>H;map<int,int>mc;for(auto&t:T){int best=99;vector<string>how;set<u64>seen;
      for(int k=1;k<=3&&best==99;k++){seen.clear();for(int s=0;s<t.n;s++){Root r=root(t,s);if(!seen.insert(r.code).second)continue;Vi e{t,r,{},0,{}};St st=start(t,r);if(e.go(st,k)){best=k;how=e.how;break;}}}
      mc[best]++;for(auto&h:how)H[h]++;printf("%d nodes: %d move(s) outside the rule:",t.n,best);for(auto&h:how)printf(" [%s]",h.c_str());puts("");}
    for(auto&[k,n]:mc)printf("trees needing %d: %d\n",k,n);return 0;}
  if(mode=="settle"){ // all start choices x pairs of tie orders
    vector<array<int,5>>S(T.size());vector<vector<Root>>Q(T.size());
    #pragma omp parallel for schedule(dynamic)
    for(size_t i=0;i<T.size();i++){S[i]=startsof(T[i]);for(int k=0;k<5;k++)Q[i].push_back(root(T[i],S[i][k]));}
    struct X{int ok,s,a,b;};vector<X>res;for(int s=0;s<5;s++)for(int a=0;a<12;a++)for(int b=0;b<12;b++)if(a/2!=b/2||a==b)res.push_back({0,s,a,b});
    vector<vector<char>>hit(res.size(),vector<char>(T.size()));
    #pragma omp parallel for schedule(dynamic)
    for(size_t z=0;z<res.size();z++)for(size_t i=0;i<T.size();i++){hit[z][i]=fixedplay(T[i],Q[i][res[z].s],res[z].a,res[z].b);res[z].ok+=hit[z][i];}
    if(c>2){ // score the named settlings "s,a,b" only
      for(int j=2;j<c;j++){int s,a,b;sscanf(v[j],"%d,%d,%d",&s,&a,&b);for(auto&x:res)if(x.s==s&&x.a==a&&x.b==b)printf("  %d of %zu: start %s; %s, then %s\n",x.ok,T.size(),SN[s],KN[a],KN[b]);}}
    else{vector<int>o(res.size());iota(o.begin(),o.end(),0);sort(o.begin(),o.end(),[&](int i,int j){return res[i].ok>res[j].ok;});
      for(int j=0;j<6;j++){auto&x=res[o[j]];printf("  %d of %zu (%d,%d,%d): start %s; %s, then %s\n",x.ok,T.size(),x.s,x.a,x.b,SN[x.s],KN[x.a],KN[x.b]);}
      // greedy set of settlings that together cover most
      vector<char>cov(T.size(),0);for(int step=0;step<8;step++){int bi=0,bg=-1;for(size_t z=0;z<res.size();z++){int g=0;for(size_t i=0;i<T.size();i++)g+=!cov[i]&&hit[z][i];if(g>bg){bg=g;bi=z;}}
        for(size_t i=0;i<T.size();i++)cov[i]|=hit[bi][i];printf("  together, %d settlings: %ld of %zu (+ %d,%d,%d)\n",step+1,count(cov.begin(),cov.end(),1),T.size(),res[bi].s,res[bi].a,res[bi].b);}
      int any=0;for(size_t i=0;i<T.size();i++){bool k=0;for(size_t z=0;z<res.size();z++)k|=hit[z][i];any+=k;}printf("  any of the %zu settlings: %d of %zu\n",res.size(),any,T.size());}
    return 0;}
  if(mode=="starts"){ // which kind of start node succeeds, random ties
    int K=c>2?atoi(v[2]):300;double p[5]={0},all=0;
    #pragma omp parallel for schedule(dynamic)
    for(size_t i=0;i<T.size();i++){auto&t=T[i];R g(i+1);auto S=startsof(t);double q[5];double a=0;St s;for(int k=0;k<5;k++){Root r=root(t,S[k]);int w=0;for(int j=0;j<K;j++)w+=play(t,r,BRED,g,s);q[k]=double(w)/K;}
      for(int j=0;j<K;j++){Root r=root(t,g()%t.n);a+=play(t,r,BRED,g,s);}
      #pragma omp critical
      {for(int k=0;k<5;k++)p[k]+=q[k];all+=a/K;}}
    for(int k=0;k<5;k++)printf("  start %-40s chance of one try %.5f\n",SN[k],p[k]/T.size());printf("  start %-40s chance of one try %.5f\n","anywhere",all/T.size());return 0;}
  if(mode=="state"){ // most blocks during a successful play: unused lengths, free numbers, numbers of waiting nodes
    int K=atoi(v[2]);vector<array<double,4>>res(T.size(),{-1,-1,-1,0});
    #pragma omp parallel for schedule(dynamic)
    for(size_t i=0;i<T.size();i++){auto&t=T[i];R g(i+1);vector<Root>Q;for(int q=0;q<t.n;q++)Q.push_back(root(t,q));int found=0;int best[3]={999,999,999};
      for(int k=0;k<K&&found<20;k++){const Root&r=Q[g()%t.n];St s=start(t,r);vector<Mv>m;int mx[3]={0,0,0};bool ok=true;
        while(s.k<t.n){moves(t,r,s,BRED,m);if(m.empty()){ok=false;break;}apply(t,r,s,m[g()%m.size()]);int N=t.n-1;B w=0;for(int u:s.F)w|=(B)1<<s.x[r.par[u]];
          mx[0]=max(mx[0],blocks(~s.usedL,1,N));mx[1]=max(mx[1],blocks(~s.usedN,0,N));mx[2]=max(mx[2],blocks(w,0,N));}
        if(ok){found++;for(int j=0;j<3;j++)best[j]=min(best[j],mx[j]);}}
      if(found)res[i]={(double)best[0],(double)best[1],(double)best[2],1};}
    double m[3]={0},M[3]={0};int f=0;for(auto&x:res)if(x[3]){f++;for(int j=0;j<3;j++){m[j]+=x[j];M[j]=max(M[j],x[j]);}}
    printf("  %d nodes, %d of %zu trees labelled; fewest over successful plays of the most blocks, mean (worst): lengths left %.1f (%.0f), numbers left %.1f (%.0f), waiting numbers %.1f (%.0f)\n",T[0].n,f,T.size(),m[0]/f,M[0],m[1]/f,M[1],m[2]/f,M[2]);return 0;}
  return 1;}
