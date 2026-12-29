// Reader B, long arms Theorem 4 (long_arms_4_B_29dec.md). Builds random trees at the limits of the theorem, labels each
// exactly by the text (root by section 4.1, cuts 4.2, induction 4.3, table of section 5 read from the .md), and tests the
// whole tree from the definition. Only the long pieces (Statement D) come from another program: lib.h's label().
// usage: check SEED TREES SHAPE(0 random,1 comb,2 comb with free arms outweighed) MAXJ CAP [MINJ]
#include "../check_lobster_every_B/lib.h"
static mt19937 R;
static int rnd(int k){return R()%k;}
#define NEED(c,msg) do{if(!(c)){fprintf(stderr,"FAILED: %s (line %d)\n",msg,__LINE__);exit(1);}}while(0)
// ---------- table of section 5
struct Row{int d,p,dl;vector<int>pl;};
static map<string,Row>TAB;
static void readTable(const char*f){ifstream in(f);NEED(in,"no proof file");string line;bool on=false;
  while(getline(in,line)){if(line.rfind("| letters | d | p |",0)==0){on=true;getline(in,line);continue;}if(!on)continue;if(line.empty()||line[0]!='|')break;
    vector<string>c;string x;stringstream ss(line);while(getline(ss,x,'|'))c.push_back(x);
    string w;for(char ch:c[1])if(isdigit(ch))w+=ch;Row r;r.d=stoi(c[2]);r.p=stoi(c[3]);r.dl=stoi(c[4]);string num;for(char ch:c[5]+" "){if(isdigit(ch))num+=ch;else if(!num.empty()){r.pl.push_back(stoi(num));num="";}}TAB[w]=r;}
  NEED(TAB.size()==20,"table does not have 20 rows");
  for(auto&kv:TAB){W u="0"+kv.first;T t(u);Row&r=kv.second;NEED(isAlpha(t,r.pl),"table row is not an alpha labelling");int a=t.sp[0],x=t.sp.back();
    NEED(r.pl[a]==r.d&&t.sz[0]-1-r.pl[a]==r.p&&t.sz[t.side[x]]-1-r.pl[x]==r.dl,"table row d,p,delta");NEED(r.d<=4&&r.p<=4&&(kv.first.size()==1?r.dl==0:r.dl<=2),"table bounds");}}
// ---------- words
static bool rich(const W&w){if(w.find("000")!=W::npos)return false;for(int i=0;i+8<=(int)w.size();i++){bool odd=true,a=true,b=true;for(int k=0;k<8;k++){char c=w[i+k];odd&=c=='1'||c=='3';a&=c==(k%2?'2':'0');b&=c==(k%2?'0':'2');}if(odd||a||b)return false;}return true;}
static W richWord(int target){ // exactly target nodes
  int style=rnd(5);for(int tries=0;;tries++){NEED(tries<10000,"no word");W w;int n=0;while(n<target){char c;
      if(style==0)c='0'+rnd(4);else if(style==1)c=rnd(2)?'1':'3';else if(style==2)c=w.size()%2?'2':'0';else if(style==3)c=rnd(8)?'3':'0';else c=rnd(8)?'0':'2';
      if(rnd(9)==0||tries>100)c='0'+rnd(4);
      if(!rich(w.substr(w.size()>7?w.size()-7:0)+c)){c='0'+rnd(4);if(!rich(w.substr(w.size()>7?w.size()-7:0)+c))continue;}
      if(n+c-'0'+1>target){if(rnd(3))continue;break;}w+=c;n+=c-'0'+1;}
    if(n==target&&rich(w))return w;}}
// ---------- skeleton
struct Sk{vector<int>end[2];} ;
struct Stretch{int a,b;W w;}; // skeleton ends a,b; word read from a
static vector<Stretch>ST;static vector<vector<int>>INC;static vector<bool>ISJ;
static vector<int>CH,BR; // per skeleton node: chosen stretch s(u), stretch starting the branch B(u)
static int other(int s,int v){return ST[s].a==v?ST[s].b:ST[s].a;}
static int branchNodes(int u,int s){ // nodes on the side of u that starts with stretch s
  int v=other(s,u),n=nodes(ST[s].w);if(ISJ[v]){n+=1;for(int t:INC[v])if(t!=s)n+=branchNodes(v,t);}return n;}
