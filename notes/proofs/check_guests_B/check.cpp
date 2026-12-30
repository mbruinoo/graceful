// Reader B's check of guests_B_29dec.md. Builds whole trees, labels them exactly as the page says, and tests each from
// the definition. Only the runs (Statement D) are labelled by another program: label() of ../check_lobster_every_B/lib.h.
// Guests are random trees (any degree) with an alpha-labelling found by search, or large caterpillars labelled by hand.
// usage: check MODE SEED TREES [arg]     MODE: t1 | t2 (arg = guests per stretch, default 4)
//        j (junction trees, arg = most junctions) | lead1 (Theorem 1 under the sharper condition of section 7)
// DAMAGE=1: two places exchanged. DAMAGE=2: one guest turned inside out after the fact. DAMAGE=3: one joining edge moved.
#include "../check_lobster_every_B/lib.h"
static mt19937 R;
static int rnd(int k){return R()%k;}
#define NEED(c,msg) do{if(!(c)){fprintf(stderr,"FAILED: %s (line %d)\n",msg,__LINE__);exit(1);}}while(0)
static map<string,long>CNT;
static bool LEAD=false;

// ---------- the whole tree
static int NN;static vector<pair<int,int>>ED;static vector<vector<int>>AD;static vector<int>COL;
static int add(){AD.push_back({});return NN++;}
static void edge(int a,int b){ED.push_back({a,b});AD[a].push_back(b);AD[b].push_back(a);}

// ---------- guests
struct Guest{int u;vector<int>ns;vector<int>pl;int pi,de;}; // ns[i] has place pl[i]; u has place pi<=4 or not, depth de; pi<=de
static int sideOf(const Guest&g,int v,const vector<int>&col){int k=0;for(int x:g.ns)k+=col[x]==col[v];return k;}
static void catLabel(T&t,const vector<int>&spine,const vector<vector<int>>&leaves,vector<int>&pl){ // caterpillar: edges left to right
  pl.assign(t.n,-1);int next[2]={0,0};auto give=[&](int v){if(pl[v]<0)pl[v]=next[t.side[v]]++;};
  for(size_t i=0;i<spine.size();i++){for(int l:leaves[i]){give(spine[i]);give(l);}if(i+1<spine.size()){give(spine[i]);give(spine[i+1]);}}
  if(t.n==1)pl[0]=0;}
static int BIG=17; // largest guest
static Guest makeGuest(int M){
  for(;;){
    T t;vector<int>pl;int style=rnd(6);
    int n;
    if(M>17&&rnd(3)){ // large caterpillar
      n=18+rnd(M-17);int k=2+rnd(n/2);vector<int>sp;vector<vector<int>>lv(k);vector<vector<int>>L(k);
      for(int i=0;i<k;i++){sp.push_back(t.add(i&1));if(i)t.edge(sp[i-1],sp[i]);}
      while(t.n<n){int i=style<3?rnd(k):(style<5?0:k-1);int l=t.add(1-t.side[sp[i]]);t.edge(sp[i],l);lv[i].push_back(l);}
      catLabel(t,sp,lv,pl);
    }else{
      n=style==0?1+rnd(min(M,17)):(style==1?min(M,17):1+rnd(min(M,17)));if(M>=12&&rnd(2))n=max(12,min(M,17)-rnd(3));
      t.add(0);for(int i=1;i<n;i++){int par=style==2?0:style==3?i-1:style==4?rnd(min(i,3)):rnd(i);int v=t.add(1-t.side[par]);t.edge(par,v);}
      pl=solve(t,{},n-2,20,3000);if(pl.empty()){if(n>1){CNT["guest tree skipped (no labelling found)"]++;continue;}pl={0};}
    }
    NEED(isAlpha(t,pl),"guest labelling");
    if(rnd(2))pl=flip(t,pl);
    int u=rnd(t.n);
    if(rnd(2)){int best=-1;for(int v=0;v<t.n;v++){int m=min(pl[v],t.sz[t.side[v]]-1-pl[v]);if(m>best){best=m;u=v;}}}
    Guest g;int base=NN;for(int i=0;i<t.n;i++){add();g.ns.push_back(base+i);}for(auto&e:t.E)edge(base+e.first,base+e.second);
    g.u=base+u;g.pl=pl;int sz=t.sz[t.side[u]];int p=pl[u],d=sz-1-p;if(p>d){g.pl=flip(t,pl);swap(p,d);}g.pi=p;g.de=d;
    CNT[g.pi>=5?"deep guest":g.de>=5?"one-sided guest":"two-sided guest"]++;
    return g;}}
