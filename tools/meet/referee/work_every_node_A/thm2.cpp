// Theorem 2 done literally (windows B from my own search, rows a, b, G); whole labelling tested.
#include "lemw.h"
static long rows[3],fails=0,done=0,badl=0,attempts=0;
static bool freeOuter(const Word&piece,bool jointLast,End joint,bool top,Lab&out){
  int a= joint.val>=5?1:5; for(int o=a;o<=a+1;o++){ End e={o,top}; End A=jointLast?e:joint, B=jointLast?joint:e;
    if(excluded(piece.data(),piece.size(),A,B)) continue; if(solve(piece,A,B,out)) return true; fprintf(stderr,"gave up (outer)\n"); } return false; }
static bool pairSolve(const Word&w,End a,End b,Lab&out){ if(excluded(w.data(),w.size(),a,b)) return false; if(solve(w,a,b,out)) return true; fprintf(stderr,"gave up n=%d\n",nodesOf(w)); return false; }
// vpos: node of letter iv (0 = spine node)
static bool theorem2(const Word&w,int iv,int vpos,int t,Lab&res,int forceRow=-1){
  Tree T=build(w); int L=w.size(); vector<int> off(L+1,0); for(int i=0;i<L;i++) off[i+1]=off[i]+w[i]+1;
  int v=off[iv]+vpos; int cR=T.col[v]; int R=T.sz[cR];
  if(2*t>R-1){ Lab l; if(!theorem2(w,iv,vpos,R-1-t,l)) return false; res=flipLab(T,l); return true; }
  vector<int> pre(T.n+1,0); for(int i=0;i<T.n;i++) pre[i+1]=pre[i]+(T.col[i]==cR);
  auto onR=[&](int i,int j){ return pre[off[j]]-pre[off[i]]; };
  auto onC=[&](int i,int j,int c){ int m=off[j]-off[i]; int r=onR(i,j); return c==cR?r:m-r; };
  int XR=onR(0,iv), YR=onR(iv+1,L), XO=onC(0,iv,cR^1);
  if(YR<XR){ Word rw(w.rbegin(),w.rend()); Lab l; if(!theorem2(rw,L-1-iv,vpos,t,l)) return false;
    vector<int> offr(L+1,0); for(int i=0;i<L;i++) offr[i+1]=offr[i]+rw[i]+1; res.assign(T.n,0); for(int i=0;i<L;i++) for(int k=0;k<=w[i];k++) res[off[i]+k]=l[offr[L-1-i]+k]; return true; }
  int N1=YR-t; int row= N1<157?2 : (XO>=N1+271?0:1); // 0=b, 1=a, 2=G
  int lo= row==2?200: row==0?30:296, hi=lo+51; int type= row==2?1:0;
  Word Lft,Rgt; for(int i=iv-1;i>=0&&(int)Lft.size()<20;i--) Lft.push_back(w[i]); for(int i=iv+1;i<L&&(int)Rgt.size()<20;i++) Rgt.push_back(w[i]);
  BW B[4]; int k0; if(!fourKappa(Lft,w[iv],Rgt,vpos,type,B,k0)){ fprintf(stderr,"no window\n"); return false; }
  // parity of the cuts, by the colour of the spine node (spine node i has colour i&1)
  int leftCol= row==2? cR^1 : cR; // X2's first (outermost) spine node
  for(int q=0;q<4;q++){ BW&b=B[q]; int kap=k0+q; int bs=iv-b.l, be=iv+b.r+1;
    Word Bw=sub(w,bs,be); Tree tb=build(Bw); int colSwap=bs&1; auto Bon=[&](int c){ return tb.sz[c^colSwap]; };
    int s_last=(be-1)&1; // colour of B's last spine node
    for(int s=bs-7;s>=1;s--){ if((s&1)!=leftCol) continue; int rx=onR(s,iv); if(rx<lo) continue; if(rx>hi) break;
      long rm= row==2? (long)t-XR+rx-kap : (long)t-rx-kap;
      for(int m=be+7;m<=L-7;m++){ if(((m-1)&1)!=(cR^1)) continue; int r=onR(iv+1,m); if(r>rm) break; if(r!=rm) continue; attempts++;
        Word X2=sub(w,s,bs), X1=sub(w,0,s), M=sub(w,be,m), Y=sub(w,m,L);
        int q2=s&1;   // colour of X2's first
        for(int eps=0;eps<2;eps++){
          int al=b.alpha, beta=b.beta; int P= (al<=4?5:1)+eps;
          End X2first={P, row!=2}, X2last={al,row!=2};
          Lab l2,l1,lm,ly;
          if(excluded(X2.data(),X2.size(),X2first,X2last)) continue;
          // X1's last
          int jv; bool top1; if(row==0){ jv=P+Bon(q2)+onC(m,L,q2); top1=false; } else if(row==1){ jv=P+Bon(q2); top1=false; } else { jv=P+onC(be,m,q2)+Bon(q2); top1=true; }
          // M
          int s2=onC(s,bs,s_last); // nodes of X2 on the colour of B's last spine node
          int mf= row==2? beta : beta+s2; int depsBase= (row==2 && beta<=4)?5:1;
          // Y's first
          bool mok=false; int dm=0; for(int d=depsBase;d<=depsBase+1;d++){
            End Ma={mf,true}, Mb={d,true}; if(excluded(M.data(),M.size(),Ma,Mb)) continue;
            int oc=cR^1; int u= Bon(oc)+onC(s,bs,oc) + (row==1? onC(0,s,oc):0); End Yf={d+u,false};
            if(!freeOuter(Y,false,Yf,false,ly)) continue;
            if(!pairSolve(M,Ma,Mb,lm)) continue; mok=true; dm=d; break; }
          if(!mok) continue;
          if(!freeOuter(X1,true,{jv,top1},top1,l1)) continue;
          if(!pairSolve(X2,X2first,X2last,l2)) continue;
          Piece pM={be,m,lm},p2={s,bs,l2},pB={bs,be,b.lab},pY={m,L,ly},p1={0,s,l1};
          if(row==0) res=stackUp(w,T,{pM,p2,pB,pY,p1}); else if(row==1) res=stackUp(w,T,{pM,p2,pB,p1,pY}); else res=stackUp(w,T,{p1,pM,pB,p2,pY});
          rows[row]++; (void)dm; return true; } } } }
  return false; }