static int newNode(bool j){INC.push_back({});ISJ.push_back(j);CH.push_back(-1);BR.push_back(-1);return INC.size()-1;}
static int newStretch(int a,int b){ST.push_back({a,b,""});int s=ST.size()-1;INC[a].push_back(s);INC[b].push_back(s);return s;}
struct TooBig{};static int CAP;
static int jitter(){return rnd(3)?0:rnd(4)?rnd(4):rnd(60);}
static void setLen(int s,int need){int L=max(75,need)+jitter();if(L>CAP)throw TooBig();ST[s].w=richWord(L);if(rnd(2))reverse(ST[s].w.begin(),ST[s].w.end());}
// junction u with parent stretch ps: fixes everything below; returns the demand of u on ps. ch[] = the child stretches
static int SHAPE;
static int build(int u,int ps){
  int c[2],dem[2]={0,0},k=0;for(int s:INC[u])if(s!=ps)c[k++]=s;
  for(int i=0;i<2;i++){int v=other(c[i],u);if(ISJ[v])dem[i]=build(v,c[i]);}
  int pick=rnd(3),arm=-1; // shape 2: B(u) is a free arm wherever there is one next to a junction
  if(SHAPE==2){bool j0=ISJ[other(c[0],u)],j1=ISJ[other(c[1],u)];if(j0!=j1){arm=j0?1:0;pick=rnd(2)?1-arm:2;}}
  if(pick<2){int i=pick,j=1-pick;setLen(c[j],dem[j]);int b=branchNodes(u,c[j]);setLen(c[i],dem[i]+b+22);CH[u]=c[i];BR[u]=c[j];return 0;}
  setLen(c[0],dem[0]);setLen(c[1],dem[1]);int j=arm>=0?arm:rnd(2);CH[u]=ps;BR[u]=c[j];return branchNodes(u,c[j])+22;}
static void skeleton(int J,int shape){SHAPE=shape;
  ST.clear();INC.clear();ISJ.clear();CH.clear();BR.clear();
  int r=newNode(false),u=newNode(true);int top=newStretch(r,u);
  struct Op{int junction,stretch;};vector<pair<int,int>>open; // (node,stretch) of ends that can be split
  auto addEnd=[&](int from){int e=newNode(false);int s=newStretch(from,e);open.push_back({e,s});};
  addEnd(u);addEnd(u);
  for(int k=1;k<J;k++){int i=shape?open.size()-1-rnd(2):rnd(open.size());int e=open[i].first;open.erase(open.begin()+i);ISJ[e]=true;addEnd(e);addEnd(e);}
  int d=build(u,top);setLen(top,d);}
// ---------- the tree T
static int NN;static vector<int>COL;static vector<pair<int,int>>ED;static vector<int>JN;
typedef vector<vector<int>> Path; // letters: groups [spine, branch node, leaves]
static vector<Path>SP;
static void tree(){
  NN=0;ED.clear();vector<vector<int>>adj;auto add=[&]{adj.push_back({});return NN++;};auto edge=[&](int a,int b){ED.push_back({a,b});adj[a].push_back(b);adj[b].push_back(a);};
  JN.assign(INC.size(),-1);for(int v=0;v<(int)INC.size();v++)if(ISJ[v])JN[v]=add();
  SP.assign(ST.size(),{});for(int s=0;s<(int)ST.size();s++){int last=JN[ST[s].a];for(char c:ST[s].w){vector<int>g{add()};if(last>=0)edge(last,g[0]);last=g[0];int l=c-'0';if(l){g.push_back(add());edge(g[0],g[1]);for(int k=1;k<l;k++){g.push_back(add());edge(g[1],g.back());}}SP[s].push_back(g);}if(JN[ST[s].b]>=0)edge(last,JN[ST[s].b]);}
  COL.assign(NN,-1);vector<int>q{0};COL[0]=0;for(size_t i=0;i<q.size();i++)for(int y:adj[q[i]])if(COL[y]<0){COL[y]=1-COL[q[i]];q.push_back(y);}
  NEED((int)q.size()==NN&&(int)ED.size()==NN-1,"not a tree");for(auto&a:adj)NEED(a.size()<=3,"degree");}
