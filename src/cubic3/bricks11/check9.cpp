// BRICKS11: 43.9 with stretches over d g i j. Three arms at one node u (rule F) and the hung meeting (rule H).
// X is a d/g/i/j stretch of >= 36 nodes; Y, G are any mixed stretch (lobster or deep). usage: check9 SEED TREES
#include "pieces.h"
struct Arm{W w;int r,o;}; // r: nodes of the colour of its node next to u, o: the other colour
static Arm arm(const W&w){ ::T t;int last=-1,s=0;for(char c:w){auto par=letterPar(c);vector<int>g;for(int i=0;i<(int)par.size();i++){int col=s;for(int j=i;j>0;j=par[j])col^=1;g.push_back(t.add(col));}
    s^=1;}return{w,t.sz[0],t.sz[1]};}
static W anyWord(int target){return rnd(2)?deepWord(max(target,22)):lobWord(max(target,67));} // rich and >=67: nothing excluded
int main(int argc,char**argv){R.seed(atoi(argv[1]));RNG.seed(atoi(argv[1])*7+1);int trees=atoi(argv[2]);bool control=getenv("CONTROL");
  map<string,long>CNT;int right=0,wrong=0,minN=1<<30,maxN=0,done=0;
  while(done<trees){
    int rule=done%5==4; // 0: F, 1: H
    W x=deepWord(36+rnd(120));if(rule&&rnd(3)==0){x[0]='i';x[1]='d';}while(lnodes(x)<36)x+='d';Arm X=arm(x);
    // tune Y so that o(X)-r(Y) is often small
    int target=rnd(3)?(int)rnd(12)-3:(int)rnd(120)-60;Arm Y{"",0,0};
    for(int t=0;t<4000;t++){Arm c=arm(anyWord(max(22,(int)((X.o-target)*(1.6+rnd(12)/10.))+(int)rnd(9)-4)));if(X.o-c.r==target){Y=c;break;}if(Y.w.empty()&&t>2000)Y=c;}
    if(Y.w.empty())continue;
    W gw=anyWord(22+rnd(90));
    int h0=otherCount(x[0]),gap=X.o-Y.r;bool dg=x[0]=='d'||x[0]=='g';
    vector<string>how;
    if(!rule){
      if(X.r>=Y.o+1)how.push_back("I0");
      if(X.o<=Y.r+2)how.push_back("II2");              // u + two letters, u on place 3
      if(dg&&X.o<=Y.r+1)how.push_back("II1");          // u + one letter, u on place 2
      if(dg&&X.o>=Y.r+3)how.push_back("I1");
      if(how.empty()){CNT["no order applies (X begins i/j or gap = r(Y)+2 with d/g)"]++;continue;}}
    else{ int d=(x[0]=='i'&&x[1]=='d')?3:4;int t=X.o-d;if(t<0||t>Y.r-1)continue;how.push_back(d==3?"H3":"H4");}
    string h=how[rnd(how.size())];
    newTree();int u=addNode();Path PX=hang(X.w,u,-1),PY=hang(Y.w,u,-1),PG=hang(gw,u,-1);colour();
    auto nodesC=[&](const Path&p,int c){auto f=flat(p);return nodesOn(f,c);};
    int cu=COL[u];NEED(nodesC(PX,cu)==X.o&&nodesC(PY,1-cu)==Y.r,"counts");
    Block o,G,U,YB,A;auto far=[&](const Path&p,int q){return pieceNear(p,q);};
    if(h=="I0"){ // blocks G, u, Y, X ; x = u
      G=far(PG,0);G.flip(); /* root on depth 0 */ U.v={{u,0}};YB=far(PY,0); /* root on place 0 = depth of u */
      int beta=nodesC(PY,cu);int place=control?(beta>0?beta-1:beta+1):beta;A=far(PX,place);o=stackBlocks({G,U,YB,A});}
    else if(h=="I1"){ // G, U = u + one letter (u on place 2 = its top), Y, A = X without the letter
      Path head(PX.begin(),PX.begin()+1),rest(PX.begin()+1,PX.end());U=ublock(u,head,2,0);
      G=far(PG,2);G.flip();YB=far(PY,U.depth(u));int beta=nodesC(PY,COL[head[0][0]]);int place=control?0:beta;A=far(rest,place);o=stackBlocks({G,U,YB,A});}
    else{ // order II: G, U, X', Y ; U = u + m letters with u on place d
      int m=h=="II1"?1:2,d=h=="II1"?2:h=="H4"?4:3;
      Path head(PX.begin(),PX.begin()+m),rest(PX.begin()+m,PX.end());W hw=letters(head);int dl=minDl(hw,d);NEED(dl>=0,"no small block");U=ublock(u,head,d,dl);
      if(!rule){G=far(PG,d);G.flip();}                                 // G has its root on depth d
      else{ // R: root on depth d, far end on any place q of its side minus 6
        vector<int>f=flat(PG);int c=nodesOn(f,COL[PG.back()[0]]);int q=rnd(c-5);int a=nodesOn(f,COL[PG[0][0]]);G=piece(PG,a-1-d,q);CNT["H: root offers q"]++;}
      A=far(rest,dl);                                                   // X' has its root on place = depth of x
      int pi=U.depth(u)+nodesC(rest,cu);if(control&&rnd(2))pi-=1;
      NEED(pi==X.o-d||control,"pi");if(pi<0||pi>Y.r-1)continue;YB=far(PY,pi);
      o=stackBlocks({G,U,A,YB});}
    bool ok=isGood(o);done++;ok?right++:wrong++;if(!ok&&!control){fprintf(stderr,"WRONG %s X=%s Y=%s G=%s\n",h.c_str(),x.c_str(),Y.w.c_str(),gw.c_str());return 1;}
    CNT[h]++;CNT[string("first letter ")+x[0]]++;CNT["o(X)-r(Y) = "+(gap<-3?string("<-3"):gap>8?string(">8"):to_string(gap))]++;if(isDeepW(Y.w))CNT["Y deep"]++;else CNT["Y lobster"]++;if(isDeepW(gw))CNT["G deep"]++;else CNT["G lobster"]++;minN=min(minN,NN);maxN=max(maxN,NN);}
  printf("check9 seed %s%s: %d right, %d wrong; nodes %d..%d; pieces lobster %ld, dgij %ld (fallback %ld)\n",argv[1],control?" CONTROL":"",right,wrong,minN,maxN,PIECES[0],PIECES[1],FALLBACK);
  for(auto&c:CNT)printf(" %s: %ld;",c.first.c_str(),c.second);puts("");}
