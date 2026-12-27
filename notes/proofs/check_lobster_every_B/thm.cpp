// Theorems 1 and 2 of lobster_every_node_B_27dec.md, done literally: the pieces the text names, every size condition and every pair,
// at most two bad cuts among three (left and right), then (build=1) every piece labelled, stacked and the WHOLE tree tested from the definition.
//   thm 1|2 nmin nmax requests seed build [lemmaW.txt]
#include "lib.h"
#define NEED(x) do{if(!(x)){printf("TEXT FAILS line %d: %s\n  word %s letter %d t %d\n",__LINE__,#x,w.c_str(),I,t);return false;}}while(0)
static long built,gaveUp,tools[4],badLeft,badRight,rows[3];
struct Pc{int a,b;int p,q;vector<int>fix;};
// stack the pieces (letters [a,b) of w) in the order given, low to high, and test the whole tree
static int stackUp(const W&w,const vector<Pc>&P,const vector<int>&ord,int v,int t){
  T tree(w);vector<int>st{0};for(char c:w)st.push_back(st.back()+c-'0'+1);vector<int>all(tree.n,-1);int low[2]={0,0};
  for(int i:ord){auto&pc=P[i];W x=w.substr(pc.a,pc.b-pc.a);vector<int>l=pc.fix;if(l.empty()){labCalls=0;bool ok=false;for(int r=0;r<20&&!ok;r++){labCalls=0;ok=label(x,pc.p,pc.q,l);}if(!ok){if(getenv("DBG"))fprintf(stderr,"gave up: %s %d %d (%d nodes)\n",x.c_str(),pc.p,pc.q,nodes(x));return 0;}}
    T tx(x);for(int u=0;u<tx.n;u++)all[st[pc.a]+u]=l[u]+low[(tx.side[u]+pc.a)&1];for(int u=0;u<tx.n;u++)low[(tx.side[u]+pc.a)&1]++;}
  if(!isAlpha(tree,all)||all[v]!=t){printf("BAD LABELLING or v misplaced (%d, wanted %d) %s\n",all[v],t,w.c_str());exit(1);}return 1;}
// outer end of a side piece whose joint (first spine node) is at measure x, by place (byDepth=0) or depth: 1,2 or 5,6
static int freeEnd(const W&piece,int joint,bool byDepth){auto a=sides(piece);int e=(piece.size()-1)&1,A=a[0],B=a[e];int x=byDepth?A-1-joint:joint;
  for(int m:{x>=0&&(joint>=5)?1:5,x>=0&&(joint>=5)?2:6}){int q=byDepth?B-1-m:m;if(promised(piece,joint,q))return q;}return -1;}