static Path readFrom(int s,int v){Path p=SP[s];if(ST[s].a!=v){NEED(ST[s].b==v,"end");reverse(p.begin(),p.end());}return p;}
static W letters(const Path&p){W w;for(auto&g:p)w+=char('0'+g.size()-1);return w;}
// ---------- blocks
struct Block{vector<pair<int,int>>v; // (node, place)
  array<int,2>size()const{array<int,2>a{0,0};for(auto&x:v)a[COL[x.first]]++;return a;}
  int place(int n)const{for(auto&x:v)if(x.first==n)return x.second;NEED(false,"node not in block");return -1;}
  int depth(int n)const{return size()[COL[n]]-1-place(n);}
  void flip(){auto a=size();for(auto&x:v)x.second=a[COL[x.first]]-1-x.second;}};
static Block stackBlocks(const vector<Block>&bs){Block o;array<int,2>off{0,0};for(auto&b:bs){for(auto&x:b.v)o.v.push_back({x.first,x.second+off[COL[x.first]]});auto a=b.size();off[0]+=a[0];off[1]+=a[1];}return o;}
static int nodesOn(const vector<int>&ns,int c){int k=0;for(int x:ns)k+=COL[x]==c;return k;}
static vector<int>flat(const Path&p){vector<int>o;for(auto&g:p)o.insert(o.end(),g.begin(),g.end());return o;}
static map<string,long>CNT;static set<string>ROWS;static int LABFAIL=0;
// Statement D: first spine node at (depth?) ; arguments are depths counted from the top
static Block pieceD(const Path&path,int dFirst,int dLast){
  W w=letters(path);vector<int>ns=flat(path);int f=path[0][0],l=path.back()[0];int A=nodesOn(ns,COL[f]),B=nodesOn(ns,COL[l]);
  NEED(rich(w)&&nodes(w)>=67,"piece not rich or short");NEED(A>=22&&nodesOn(ns,1-COL[f])>=22,"side < 22");
  NEED(min(dFirst,dLast)<=4&&max(dFirst,dLast)>=5,"request not of the stated form");int p=A-1-dFirst,q=B-1-dLast;NEED(p>=0&&q>=0,"place out of range");
  NEED(inD(w,p,q),"not a pair of D");NEED(!excludedPair(w,p,q),"excluded pair on a rich word");
  vector<int>out;bool ok=false;for(int k=0;k<20&&!ok;k++){labCalls=0;ok=label(w,p,q,out);}
  if(!ok){LABFAIL++;fprintf(stderr,"labeller failed: %s %d %d\n",w.c_str(),p,q);exit(2);}
  Block b;for(size_t i=0;i<ns.size();i++)b.v.push_back({ns[i],out[i]});
  NEED(b.depth(f)==dFirst&&b.depth(l)==dLast,"piece ends");return b;}
// ---------- rooted structure, cuts
static vector<int>PS;static vector<int>CUT; // parent stretch per junction; per stretch: number of letters in the upper piece (0 = not cut)
static Block P(int u,const Path&R,int e);
struct QR{Block b;int d;};
static QR Q(int u,const Path*R,int e);
// child branch of u starting with stretch s (not chosen by u): node next to u at depth e
static Block branch(int u,int s,int e){int v=other(s,u);Path path=readFrom(s,u);NEED(CH[u]!=s,"branch is the chosen stretch");
  if(!ISJ[v]){CNT["child stretch alone"]++;return pieceD(path,e,5);}NEED(!CUT[s],"cut stretch unchosen");return P(v,path,e);}
struct Parts{Block U,B,A;int d,p;Path A_;int a_last;};
static Parts graft(int u,int Bs,const Path&S,int dLast){
  Parts o;int uu=JN[u];
  int c=COL[uu];vector<int>Bnodes;
  // m is chosen from the colour counts of B and S
  auto countBranch=[&](){vector<int>ns;function<void(int,int)>go=[&](int x,int s){auto f=flat(SP[s]);ns.insert(ns.end(),f.begin(),f.end());int y=other(s,x);if(ISJ[y]){ns.push_back(JN[y]);for(int t:INC[y])if(t!=s)go(y,t);}};go(u,Bs);return ns;};
  Bnodes=countBranch();vector<int>Sn=flat(S);
  int b1=nodesOn(Bnodes,1-c),b0=nodesOn(Bnodes,c),s0=nodesOn(Sn,c),s1=nodesOn(Sn,1-c);
  NEED((int)Sn.size()>=(int)Bnodes.size()+18,"S shorter than B+18");
  int m=s0>=b1+7?1:2;if(m==2)NEED(s1>=b0+12,"sigma1");CNT[m==1?"m=1":"m=2"]++;
  Path head(S.begin(),S.begin()+m);o.A_=Path(S.begin()+m,S.end());
  W hw=letters(head);Row&r=TAB.at(hw);ROWS.insert(hw);vector<int>un{uu};for(int x:flat(head))un.push_back(x);
  for(size_t i=0;i<un.size();i++)o.U.v.push_back({un[i],r.pl[i]});
  int x=head.back()[0],a=o.A_[0][0];o.d=r.d;o.p=r.p;
  NEED(o.U.place(uu)==r.d&&o.U.depth(uu)==r.p&&o.U.depth(x)==r.dl,"U ends (tree colouring)");
  int beta=nodesOn(Bnodes,COL[x]);auto An=flat(o.A_);NEED(nodesOn(An,COL[a])>=r.dl+beta+6,"room in A");
  o.B=branch(u,Bs,r.p);o.B.flip();int bnode=readFrom(Bs,u)[0][0];NEED(o.B.place(bnode)==r.p,"b place");NEED(o.B.v.size()==Bnodes.size(),"B size");
  int aSide=nodesOn(An,COL[a]);o.A=pieceD(o.A_,aSide-1-(r.dl+beta),dLast);NEED(o.A.place(a)==r.dl+beta,"a place");
  o.a_last=o.A_.back()[0];return o;}