static bool tight(const Guest&a,const Guest&b){return a.de>4&&b.de>4&&(a.pi>4||b.pi>4);}

// ---------- runs and stretches
typedef vector<vector<int>> Run; // letters: [spine, branch node, leaves]
static W wordOf(const Run&r){W w;for(auto&g:r)w+=char('0'+g.size()-1);return w;}
static int runNodes(const Run&r){int k=0;for(auto&g:r)k+=g.size();return k;}
static bool rich(const W&w){if(w.find("000")!=W::npos)return false;for(int i=0;i+8<=(int)w.size();i++){bool odd=true,a=true,b=true;for(int k=0;k<8;k++){char c=w[i+k];odd&=c=='1'||c=='3';a&=c==(k%2?'2':'0');b&=c==(k%2?'0':'2');}if(odd||a||b)return false;}return true;}
static W richWord(int target){ // between target and target+3 nodes
  int style=rnd(5);for(;;){W w;int n=0,bad=0;while(n<target&&bad<200){char c=style==0?'0'+rnd(4):style==1?(rnd(2)?'1':'3'):style==2?(w.size()%2?'2':'0'):style==3?(rnd(8)?'3':'0'):(rnd(8)?'0':'2');
      if(rnd(8)==0||bad>3)c='0'+rnd(4);if(!rich(w.substr(w.size()>7?w.size()-7:0)+c)){bad++;continue;}bad=0;w+=c;n+=c-'0'+1;}
    if(n>=target&&rich(w))return w;}}
static Run makeRun(int target){Run r;for(char c:richWord(target)){vector<int>g{add()};int l=c-'0';if(l){g.push_back(add());edge(g[0],g[1]);for(int k=1;k<l;k++){g.push_back(add());edge(g[1],g.back());}}if(!r.empty())edge(r.back()[0],g[0]);r.push_back(g);}return r;}
struct Stretch{vector<Run>run;vector<Guest>g;}; // run0 g0 run1 ... ; g.size()+1==run.size()
static int first(const Stretch&s){return s.run[0][0][0];}
static int last(const Stretch&s){return s.run.back().back()[0];}
static Stretch rev(Stretch s){reverse(s.run.begin(),s.run.end());reverse(s.g.begin(),s.g.end());for(auto&r:s.run)reverse(r.begin(),r.end());return s;}
static vector<int>flat(const Run&r){vector<int>o;for(auto&g:r)o.insert(o.end(),g.begin(),g.end());return o;}
static vector<int>flat(const Stretch&s){vector<int>o;for(auto&r:s.run){auto f=flat(r);o.insert(o.end(),f.begin(),f.end());}for(auto&g:s.g)o.insert(o.end(),g.ns.begin(),g.ns.end());return o;}
static void join(const Stretch&s){for(size_t i=0;i<s.g.size();i++){edge(s.run[i].back()[0],s.g[i].u);edge(s.g[i].u,s.run[i+1][0][0]);}}
// which inner runs must be long (>= 2 n1 + 3): the hypothesis of Theorem 1 (LEAD: that of section 7)
static vector<bool>needLong(const vector<Guest>&g){int k=g.size();vector<bool>L(k+1,false);
  if(!LEAD){for(int i=1;i<k;i++)L[i]=tight(g[i-1],g[i]);return L;}
  int lastDeep=-1;bool reset=false;for(int i=0;i<k;i++){
    if(g[i].pi>=5){if(lastDeep>=0&&!reset){int j=lastDeep+1+rnd(i-lastDeep);L[j]=true;}lastDeep=i;reset=false;}
    else if(g[i].de<=4)reset=true;}
  return L;}