static W rev(W s){reverse(s.begin(),s.end());return s;}
static array<int,2> gs(const W&piece,int a){auto s=sides(piece);return (a&1)?array<int,2>{s[1],s[0]}:s;}  // nodes on the two sides of w, piece starting at letter a
static bool thm1(W w,int i,int t,bool build){
  int L=w.size(),I=i;int S=(i&1);int R=sides(w)[S];if(t>(R-1)/2)t=R-1-t;
  auto other=[&](const W&x,int a){return gs(x,a)[1-(I&1)];};auto own=[&](const W&x,int a){return gs(x,a)[I&1];};
  if(own(w.substr(i+1),i+1)<own(w.substr(0,i),0)){w=rev(w);i=L-1-i;I=i;}
  W Xh=w.substr(0,i),Yh=w.substr(i+1),vh=w.substr(i,1),Xv=w.substr(0,i+1),vY=w.substr(i);
  int r=own(vh,i),o=other(vh,i),m=nodes(vh);int v=nodes(Xh);
  int delta=own(vY,i)-1-t;NEED(delta>=0);
  if(delta<=other(Xh,0)-1){ // tool A: v-hat Y below X
    W Xr=rev(Xh);int q1=freeEnd(Xr,delta,false),q2=freeEnd(vY,t,false);NEED(q1>=0&&q2>=0);tools[0]++;
    if(build){Pc a{0,i,q1,delta,{}},b{i,L,t,q2,{}};if(stackUp(w,{a,b},{1,0},v,t))built++;else gaveUp++;}return true;}
  // tool B: M, X v-hat, Y from low to high; M's last spine node on O
  int seen=0;
  for(int k=1;k<(int)Yh.size();k+=2){W M=Yh.substr(0,k);int c=t-own(M,i+1);if(c>m+14)continue;if(c<m+3)break;
    W Y=Yh.substr(k);if(++seen>3)break;
    auto Ms=sides(M);auto Ys=sides(Y);auto Xs=sides(rev(Xv));int XvO=other(Xv,0);
    NEED(nodes(M)>=26&&nodes(Xv)>=26&&nodes(Y)>=26);NEED(c<=Xs[0]-2);NEED(c<=Ms[0]-2);NEED(2+XvO<=Ys[0]-2);
    int q1=freeEnd(rev(Xv),c,false);NEED(q1>=0);
    for(int d=1;d<=2;d++){int q3=freeEnd(Y,d+XvO,false);if(q3<0)continue;int mp=Ms[0]-1-c,mq=Ms[0]-1-d;/* k odd: both ends on one side */if(!promised(M,mp,mq))continue;
      tools[1]++;if(seen>1)badRight++;
      if(build){Pc x{0,i+1,q1,c,{}},mm{i+1,i+1+k,mp,mq,{}},y{i+1+k,L,d+XvO,q3,{}};if(stackUp(w,{x,mm,y},{1,0,2},v,t))built++;else gaveUp++;}return true;}
    NEED(seen<3);} // two bad cuts at most
  printf("tool B: fewer than three cuts, seen %d\n",seen);NEED(false);return false;}
// ---- Theorem 2
struct Win{W B;int off,a,ty,kap,x;vector<int>pl;};static vector<Win>WIN;
static void readW(const char*f){ifstream s(f);string line;while(getline(s,line)){istringstream in(line);Win z;in>>z.B>>z.x>>z.ty>>z.kap>>z.a;int p;while(in>>p)z.pl.push_back(p);T t(z.B);if(!isAlpha(t,z.pl)){puts("bad window");exit(1);}
    int st=0;for(int k=0;k<z.a;k++)st+=z.B[k]-'0'+1;z.off=z.x-st;int c=z.pl[z.x],out=0,e=t.sp[0],g=t.sp.back();for(int u=0;u<t.n;u++)if(t.side[u]==t.side[z.x]&&((u<st&&!z.ty)||u>=st+z.B[z.a]-'0'+1))out++;
    if(c-out!=z.kap||(z.ty?t.sz[t.side[e]]-1-z.pl[e]:z.pl[e])>8||z.pl[g]>8||nodes(z.B)-(z.B[z.a]-'0'+1)>18){puts("window does not meet Lemma W");exit(1);}WIN.push_back(z);}}
