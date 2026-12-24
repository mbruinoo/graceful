#include "fastcut.h"
// Lemma 2 for ALL sizes, as a finite check. Conditions U1-U5 for cuts near the balance point depend only on: letters in a window, end letters,
// number of 0s left and right of the window (capped at K), the balance, and where v is. All such patterns are built as real words.
int main(int c_,char**a){ int part=atoi(a[1]),parts=atoi(a[2]),K=13,W=16; 
 if(part==0){ // fast == slow
  long cmp=0; for(int n=16;n<=26;n++)for(auto&w:words(n)){Ctx C;C.set(w);int L=w.size();for(int s=0;s<L;s++)for(int lf=0;lf<=(w[s]=='1');lf++)for(int c=4;c<=L-4;c++){cmp++;if(C.usable(s,lf,c)!=usable_slow(w,s,lf,c,false)){printf("DIFF %s s%d lf%d c%d\n",w.c_str(),s,lf,c);return 1;}}}
  printf("fast and literal cut test agree on %ld cases\n",cmp);}
 long nw=0,np=0,bad=0,id=0;
 for(int par=0;par<2;par++)for(int e1=0;e1<2;e1++)for(int e2=0;e2<2;e2++)for(int parL=0;parL<2;parL++)
 for(int zl=0;zl<=K;zl++)for(int zr=0;zr<=K;zr++){ if(id++%parts!=part)continue;
  for(int R=0;R<2;R++) // R=0: v on side E, balance 2c-L ; R=1: v on O, balance g(c)=O_x-O_y
  for(int pl=0;pl<2;pl++)for(int pr=0;pr<2;pr++){
   int M=3*K+20+par; // left outside length; E = odd 0-based indices
   for(int bits=0;bits<(1<<(W/2));bits++){
    // choose right outside length so that the balance point is in the middle of the window
    int zw=0,k=0; string win(W,'1'); for(int i=0;i<W;i++)if((M+i)&1){if(bits>>k&1)win[i]='0',zw++;k++;}
    string left(M,'1'); if(!e1)left[0]='0'; {int r=zl; if(pl==0){for(int i=1;i<M&&r;i+=2)left[i]='0',r--;}else for(int i=(M-1)&1?M-1:M-2;i>=1&&r;i-=2)left[i]='0',r--; if(r)abort();}
    for(int shift=0;shift<1;shift++){
     long nw0=nw; // Mr with parity parL
     for(int Mr=2*K+6;Mr<=4*K+40;Mr++){ if((Mr&1)!=parL)continue; int L=M+W+Mr; string right(Mr,'1'); if(!e2)right[Mr-1]='0'; int r=zr; auto isE=[&](int j){return (M+W+j)&1;};
       if(pr==0){for(int j=Mr-2;j>=0&&r;j--)if(isE(j))right[j]='0',r--;}else for(int j=0;j<=Mr-2&&r;j++)if(isE(j))right[j]='0',r--; if(r)continue;
       string w=left+win+right; Ctx C;C.set(w); 
       const int*Q=R?C.pe:C.po; /* E = odd indices */ int c0=0; while(2*Q[c0+1]<=Q[L])c0++; // largest c with side-R count of x <= that of y
       if(c0<M+7||c0>M+8)continue; 
       nw++; string rv(w.rbegin(),w.rend()); Ctx D;D.set(rv);
       for(int s=0;s<L;s++)for(int lf=0;lf<=(w[s]=='1');lf++){ int side=((s&1)^lf); if((side==1)!=(R==0))continue; np++;
         bool ok=false; for(int c=max(M+1,c0-8);c<=min(M+W-1,c0+8)&&!ok;c++){
            int g=2*Q[c]-Q[L]; if(R==0? abs(2*c-L)>8 : abs(g)>6)continue;
            ok=C.usable(s,lf,c)||D.usable(L-1-s,lf,L-c);}
         if(!ok){bad++; if(bad<=5)printf("NO CUT %s s%d lf%d R%d\n",w.c_str(),s,lf,R);} } }
     if(nw==nw0){puts("PATTERN WITHOUT A WORD");return 1;}
    }}}}
 printf("part %d/%d words %ld pairs %ld without a cut %ld\n",part,parts,nw,np,bad);}