// guests, then runs: endFirst/endLast = least size of the outer runs
static Stretch makeStretch(int n1,int k,int M,int needFirst,int needLast,int needTotal){
  Stretch s;for(int i=0;i<k;i++)s.g.push_back(makeGuest(M));auto L=needLong(s.g);
  auto jit=[&]{return rnd(3)?0:rnd(4)?rnd(5):rnd(80);};
  vector<int>want(k+1,n1);for(int i=1;i<k;i++)if(L[i])want[i]=2*n1+3;want[0]=max(want[0],needFirst);want[k]=max(want[k],needLast);
  if(k==0)want[0]=max(want[0],needLast);
  int tot=0;for(int i=0;i<=k;i++)tot+=want[i];for(auto&g:s.g)tot+=g.ns.size();if(tot<needTotal)want[rnd(k+1)]+=needTotal-tot;
  for(int i=0;i<=k;i++){s.run.push_back(makeRun(want[i]+jit()));if(i&&i<k&&L[i])CNT["long inner run"]++;}
  join(s);return s;}

// ---------- blocks
struct Block{vector<pair<int,int>>v;
  array<int,2>size()const{array<int,2>a{0,0};for(auto&x:v)a[COL[x.first]]++;return a;}
  int place(int n)const{for(auto&x:v)if(x.first==n)return x.second;NEED(false,"node not in block");return -1;}
  int depth(int n)const{return size()[COL[n]]-1-place(n);}
  void flip_(){auto a=size();for(auto&x:v)x.second=a[COL[x.first]]-1-x.second;}};
static Block stackB(const vector<Block>&bs){Block o;array<int,2>off{0,0};for(auto&b:bs){for(auto&x:b.v)o.v.push_back({x.first,x.second+off[COL[x.first]]});auto a=b.size();off[0]+=a[0];off[1]+=a[1];}return o;}
static int onColour(const vector<int>&ns,int c){int k=0;for(int x:ns)k+=COL[x]==c;return k;}
struct End{bool depth;int v;};
static Block labelRun(const Run&r,End a,End b){
  W w=wordOf(r);vector<int>ns=flat(r);int f=r[0][0],l=r.back()[0];int A=onColour(ns,COL[f]),B=onColour(ns,COL[l]);
  int p=a.depth?A-1-a.v:a.v,q=b.depth?B-1-b.v:b.v;NEED(rich(w)&&runNodes(r)>=67,"run not rich or short");
  NEED(p>=0&&q>=0&&p<A&&q<B,"place out of range");NEED(inD(w,p,q),"not a pair of D");NEED(!excludedPair(w,p,q),"excluded pair");
  vector<int>out;bool ok=false;for(int k=0;k<30&&!ok;k++){labCalls=0;ok=label(w,p,q,out);}
  if(!ok){fprintf(stderr,"labeller gave up: %s %d %d\n",w.c_str(),p,q);exit(2);}
  Block o;for(size_t i=0;i<ns.size();i++)o.v.push_back({ns[i],out[i]});return o;}
static Block guestBlock(const Guest&g,int s){ // u on place s (pi or de)
  Block b;for(size_t i=0;i<g.ns.size();i++)b.v.push_back({g.ns[i],g.pl[i]});if(b.place(g.u)!=s)b.flip_();NEED(b.place(g.u)==s,"guest place");return b;}

// ---------- Theorem 1: first spine node on place p, last at depth e
static Block thm1(const Stretch&S,int n1,int p,int e){
  int k=S.g.size();vector<int>s(k),t(k);
  for(int i=0;i<k;i++){const Guest&g=S.g[i];s[i]=g.pi;t[i]=g.de;}
  if(LEAD){ // section 7: a one-sided guest faces the next deep guest, if no long run or two-sided guest comes first
    for(int i=0;i<k;i++){const Guest&g=S.g[i];if(g.pi>=5||g.de<=4)continue;bool right=false;
      for(int j=i+1;j<k;j++){if(runNodes(S.run[j])>=2*n1+3)break;if(S.g[j].pi>=5){right=true;break;}if(S.g[j].de<=4)break;}
      if(right){s[i]=g.de;t[i]=g.pi;CNT["guest faces right"]++;}}}
  vector<Block>bs;
  for(int i=0;i<=k;i++){
    End a=i?End{false,t[i-1]}:End{false,p},b=i<k?End{true,s[i]}:End{true,e};
    if(i&&i<k&&t[i-1]>4&&s[i]>4){
      Run x,y;int n=0;for(auto&l:S.run[i]){if(n<n1){x.push_back(l);n+=l.size();}else y.push_back(l);}
      NEED(runNodes(S.run[i])>=2*n1+3&&runNodes(y)>=n1,"no long run where one is needed");
      bs.push_back(labelRun(x,a,{true,1}));bs.push_back(labelRun(y,{false,1},b));CNT["run cut in two"]++;
    }else{bs.push_back(labelRun(S.run[i],a,b));if(i&&i<k)CNT[t[i-1]<=4?"inner run, low end at the left guest":"inner run, low end at the right guest"]++;}
    if(i<k)bs.push_back(guestBlock(S.g[i],s[i]));}
  Block o=stackB(bs);NEED(o.place(first(S))==p&&o.depth(last(S))==e,"Theorem 1 ends");return o;}
