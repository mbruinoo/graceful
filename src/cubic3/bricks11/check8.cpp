// BRICKS11: the theorem of 43.8 on random trees whose stretches are lobster words (0..3) or words over d g i j.
// Skeleton, rooting and induction as in reader B's check of 43.8 (check_long_arms_4_B); the junction block is new.
// usage: check8 SEED TREES SHAPE MAXJ CAP [MINJ];  env CONTROL=noshift (put a on place delta, not delta+beta) or swap
#include "pieces.h"
// ---------- skeleton
struct Sk{vector<int>end[2];} ;
struct Stretch{int a,b;W w;}; // skeleton ends a,b; word read from a
static vector<Stretch>ST;static vector<vector<int>>INC;static vector<bool>ISJ;
static vector<int>CH,BR; // per skeleton node: chosen stretch s(u), stretch starting the branch B(u)
static int other(int s,int v){return ST[s].a==v?ST[s].b:ST[s].a;}
static int branchNodes(int u,int s){ // nodes on the side of u that starts with stretch s
  int v=other(s,u),n=lnodes(ST[s].w);if(ISJ[v]){n+=1;for(int t:INC[v])if(t!=s)n+=branchNodes(v,t);}return n;}
static int newNode(bool j){INC.push_back({});ISJ.push_back(j);CH.push_back(-1);BR.push_back(-1);return INC.size()-1;}
static int newStretch(int a,int b){ST.push_back({a,b,""});int s=ST.size()-1;INC[a].push_back(s);INC[b].push_back(s);return s;}
struct TooBig{};static int CAP;
static int jitter(){return rnd(3)?0:rnd(4)?rnd(4):rnd(60);}
static vector<int>KIND;
static int minLen(int s){return KIND[s]?29:75;}
static void setLen(int s,int need){KIND.resize(ST.size(),0);KIND[s]=rnd(3)>0;int L=max(minLen(s),need)+jitter();if(L>CAP)throw TooBig();ST[s].w=KIND[s]?deepWord(L):lobWord(L);
  if(KIND[s]&&rnd(8)){ST[s].w.front()=rnd(2)?'d':'g';ST[s].w.back()=rnd(2)?'d':'g';while(lnodes(ST[s].w)<L)ST[s].w.insert(1,1,'d');} // mostly d/g at both ends
  if(rnd(2))reverse(ST[s].w.begin(),ST[s].w.end());}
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
  KIND.clear();ST.clear();INC.clear();ISJ.clear();CH.clear();BR.clear();
  int r=newNode(false),u=newNode(true);int top=newStretch(r,u);
  struct Op{int junction,stretch;};vector<pair<int,int>>open; // (node,stretch) of ends that can be split
  auto addEnd=[&](int from){int e=newNode(false);int s=newStretch(from,e);open.push_back({e,s});};
  addEnd(u);addEnd(u);
  for(int k=1;k<J;k++){int i=shape?open.size()-1-rnd(2):rnd(open.size());int e=open[i].first;open.erase(open.begin()+i);ISJ[e]=true;addEnd(e);addEnd(e);}
  int d=build(u,top);setLen(top,d);}
static vector<int>JN;static vector<Path>SP;
static void tree(){newTree();JN.assign(INC.size(),-1);for(int v=0;v<(int)INC.size();v++)if(ISJ[v])JN[v]=addNode();
  SP.assign(ST.size(),{});for(int s=0;s<(int)ST.size();s++)SP[s]=hang(ST[s].w,JN[ST[s].a],JN[ST[s].b]);colour();}
static Path readFrom(int s,int v){Path p=SP[s];if(ST[s].a!=v){NEED(ST[s].b==v,"end");reverse(p.begin(),p.end());}return p;}
static map<string,long>CNT;struct NoRoom{};
static vector<int>PS,CUT;
static Block P(int u,const Path&R,int e);
struct QR{Block b;int d;};
static QR Q(int u,const Path*R,int e);
static Block pieceD(const Path&path,int dFirst,int dLast){vector<int>ns=flat(path);int f=path[0][0],l=path.back()[0];
  return piece(path,nodesOn(ns,COL[f])-1-dFirst,nodesOn(ns,COL[l])-1-dLast);}
static Block branch(int u,int s,int e){int v=other(s,u);Path path=readFrom(s,u);NEED(CH[u]!=s,"branch is the chosen stretch");
  if(!ISJ[v])return pieceD(path,e,5);NEED(!CUT[s],"cut stretch unchosen");return P(v,path,e);}