static Block P(int u,const Path&R,int e){ // R read from its upper end down to u
  Path up(R.rbegin(),R.rend()); // read from u
  NEED(rich(letters(R))&&(int)flat(R).size()>=75,"R");
  if(CH[u]==PS[u]){CNT["case a"]++;NEED((int)flat(R).size()>=branchNodes(u,BR[u])+18,"R < B+18");
    int T2=-1;for(int s:INC[u])if(s!=PS[u]&&s!=BR[u])T2=s;
    Parts g=graft(u,BR[u],up,e);Block T_=branch(u,T2,g.d);
    Block o=stackBlocks({T_,g.U,g.B,g.A});NEED(o.depth(R[0][0])==e,"(P) end, case a");return o;}
  QR q=Q(u,&R,e);return q.b;}
static QR Q(int u,const Path*R,int e){
  NEED(CH[u]!=PS[u],"Q in case a");CNT["case b"]++;int s=CH[u],v=other(s,u);Path S=readFrom(s,u),low;
  if(CUT[s]){low=Path(S.begin()+CUT[s],S.end());S.resize(CUT[s]);}
  NEED((int)flat(S).size()>=branchNodes(u,BR[u])+22,"S < B+22");
  Block Y;int dA=1;bool haveY=false;
  if(ISJ[v]){haveY=true;if(CUT[s]){CNT["Y lower piece"]++;Y=P(v,low,1);Y.flip();NEED(Y.place(low[0][0])==1,"lower piece place");}
      else{CNT["Y junction (Q)"]++;NEED(CH[v]!=s,"v chose an uncut S");QR q=Q(v,nullptr,0);Y=q.b;dA=q.d;NEED(dA<=4&&Y.place(JN[v])==dA,"(Q) place");}}
  else CNT["Y nothing"]++;
  Parts g=graft(u,BR[u],S,dA);
  vector<Block>bs{g.U,g.B,g.A};if(haveY)bs.push_back(Y);
  if(R){Path up(R->rbegin(),R->rend());vector<int>ns=flat(*R);int far=(*R)[0][0];int farSide=nodesOn(ns,COL[far]);
    Block Rb=pieceD(up,g.d,farSide-1-e);bs.insert(bs.begin(),Rb);Block o=stackBlocks(bs);o.flip();NEED(o.depth(far)==e,"(P) end, case b");return{o,-1};}
  Block o=stackBlocks(bs);NEED(o.place(JN[u])==g.d,"(Q) end");return{o,g.d};}
// ---------- test from the definition
static void test(const Block&o,int root,int e){
  NEED((int)o.v.size()==NN,"number of places");vector<int>pl(NN,-1);for(auto&x:o.v){NEED(pl[x.first]<0,"node twice");pl[x.first]=x.second;}
  int sz[2]={0,0};for(int v=0;v<NN;v++)sz[COL[v]]++;vector<int>lab(NN);vector<char>seen(NN),diff(NN);
  for(int v=0;v<NN;v++){NEED(pl[v]>=0&&pl[v]<sz[COL[v]],"place range");lab[v]=COL[v]==0?sz[0]-1-pl[v]:sz[0]+pl[v];NEED(!seen[lab[v]],"label twice");seen[lab[v]]=1;}
  for(auto&ed:ED){int a=lab[ed.first],b=lab[ed.second],d=abs(a-b);NEED(d>=1&&d<NN&&!diff[d],"difference twice");diff[d]=1;NEED((a<sz[0])!=(b<sz[0]),"alpha");}
  NEED(sz[COL[root]]-1-pl[root]==e,"root depth");}