// ---------- Theorem 2: first on place p, last on place q >= G+1; the last run is cut as b a with a >= amin nodes
static Block thm2(const Stretch&S,int n1,int p,int q,int amin){
  Run b=S.run.back(),a;int n=0;while(n<amin){NEED(!b.empty(),"a too long");a.insert(a.begin(),b.back());n+=b.back().size();b.pop_back();}
  NEED(amin>=n1&&runNodes(b)>=n1,"Theorem 2 cut");
  int z=last(S);vector<int>ns=flat(S),av=flat(a);int G=onColour(ns,COL[z])-onColour(av,COL[z]);NEED(q>=G+1&&q<G+onColour(av,COL[z]),"q out of range");
  int d=q-G==1?2:1;Stretch S2=S;S2.run.back()=b;
  Block o=stackB({thm1(S2,n1,p,d),labelRun(a,{false,d},{false,q-G})});NEED(o.place(first(S))==p&&o.place(z)==q,"Theorem 2 ends");return o;}

// ---------- the junction theorem
struct Node{bool junction=false;int id=-1;int parentStretch=-1;int child[2]={-1,-1};int chosen=-1,branch=-1;};
struct Arm{int up,low;Stretch s;int cut=-1;}; // s read from the upper end; cut: number of letters of run0 in the upper piece
static vector<Node>N;static vector<Arm>A_;static int n1_,M_;
static vector<int>below(int s){vector<int>o=flat(A_[s].s);int v=A_[s].low;if(N[v].junction){o.push_back(N[v].id);for(int i=0;i<2;i++){auto b=below(N[v].child[i]);o.insert(o.end(),b.begin(),b.end());}}return o;}
struct Want{int free,branch;}; // guest-free nodes asked at the end next to the junction, and |B|
static Block P(int u,const Stretch&Rs,int e);
struct QR{Block b;int d;};
static QR Q(int u,const Stretch*Rs,int e);
static Block branchBlock(int s,int depth){ // child branch not chosen: its node next to u at the given depth
  int v=A_[s].low;CNT[N[v].junction?"unchosen child with a junction":"unchosen child to a spine end"]++;
  if(!N[v].junction)return thm1(rev(A_[s].s),n1_,0,depth);NEED(A_[s].cut<0,"cut unchosen");return P(v,A_[s].s,depth);}
static const int DU[4]={0,0,1,1};static const vector<int>ROW[4]={{0,0},{0,0,1},{1,1,0,0},{1,2,0,0,1}};
static const int PU[4]={0,1,0,0};
struct Parts{Block U,B,Al;int d;};
static Parts graft(int u,int bs,Stretch S,int farDepth){ // S read from u; A = S without its first letter
  Parts o;int uu=N[u].id;vector<int>Bn=below(bs);vector<int>head=S.run[0][0];S.run[0].erase(S.run[0].begin());
  int l=head.size()-1;vector<int>un{uu};un.insert(un.end(),head.begin(),head.end());
  for(size_t i=0;i<un.size();i++)o.U.v.push_back({un[i],ROW[l][i]});
  o.d=DU[l];int x=head[0],a=first(S);NEED(o.U.place(uu)==DU[l]&&o.U.depth(uu)==PU[l]&&o.U.depth(x)==0,"table of U");
  int beta=onColour(Bn,COL[x]);
  o.B=branchBlock(bs,PU[l]);o.B.flip_();NEED(o.B.v.size()==Bn.size()&&o.B.place(first(A_[bs].s))==PU[l],"B");
  vector<int>An=flat(S);int Na=onColour(An,COL[a]);NEED(Na>=beta+6,"room in A");
  Stretch Ar=rev(S);
  if(S.g.empty()){o.Al=labelRun(S.run[0],{false,beta},{true,farDepth});CNT["A without guests"]++;}
  else{int amin=max(n1_,3*(int)Bn.size()+10); // beta <= |B|
    int q=Na-1-beta;Block t=thm2(Ar,n1_,farDepth,q,amin);t.flip_();o.Al=t;CNT["A with guests (Theorem 2)"]++;}
  NEED(o.Al.place(a)==beta&&o.Al.depth(last(S))==farDepth,"ends of A");
  return o;}