// lobster letters: reader B's table of 43.8 section 5 (u plus one or two letters); read from the proof file
struct LRow{int d,p,dl;vector<int>pl;};static map<string,LRow>LT8;
static void readTable(const char*f){ifstream in(f);NEED(in,"no proof file");string line;bool on=false;
  while(getline(in,line)){if(line.rfind("| letters | d | p |",0)==0){on=true;getline(in,line);continue;}if(!on)continue;if(line.empty()||line[0]!='|')break;
    vector<string>c;string x;stringstream ss(line);while(getline(ss,x,'|'))c.push_back(x);string w;for(char ch:c[1])if(isdigit(ch))w+=ch;LRow r;r.d=stoi(c[2]);r.p=stoi(c[3]);r.dl=stoi(c[4]);
    string num;for(char ch:c[5]+" "){if(isdigit(ch))num+=ch;else if(!num.empty()){r.pl.push_back(stoi(num));num="";}}LT8[w]=r;}
  NEED(LT8.size()==20,"table does not have 20 rows");}
struct Parts{Block U,B,A;int d;};
static Parts graft(int u,int Bs,const Path&S,int dLast){
  Parts o;int uu=JN[u],c=COL[uu];
  vector<int>Bn;function<void(int,int)>go=[&](int x,int s){auto f=flat(SP[s]);Bn.insert(Bn.end(),f.begin(),f.end());int y=other(s,x);if(ISJ[y]){Bn.push_back(JN[y]);for(int t:INC[y])if(t!=s)go(y,t);}};go(u,Bs);
  vector<int>Sn=flat(S);W sw=letters(S);bool deep=isDeepW(sw);
  int b1=nodesOn(Bn,1-c),b0=nodesOn(Bn,c),s0=nodesOn(Sn,c),s1=nodesOn(Sn,1-c);
  NEED((int)Sn.size()>=(int)Bn.size()+(deep?13:18),"S too short");
  int m,d,p,dl;Path head;
  if(deep){
    bool dg=sw[0]=='d'||sw[0]=='g',one=dg&&s0-2>=b1+8;
    if(s1>=b0+6&&(!one||rnd(4))){m=0;d=p=dl=0;o.U.v={{uu,0}};CNT["deep m=0"]++;}
    else if(dg){m=1;d=getenv("DZERO")?0:2;p=2-d;dl=d?0:minDl(sw.substr(0,1),0);NEED(dl>=0,"no u+d/g block");head=Path(S.begin(),S.begin()+1);NEED(s0-2>=b1+6+dl,"colour count, m=1");o.U=ublock(uu,head,d,dl);CNT["deep m=1"]++;}
    else throw NoRoom();}
  else{m=s0>=b1+7?1:2;head=Path(S.begin(),S.begin()+m);LRow&r=LT8.at(letters(head));d=r.d;p=r.p;dl=r.dl;vector<int>un{uu};for(int x:flat(head))un.push_back(x);
    for(size_t i=0;i<un.size();i++)o.U.v.push_back({un[i],r.pl[i]});CNT[m==1?"lobster m=1":"lobster m=2"]++;}
  Path A_(S.begin()+m,S.end());int x=m?head.back()[0]:uu,a=A_[0][0];NEED(o.U.place(uu)==d&&o.U.depth(uu)==p&&o.U.depth(x)==dl,"U ends");
  int beta=nodesOn(Bn,COL[x]);vector<int>An=flat(A_);int aSide=nodesOn(An,COL[a]);NEED(aSide>=dl+beta+6,"room in A");
  o.d=d;o.B=branch(u,Bs,p);o.B.flip();NEED(o.B.place(readFrom(Bs,u)[0][0])==p,"b place");
  int place=dl+beta;if(getenv("CONTROL")&&string(getenv("CONTROL"))=="noshift")place=dl;
  o.A=pieceD(A_,aSide-1-place,dLast);return o;}
static Block P(int u,const Path&R,int e){Path up(R.rbegin(),R.rend());
  if(CH[u]==PS[u]){CNT["case a"]++;int T2=-1;for(int s:INC[u])if(s!=PS[u]&&s!=BR[u])T2=s;
    Parts g=graft(u,BR[u],up,e);Block T_=branch(u,T2,g.d);return stackBlocks({T_,g.U,g.B,g.A});}
  QR q=Q(u,&R,e);return q.b;}