static bool thm2(W w,int i,int off,int t,bool build){
  int L=w.size(),I=i;int S=(i+1)&1;/* v off the spine by one step */ if(off==2)S=i&1;int R=sides(w)[S];if(t>(R-1)/2)t=R-1-t;
  auto nR=[&](int a,int b){return a<b?gs(w.substr(a,b-a),a)[S]:0;};auto nO=[&](int a,int b){return a<b?gs(w.substr(a,b-a),a)[1-S]:0;};
  if(nR(i+1,L)<nR(0,i)){w=rev(w);int j=L-1-i;S^=(i&1)^(j&1);i=j;I=i;}
  int XR=nR(0,i),XO=nO(0,i),YR=nR(i+1,L),N1=YR-t;int row=N1<91?2:XO>=N1+223?0:1; // 0=b 1=a 2=G
  int x0=row==0?30:row==1?248:134;int v=0;for(int k=0;k<i;k++)v+=w[k]-'0'+1;v+=off;
  // windows that fit round v
  vector<const Win*>fit;for(auto&z:WIN){if(z.B[z.a]!=w[i]||z.off!=off||z.ty!=(row==2))continue;int a=i-z.a,b=a+z.B.size();if(a<0||b>L||w.compare(a,z.B.size(),z.B))continue;fit.push_back(&z);}
  {set<int>have;for(auto*z:fit)have.insert(z->kap);int k4=-99;for(int k=-7;k<=2&&k4==-99;k++)if(have.count(k)&&have.count(k+1)&&have.count(k+2)&&have.count(k+3))k4=k;NEED(k4!=-99);/* the four consecutive kappa of Lemma W, no others */
    vector<const Win*>f4;for(auto*z:fit)if(z->kap>=k4&&z->kap<k4+4)f4.push_back(z);fit=f4;}
  auto spineSide=[&](int k){return (k&1)==S?0:1;}; // 0: on R
  // five left cuts, one in each group of four values of rho
  vector<int>left;int group=0;for(int j=i-1;j>0&&group<5;j--){if(spineSide(j)!=(row==2))continue;int rho=nR(j,i);if(rho>=x0+8*group+4){NEED(false);}if(rho>=x0+8*group){left.push_back(j);group++;}}
  NEED(group==5);
  struct Choice{Pc x1,x2,bb,m,y;};vector<Choice>good;int lbad=0,rbad=0;set<int>zs;
  for(int j:left){bool fnd=false;
    for(int z=i+1;z<L&&!fnd;z++){if(spineSide(z-1)!=1)continue;int rhoM=nR(i+1,z),rho=nR(j,i);
      for(const Win*B:fit){int a=i-B->a,b=a+B->B.size();if(b>=z||a<=j)continue;if(t!=(row==2?XR-rho+rhoM:rho+rhoM)+B->kap)continue;
        fnd=true;W x1=w.substr(0,j),x2=w.substr(j,a-j),mm=w.substr(b,z-b),yy=w.substr(z);NEED(nodes(x1)>=26&&nodes(x2)>=26&&nodes(mm)>=26&&nodes(yy)>=26);
        T tb(B->B);int e=tb.sp[0],f=tb.sp.back();auto bs=gs(B->B,a);int q=(j&1)==S?0:1,sd=((b-1)&1)==S?0:1; // global side index 0=R
        auto on=[&](int lo,int hi,int s){return s?nO(lo,hi):nR(lo,hi);};auto idx=[&](const array<int,2>&c,int s){return c[s?1-S:S];};
        int al=row==2?tb.sz[tb.side[e]]-1-B->pl[e]:B->pl[e],be=B->pl[f];
        auto X1=sides(rev(x1)),X2=sides(x2),M=sides(mm),Y=sides(yy);int x2l=(x2.size()-1)&1,x1o=(x1.size()-1)&1,ml=(mm.size()-1)&1,yl=(yy.size()-1)&1;
        Choice best;bool okL=false,okR=false;
        // left cut: X2 (first spine node at P), X1 (last spine node)
        int small=row==2?al:al;/* measure that decides P */
        for(int P:{small>=5?1:5,small>=5?2:6}){int x2p,x2q,x1p;
          if(row!=2){x2p=X2[0]-1-P;x2q=X2[x2l]-1-al;x1p=P+idx(bs,q)+(row==0?on(z,L,q):0);NEED(x1p<=X1[0]-2);}
          else{x2p=P;x2q=al;int dep=P+on(b,z,q)+idx(bs,q);NEED(dep<=X1[0]-2);x1p=X1[0]-1-dep;}
          int q1=freeEnd(rev(x1),x1p,row==2);if(q1<0||!promised(x2,x2p,x2q))continue;okL=true;best.x1={0,j,q1,x1p,{}};best.x2={j,a,x2p,x2q,{}};break;}
        // right cut: M (last spine node at depth d), Y
        for(int d:{row==2&&be<=4?5:1,row==2&&be<=4?6:2}){int D1=row==2?be:be+on(j,a,sd);int yp=d+idx(bs,1)+on(j,a,1)+(row==1?on(0,j,1):0);NEED(D1<=M[0]-2&&d<=M[ml]-2);NEED(yp<=Y[0]-2);
          int q2=freeEnd(yy,yp,false);if(q2<0||!promised(mm,M[0]-1-D1,M[ml]-1-d))continue;okR=true;best.m={b,z,M[0]-1-D1,M[ml]-1-d,{}};best.y={z,L,yp,q2,{}};break;}
        best.bb={a,b,0,0,B->pl};
        if(!okL){lbad++;badLeft++;}else{NEED(zs.insert(z).second);if(!okR){rbad++;badRight++;}else good.push_back(best);}
        break;}}
    NEED(fnd);}
  NEED(lbad<=2&&rbad<=2&&!good.empty());
  Choice&c=good[0];tools[2+(row==2)]++;rows[row]++;
  vector<int>ord=row==0?vector<int>{3,1,2,4,0}:row==1?vector<int>{3,1,2,0,4}:vector<int>{0,3,2,1,4};
  if(build){if(stackUp(w,{c.x1,c.x2,c.bb,c.m,c.y},ord,v,t))built++;else gaveUp++;}return true;}