int main(int argc,char**argv){ mt19937 r(atoi(argv[1])); int secs=atoi(argv[2]); time_t T0=time(0); long words=0;
  while(time(0)-T0<secs){
    int want=r()%3;  int f1=r()%6,f2=r()%6; int big=6000+r()%600;
    int m1,m2; if(want==2){ m1=3700+r()%200; m2=m1+r()%100; } else if(want==1){ m1=1200+r()%(r()%2?1:200); m2=big; } else { m1=1500+r()%2500; m2=big+r()%500; }
    Word X=side(r,m1,f1,(r()%2)&&f1!=1&&f1!=3), Y=side(r,m2,f2,false); if(r()%2) swap(X,Y);
    int vl= argc>3? atoi(argv[3]) : 1+r()%3; int vpos= vl==1?1: vl==2? 1+r()%2 : 1+r()%3; Word w=joinV(X,{vl},Y); if(!classD(w)) continue; if(stiffSide(X,23)||stiffSide(Y,23)) continue;
    int iv=X.size(); Tree T=build(w); int off=0; for(int i=0;i<iv;i++) off+=w[i]+1; int cR=T.col[off+vpos]; int R=T.sz[cR]; if(R<3601) continue; words++;
    int XR=cntOn(w,T,0,iv,cR), YR=cntOn(w,T,iv+1,w.size(),cR); int bigR=max(XR,YR);
    vector<int> ts={1800,R-1-1800,(R-1)/2}; for(int n1: {155,156,157,158}) ts.push_back(bigR-n1); ts.push_back(1800+r()%(R-3600)); ts.push_back(1800+r()%(R-3600)); ts.push_back(1801);
    for(int t:ts){ if(t<1800||t>R-1-1800||time(0)-T0>=secs) continue; Lab l; done++;
      if(!theorem2(w,iv,vpos,t,l)){ fails++; if(fails<8){ printf("FAIL iv=%d vpos=%d t=%d R=%d w=",iv,vpos,t,R); for(int c:w)printf("%d",c); puts(""); } }
      else if(!isAlpha(T,l)||l[off+vpos]!=t){ badl++; if(badl<5) printf("BAD labelling iv=%d t=%d\n",iv,t); }
      fflush(stdout); } }
  printf("words %ld requests %ld rows b %ld a %ld G %ld failed %ld badlabellings %ld cut-attempts %ld\n",words,done,rows[0],rows[1],rows[2],fails,badl,attempts); }