static QR Q(int u,const Path*R,int e){
  CNT["case b"]++;int s=CH[u],v=other(s,u);Path S=readFrom(s,u),low;
  if(CUT[s]){low=Path(S.begin()+CUT[s],S.end());S.resize(CUT[s]);}
  Block Y;int dA=1;bool haveY=false;
  if(ISJ[v]){haveY=true;if(CUT[s]){Y=P(v,low,1);Y.flip();}else{NEED(CH[v]!=s,"v chose an uncut S");QR q=Q(v,nullptr,0);Y=q.b;dA=q.d;}}
  Parts g=graft(u,BR[u],S,dA);vector<Block>bs{g.U,g.B,g.A};if(haveY)bs.push_back(Y);
  if(R){Path up(R->rbegin(),R->rend());vector<int>ns=flat(*R);int far=(*R)[0][0];Block Rb=pieceD(up,g.d,nodesOn(ns,COL[far])-1-e);bs.insert(bs.begin(),Rb);Block o=stackBlocks(bs);o.flip();return{o,-1};}
  return{stackBlocks(bs),g.d};}
int main(int argc,char**argv){
  int seed=atoi(argv[1]),trees=atoi(argv[2]),shape=atoi(argv[3]),maxJ=atoi(argv[4]);CAP=atoi(argv[5]);R.seed(seed);RNG.seed(seed*7+1);
  readTable("../../../notes/proofs/long_arms_4_B_29dec.md");bool control=getenv("CONTROL");
  int done=0,right=0,wrong=0,big=0,noroom=0,minN=1<<30,maxN=0,hiJ=0,mixed=0;
  while(done<trees){
    int J=argc>6?atoi(argv[6])+rnd(maxJ-atoi(argv[6])+1):1+rnd(maxJ);try{skeleton(J,shape);}catch(TooBig&){big++;NEED(big<1000000,"all too big");continue;}
    tree();if(NN>8*CAP){big++;continue;}
    for(int s=0;s<(int)ST.size();s++){int need=0;for(int u:{ST[s].a,ST[s].b})if(ISJ[u]&&CH[u]==s)need+=branchNodes(u,BR[u])+22;NEED(lnodes(ST[s].w)>=max(minLen(s),need),"condition");}
    vector<int>good;for(int r=0;r<(int)INC.size();r++){if(ISJ[r])continue;bool ok=true;
      function<bool(int,int)>has=[&](int u,int s){int v=other(s,u);if(v==r)return true;if(!ISJ[v])return false;for(int t:INC[v])if(t!=s&&has(v,t))return true;return false;};
      for(int u=0;u<(int)INC.size();u++)if(ISJ[u]&&has(u,BR[u])){ok=false;break;}if(ok)good.push_back(r);}
    NEED(!good.empty(),"no root");int r=good[rnd(good.size())];
    PS.assign(INC.size(),-1);vector<pair<int,int>>st{{r,-1}};while(!st.empty()){auto[x,from]=st.back();st.pop_back();for(int s:INC[x])if(s!=from){int y=other(s,x);if(ISJ[y]){PS[y]=s;st.push_back({y,s});}}}
    CUT.assign(ST.size(),0);
    for(int s=0;s<(int)ST.size();s++){int a=ST[s].a,b=ST[s].b;if(ISJ[a]&&ISJ[b]&&CH[a]==s&&CH[b]==s){int u=PS[b]==s?a:b,v=a+b-u;Path p=readFrom(s,u);int need=branchNodes(u,BR[u])+22,k=0,n=0;while(n<need){n+=p[k].size();k++;}
        NEED(n<=need+6,"upper piece");NEED((int)flat(p).size()-n>=branchNodes(v,BR[v])+16,"lower piece");CUT[s]=k;CNT["cut stretches"]++;}}
    int s0=INC[r][0],u0=other(s0,r),e=rnd(5);Path R0=readFrom(s0,r);Block o;
    try{o=P(u0,R0,e);}catch(NoRoom&){noroom++;continue;}
    if(control&&string(getenv("CONTROL"))=="swap")o=damaged(o);
    bool ok=isGood(o)&&o.depth(R0[0][0])==e;done++;ok?right++:wrong++;if(!ok&&!control){fprintf(stderr,"WRONG tree %d\n",done);return 1;}
    int nj=0;for(bool x:ISJ)nj+=x;hiJ=max(hiJ,nj);minN=min(minN,NN);maxN=max(maxN,NN);bool d0=0,d1=0;for(int k:KIND)k?d1=1:d0=1;mixed+=d0&&d1;}
  printf("seed %d shape %d%s: %d right, %d wrong; %d trees mix the two alphabets; junctions up to %d, nodes %d..%d; skipped: %d over cap, %d with an i/j-first chosen stretch and no colour room\n",seed,shape,control?" CONTROL":"",right,wrong,mixed,hiJ,minN,maxN,big,noroom);
  for(auto&c:CNT)printf(" %s: %ld;",c.first.c_str(),c.second);printf("\n pieces labelled: lobster %ld, dgij %ld (fallback %ld)\n",PIECES[0],PIECES[1],FALLBACK);}
