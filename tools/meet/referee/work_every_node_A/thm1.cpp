// Theorem 1 done literally (tools A and B), with my labeller; every output tested from the definition.
#include "words.h"
static long nA=0,nB=0,fails=0,done=0,cutsTried=0; static int maxBadRun=0;
static bool freeOuter(const Word&piece,bool jointLast,End joint,bool top,Lab&out){ // other end on 1,2 if joint>=5, else 5,6
  int a= joint.val>=5?1:5; for(int o=a;o<=a+1;o++){ End e={o,top}; End A=jointLast?e:joint, B=jointLast?joint:e;
    if(excluded(piece.data(),piece.size(),A,B)) continue; if(solve(piece,A,B,out)) return true; fprintf(stderr,"labeller gave up L=%zu\n",piece.size()); } return false; }
// returns true and l if labelled
static bool theorem1(Word w,int iv,int t,Lab&res,const char**why){
  Tree T=build(w); int L=w.size(); int v=T.spine[iv]; int cR=T.col[v]; int R=T.sz[cR];
  if(2*t>R-1){ Lab l; if(!theorem1(w,iv,R-1-t,l,why)) return false; res=flipLab(T,l); return true; }
  int XR=cntOn(w,T,0,iv,cR), YR=cntOn(w,T,iv+1,L,cR);
  if(YR<XR){ Word rw(w.rbegin(),w.rend()); Lab l; if(!theorem1(rw,L-1-iv,t,l,why)) return false;
    Tree Tr=build(rw); vector<int> off(L+1,0),offr(L+1,0); for(int i=0;i<L;i++){off[i+1]=off[i]+w[i]+1; offr[i+1]=offr[i]+rw[i]+1;}
    res.assign(T.n,0); for(int i=0;i<L;i++) for(int k=0;k<=w[i];k++) res[off[i]+k]=l[offr[L-1-i]+k]; return true; }
  Tree TX=build(sub(w,0,iv)); int XO=cntOn(w,T,0,iv,cR^1); int r=0; for(int i=iv;i<=iv;i++) r=cntOn(w,T,iv,iv+1,cR);
  int delta=r+YR-1-t;
  if(delta<=XO-1){ nA++; Lab lv,lx;
    if(!freeOuter(sub(w,iv,L),false,{t,false},false,lv)){*why="A:V";return false;}
    if(!freeOuter(sub(w,0,iv),true,{delta,false},false,lx)){*why="A:X";return false;}
    res=stackUp(w,T,{{iv,L,lv},{0,iv,lx}}); return true; }
  nB++; int XvO=cntOn(w,T,0,iv+1,cR^1);
  for(int j=iv+2;j<L;j+=2){ int MR=cntOn(w,T,iv+1,j,cR); int c=t-MR; if(c<7||c>22) continue; cutsTried++;
    Word M=sub(w,iv+1,j), Y=sub(w,j,L), Xv=sub(w,0,iv+1);
    for(int d=1;d<=2;d++){ End Ma={c,true},Mb={d,true}; if(excluded(M.data(),M.size(),Ma,Mb)) continue; Lab ly,lm,lx;
      if(!freeOuter(Y,false,{d+XvO,false},false,ly)) continue;
      if(!solve(M,Ma,Mb,lm)){ fprintf(stderr,"labeller gave up M L=%zu c=%d d=%d\n",M.size(),c,d); continue; }
      if(!freeOuter(Xv,true,{c,false},false,lx)){*why="B:Xv";return false;}
      res=stackUp(w,T,{{iv+1,j,lm},{0,iv+1,lx},{j,L,ly}}); return true; } }
  *why="B:nocut"; return false; }
int main(int argc,char**argv){ mt19937 r(atoi(argv[1])); int secs=atoi(argv[2]); int need=atoi(argv[3]); int gap=atoi(argv[4]); /* t from gap */
  time_t T0=time(0); long bad=0; long stiffskip=0;
  while(time(0)-T0<secs){
    int f1=r()%6,f2=r()%6; int sz=r()%4; int m1=need, m2= sz==0?need: sz==1? need+r()%40 : sz==2? 150+r()%200 : 200+r()%250; bool ex= r()%2;
    Word X=side(r,m1,f1,ex&&f1!=1&&f1!=3), Y=side(r,m2,f2,false); if(r()%2) swap(X,Y);
    int vl=r()%4; Word w=joinV(X,{vl},Y); if(!classD(w)) continue; if(stiffSide(X,3)||stiffSide(Y,3)){stiffskip++; continue;}
    int iv=X.size(); Tree T=build(w); int R=T.sz[T.col[T.spine[iv]]]; if(R-1-gap<gap) continue;
    int ts[6]={gap,gap+1,R-1-gap,(R-1)/2,gap+(int)(r()%(R-2*gap)),gap+(int)(r()%(R-2*gap))};
    for(int q=0;q<6;q++){ Lab l; const char*why=""; int t=ts[q]; if(t<gap||t>R-1-gap) continue; done++;
      if(!theorem1(w,iv,t,l,&why)){ if(fails<12){printf("FAIL %s iv=%d t=%d R=%d w=",why,iv,t,R); for(int c:w)printf("%d",c); puts("");fflush(stdout);} fails++; }
      else if(!isAlpha(T,l)||l[T.spine[iv]]!=t){ bad++; if(bad<5) printf("BADLAB iv=%d t=%d\n",iv,t); } } }
  printf("requests %ld toolA %ld toolB %ld failed %ld badlabellings %ld stiff-skipped %ld\n",done,nA,nB,fails,bad,stiffskip); }