int main(int argc,char**argv){
  int seed=atoi(argv[1]),trees=atoi(argv[2]),shape=atoi(argv[3]),maxJ=atoi(argv[4]);int cap=atoi(argv[5]);R.seed(seed);RNG.seed(seed*7+1);
  readTable("../long_arms_4_B_29dec.md");CAP=cap;
  int done=0,big=0,minJ=99,hiJ=0,minN=1<<30,maxN=0,otherRoot=0;
  while(done<trees){
    int J=argc>6?atoi(argv[6])+rnd(maxJ-atoi(argv[6])+1):1+rnd(maxJ);try{skeleton(J,shape);}catch(TooBig&){big++;NEED(big<1000000,"all too big");continue;}
    tree();if(NN>8*cap){big++;continue;}
    // condition of the theorem
    for(int s=0;s<(int)ST.size();s++){int need=0;for(int u:{ST[s].a,ST[s].b})if(ISJ[u]&&CH[u]==s)need+=branchNodes(u,BR[u])+22;NEED(nodes(ST[s].w)>=max(75,need),"generator: condition");NEED(rich(ST[s].w),"generator: rich");}
    // section 4.1: spine ends in no B(u)
    vector<int>good;for(int r=0;r<(int)INC.size();r++){if(ISJ[r])continue;bool ok=true;
      function<bool(int,int)>has=[&](int u,int s){int v=other(s,u);if(v==r)return true;if(!ISJ[v])return false;for(int t:INC[v])if(t!=s&&has(v,t))return true;return false;};
      for(int u=0;u<(int)INC.size();u++)if(ISJ[u]&&has(u,BR[u])){ok=false;break;}if(ok)good.push_back(r);}
    NEED(!good.empty(),"no root outside all B(u)");
    int r=good[rnd(good.size())];if(r!=0)otherRoot++;
    PS.assign(INC.size(),-1);vector<pair<int,int>>st{{r,-1}};while(!st.empty()){auto[x,from]=st.back();st.pop_back();for(int s:INC[x])if(s!=from){int y=other(s,x);if(ISJ[y]){PS[y]=s;st.push_back({y,s});}}}
    CUT.assign(ST.size(),0);
    for(int u=0;u<(int)INC.size();u++)if(ISJ[u])NEED(BR[u]!=PS[u]&&BR[u]!=CH[u],"B(u) not a child branch");
    for(int s=0;s<(int)ST.size();s++){int a=ST[s].a,b=ST[s].b;if(ISJ[a]&&ISJ[b]&&CH[a]==s&&CH[b]==s){int u=PS[b]==s?a:b,v=a+b-u;Path p=readFrom(s,u);int need=branchNodes(u,BR[u])+22,k=0,n=0;while(n<need){n+=p[k].size();k++;}
        NEED(n<=need+3,"upper piece length");NEED((int)flat(p).size()-n>=branchNodes(v,BR[v])+19,"lower piece length");CUT[s]=k;CNT["cut stretches"]++;}}
    // section 4.4
    int s0=INC[r][0],u0=other(s0,r),e=rnd(5);Path R0=readFrom(s0,r);
    Block o=P(u0,R0,e);if(getenv("DAMAGE")){int i=rnd(o.v.size()),j=rnd(o.v.size());while(COL[o.v[i].first]!=COL[o.v[j].first]||i==j)j=rnd(o.v.size());swap(o.v[i].second,o.v[j].second);}test(o,R0[0][0],e);
    int nj=0;for(bool x:ISJ)nj+=x;done++;minJ=min(minJ,nj);hiJ=max(hiJ,nj);minN=min(minN,NN);maxN=max(maxN,NN);CNT["junctions"]+=nj;}
  printf("seed %d shape %d: %d trees right, junctions %d..%d, nodes %d..%d, rooted elsewhere than built %d, over cap %d, labeller failures %d\n ",seed,shape,done,minJ,hiJ,minN,maxN,otherRoot,big,LABFAIL);
  for(auto&c:CNT)printf(" %s: %ld;",c.first.c_str(),c.second);printf("\n  table rows used: %zu of 20\n",ROWS.size());}