// stiff side: z read outward from v-hat; first h letters and the last left out
static bool stiff(const W&z,int h){int n=z.size();if(n<h+3)return true;bool I=true,II=true;for(int i=h;i<n-1;i++){if(z[i]!='1'&&z[i]!='3')I=false;if(z[i]!='0'&&z[i]!='2')II=false;if(i>h&&z[i]==z[i-1])II=false;}char l=z[n-1],p=z[n-2];return (I&&l=='0')||(II&&((l=='1'&&p=='2')||(l=='0'&&p=='0')));}
int main(int argc,char**argv){
  int which=atoi(argv[1]),n0=atoi(argv[2]),n1=atoi(argv[3]),cnt=atoi(argv[4]),seed=atoi(argv[5]),build=atoi(argv[6]);RNG.seed(seed);if(argc>7)readW(argv[7]);
  int side=which==1?50:920,h=which==1?3:23;int asked=0,fails=0;
  while(asked<cnt){W w=randomWord(n0+RNG()%(n1-n0+1),(int)(RNG()%8)-2);int L=w.size();
    for(int rep=0;rep<8&&asked<cnt;rep++){vector<int>ok;int s=0,n=nodes(w);for(int j=0;j<L;j++){int l=w[j]-'0'+1;if(s>=side&&n-s-l>=side)ok.push_back(j);s+=l;}if(ok.empty())break;
      int i=RNG()%3==0?ok[0]:RNG()%3==0?ok.back():ok[RNG()%ok.size()];int off=0;if(which==2){int l=w[i]-'0';if(!l)continue;off=1+RNG()%min(l,2);}
      if(stiff(rev(w.substr(0,i)),h)||stiff(w.substr(i+1),h))continue;int S=(off==1)?(i+1)&1:i&1;int R=sides(w)[S];int lt=w[i]-'0';int far=which==1?3*(1+(lt==2)+2*(lt==3)+(lt>0))+47:1455;/* 3|v-hat|+47 */if(R<2*far+1)continue;
      int t=RNG()%3==0?far+RNG()%3:RNG()%3==0?(R-1)/2-RNG()%3:far+RNG()%(R-2*far);t=min(t,R-1-far);if(RNG()%4==0)t=R-1-t;
      asked++;int before=built;bool r=which==1?thm1(w,i,t,build):thm2(w,i,off,t,build);(void)before;if(!r&&++fails>5){puts("too many failures");return 1;}}}
  printf("Theorem %d: asked %d, text failed %d | tool A %ld, tool B %ld, rows b %ld, a %ld, G %ld | bad cuts met: %ld | whole labellings built and right %ld, builder gave up %ld\n",which,asked,fails,tools[0],tools[1],rows[0],rows[1],rows[2],badLeft+badRight,built,gaveUp);return fails>0;}