static Block P(int u,const Stretch&Rs,int e){
  if(N[u].chosen==N[u].parentStretch){CNT["case a"]++;int T2=-1;for(int i=0;i<2;i++)if(N[u].child[i]!=N[u].branch)T2=N[u].child[i];
    Parts g=graft(u,N[u].branch,rev(Rs),e);Block Tb=branchBlock(T2,g.d);
    Block o=stackB({Tb,g.U,g.B,g.Al});NEED(o.depth(first(Rs))==e,"(P), case a");return o;}
  return Q(u,&Rs,e).b;}
static QR Q(int u,const Stretch*Rs,int e){
  NEED(N[u].chosen!=N[u].parentStretch,"(Q) in case a");CNT["case b"]++;int s=N[u].chosen,v=A_[s].low;Stretch S=A_[s].s,lowS;bool cut=A_[s].cut>=0;
  if(cut){lowS=S;lowS.run[0].erase(lowS.run[0].begin(),lowS.run[0].begin()+A_[s].cut);Stretch up;up.run.push_back(Run(S.run[0].begin(),S.run[0].begin()+A_[s].cut));S=up;}
  Block Y;bool haveY=false;int dA=1;
  if(N[v].junction){haveY=true;
    if(cut){CNT["Y: lower piece of a stretch chosen twice"]++;Y=P(v,lowS,1);Y.flip_();NEED(Y.place(first(lowS))==1,"lower piece");}
    else{CNT["Y: junction, by (Q)"]++;NEED(N[v].chosen!=s,"v chose an uncut S");QR q=Q(v,nullptr,0);Y=q.b;dA=q.d;NEED(dA<=4&&Y.place(N[v].id)==dA,"(Q) place");}}
  else CNT["Y: nothing"]++;
  Parts g=graft(u,N[u].branch,S,dA);vector<Block>bs{g.U,g.B,g.Al};if(haveY)bs.push_back(Y);
  if(Rs){Block Rb=thm1(*Rs,n1_,e,g.d);bs.insert(bs.begin(),Rb);Block o=stackB(bs);o.flip_();NEED(o.depth(first(*Rs))==e,"(P), case b");return{o,-1};}
  Block o=stackB(bs);NEED(o.place(N[u].id)==g.d,"(Q)");return{o,g.d};}
// build bottom-up: returns the demand of v on its parent stretch
static Want build(int v,int depth,int &budget){
  Want none{0,0};if(!N[v].junction)return none;
  Want w[2];int s[2];
  for(int i=0;i<2;i++){Node c;if(budget>0&&rnd(3)){c.junction=true;budget--;}c.id=add();if(!c.junction){/* spine end: unused id */AD.pop_back();NN--;c.id=-1;}
    N.push_back(c);int ci=N.size()-1;A_.push_back({v,ci,{},-1});s[i]=A_.size()-1;N[ci].parentStretch=s[i];N[v].child[i]=s[i];}
  for(int i=0;i<2;i++)w[i]=build(A_[s[i]].low,depth+1,budget);
  auto mk=[&](int i,Want top){ // content of child stretch i, asked top at v and w[i] at its lower end
    int k=rnd(3);int total=(top.free&&w[i].free)?3*(top.branch+w[i].branch)+3*n1_+100:0;
    if(total>60000||top.free>60000||w[i].free>60000)throw 1;
    A_[s[i]].s=makeStretch(n1_,k,M_,top.free,w[i].free,total);
    int c=A_[s[i]].low;if(N[c].junction){edge(last(A_[s[i]].s),N[c].id);for(int j=0;j<2;j++)edge(N[c].id,first(A_[N[c].child[j]].s));}};
  int pick=rnd(3);
  if(pick<2){int i=pick,j=1-pick;mk(j,none);int b=below(s[j]).size();N[v].chosen=s[i];N[v].branch=s[j];mk(i,{3*b+2*n1_+50,b});return none;}
  mk(0,none);mk(1,none);int j=rnd(2);N[v].chosen=N[v].parentStretch;N[v].branch=s[j];int b=below(s[j]).size();return{3*b+2*n1_+50,b};}

// ---------- test from the definition
static void colour(){COL.assign(NN,-1);vector<int>q{0};COL[0]=0;for(size_t i=0;i<q.size();i++)for(int y:AD[q[i]])if(COL[y]<0){COL[y]=1-COL[q[i]];q.push_back(y);}
  NEED((int)q.size()==NN&&(int)ED.size()==NN-1,"not a tree");}
static const char*test(const Block&o){
  if((int)o.v.size()!=NN)return "number of places";int sz[2]={0,0};for(int v=0;v<NN;v++)sz[COL[v]]++;vector<int>lab(NN,-1);vector<char>seen(NN),diff(NN);
  for(auto&x:o.v){int v=x.first,c=COL[v];if(x.second<0||x.second>=sz[c]||lab[v]>=0)return "place";lab[v]=c==0?sz[0]-1-x.second:sz[0]+x.second;if(seen[lab[v]])return "label twice";seen[lab[v]]=1;}
  for(auto&e:ED){int a=lab[e.first],b=lab[e.second],d=abs(a-b);if(d<1||d>=NN||diff[d])return "length twice";diff[d]=1;if((a<sz[0])==(b<sz[0]))return "not alpha";}
  return nullptr;}
static void reset(){NN=0;ED.clear();AD.clear();N.clear();A_.clear();}

int main(int argc,char**argv){
  NEED(argc>=4,"usage: check MODE SEED TREES [arg]");string mode=argv[1];int seed=atoi(argv[2]),trees=atoi(argv[3]),arg=argc>4?atoi(argv[4]):4;
  R.seed(seed);RNG.seed(seed*11+3);LEAD=mode=="lead1";int damage=getenv("DAMAGE")?atoi(getenv("DAMAGE")):0;
  int done=0,right=0,refused=0,over=0,minN=1<<30,maxN=0,skipped=0;
  while(done<trees){
    reset();int Ms[5]={10,11,17,25,40};M_=Ms[rnd(5)];if(mode=="j")M_=Ms[rnd(4)];n1_=max(67,3*M_+16);
    Block o;int want1=-1,want2=-1,v1=-1,v2=-1;bool q_mode=false;vector<pair<int,int>>guestEdges;
    if(mode=="j"){
      try{int budget=1+rnd(arg);Node root;root.id=-1;N.push_back(root);Node j;j.junction=true;budget--;j.id=add();N.push_back(j);A_.push_back({0,1,{},-1});N[1].parentStretch=0;
        Want w=build(1,0,budget);if(w.free>60000)throw 1;A_[0].s=makeStretch(n1_,rnd(3),M_,0,w.free,0);edge(last(A_[0].s),N[1].id);for(int i=0;i<2;i++)edge(N[1].id,first(A_[N[1].child[i]].s));}
      catch(int){if(++over>100000)break;continue;}
      if(NN>150000){over++;continue;}
      colour();
      // section 4.2: cut the stretches chosen from both ends
      for(size_t s=0;s<A_.size();s++){Arm&m=A_[s];if(N[m.up].junction&&N[m.low].junction&&N[m.up].chosen==(int)s&&N[m.low].chosen==(int)s){
          int need=3*(int)below(N[m.up].branch).size()+44,n=0,k=0;while(n<need){n+=m.s.run[0][k].size();k++;}
          NEED(n<=need+3,"upper piece");NEED(runNodes(m.s.run[0])-n>=n1_,"cut leaves no run");m.cut=k;CNT["stretches cut"]++;}}
      int e=rnd(5);o=P(1,A_[0].s,e);v1=first(A_[0].s);want1=e;
    }else{
      int k=1+rnd(arg);if(mode=="t2"){Stretch S=makeStretch(n1_,k,M_,0,2*n1_+3+rnd(300),0);colour();
        int room=runNodes(S.run.back());int amin=n1_+(rnd(3)?0:rnd(60));if(amin+n1_+3>room)amin=n1_;
        int z=last(S);vector<int>ns=flat(S);
        Run aa;{Run bb=S.run.back();int m=0;while(m<amin){aa.insert(aa.begin(),bb.back());m+=bb.back().size();bb.pop_back();}}
        auto av=flat(aa);int G=onColour(ns,COL[z])-onColour(av,COL[z]),hi=G+onColour(av,COL[z])-1;
        int p=rnd(5),q=rnd(3)==0?G+1+rnd(3):rnd(3)==0?hi-rnd(3):G+1+rnd(hi-G);
        o=thm2(S,n1_,p,q,amin);v1=first(S);v2=z;want1=p;want2=q;q_mode=true;
        for(size_t i=0;i<S.g.size();i++)guestEdges.push_back({S.g[i].u,S.run[i+1][0][0]});
      }else{Stretch S=makeStretch(n1_,k,M_,0,0,0);colour();int p=rnd(5),e=rnd(5);o=thm1(S,n1_,p,e);v1=first(S);v2=last(S);want1=p;want2=e;
        for(size_t i=0;i<S.g.size();i++)guestEdges.push_back({S.g[i].u,S.run[i+1][0][0]});}
    }
    if(damage==1){int i=rnd(o.v.size()),j=rnd(o.v.size());while(i==j||COL[o.v[i].first]!=COL[o.v[j].first])j=rnd(o.v.size());swap(o.v[i].second,o.v[j].second);}
    if(damage==2){ // turn one guest inside out in place; a guest with u exactly mid-side (pi = delta) stays valid, so skip it
      NEED(!guestEdges.empty(),"damage 2 is for t1/t2");bool moved=false;
      for(size_t gi=0;gi<guestEdges.size()&&!moved;gi++){int u=guestEdges[gi].first;vector<char>in(NN);vector<int>st{u};in[u]=1;
        // join() added the two stretch edges of u after its guest edges and before those of the next guest
        for(size_t i=0;i<st.size();i++){int x=st[i];for(size_t k=0;k<AD[x].size()-(x==u?2:0);k++){int y=AD[x][k];if(!in[y]){in[y]=1;st.push_back(y);}}}
        int lo[2]={1<<30,1<<30},hi[2]={-1,-1};for(auto&x:o.v)if(in[x.first]){int c=COL[x.first];lo[c]=min(lo[c],x.second);hi[c]=max(hi[c],x.second);}
        int cu=COL[u];if(lo[cu]+hi[cu]-o.place(u)==o.place(u))continue;
        moved=true;for(auto&x:o.v)if(in[x.first]){int c=COL[x.first];x.second=lo[c]+hi[c]-x.second;}}
      if(!moved){skipped++;continue;}}
    if(damage==3){ // one joining edge moved to another node
      NEED(!guestEdges.empty(),"damage 3 is for t1/t2");int u=guestEdges[0].first,w=guestEdges[0].second;
      for(auto&e:ED)if((e.first==u&&e.second==w)||(e.first==w&&e.second==u)){int z=w;while(z==w||z==u||COL[z]!=COL[w])z=rnd(NN);e={u,z};}}
    const char*bad=test(o);
    if(!bad&&v1>=0){vector<int>sz={0,0};for(int v=0;v<NN;v++)sz[COL[v]]++;
      if(mode=="j"){if(o.depth(v1)!=want1)bad="root depth";}else if(q_mode){if(o.place(v1)!=want1||o.place(v2)!=want2)bad="end places";}else if(o.place(v1)!=want1||o.depth(v2)!=want2)bad="end places";}
    done++;if(bad){refused++;if(!damage){fprintf(stderr,"WRONG tree %d: %s\n",done,bad);exit(1);}}else right++;
    minN=min(minN,NN);maxN=max(maxN,NN);}
  if(damage)printf("%s seed %d DAMAGE=%d: %d damaged, %d refused, %d accepted (%d skipped: nothing moved)\n",mode.c_str(),seed,damage,done,refused,right,skipped);
  else{printf("%s seed %d: %d trees right, %d wrong, nodes %d..%d, over cap %d\n ",mode.c_str(),seed,right,refused,minN,maxN,over);for(auto&c:CNT)printf(" %s: %ld;",c.first.c_str(),c.second);printf("\n");}
}
