// all class-D pieces to L letters: is an excluded pair possible for an untied piece? (Rule 1, Rule 2, Rule 3)
#include "lob.h"
int w[64];
bool isKind(const int*w,int lo,int hi,int k){ // letters lo..hi-1
  if(k==1){for(int i=lo;i<hi;i++) if(w[i]!=1&&w[i]!=3) return false; return true;}
  for(int i=lo;i<hi;i++){ if(w[i]!=0&&w[i]!=2) return false; if(i>lo&&w[i]==w[i-1]) return false;} return true; }
int main(int argc,char**argv){ int Lmax=atoi(argv[1]); long bad1=0,bad2=0,bad3=0,npairs=0,nex=0;
 for(int L=7;L<=Lmax;L++){ function<void(int)> rec=[&](int i){
   if(i==L){
     // joint = first end (0 place, 0 depth, 5, 6); far = last end at 3 or 4, place and depth
     End J[6]={{0,false},{0,true},{5,false},{6,false},{5,true},{6,true}};
     for(int j=0;j<6;j++){ int k0=(J[j].val==0)?3:1; {Tree t=build(vector<int>(w,w+L)); if(J[j].val>0&&J[j].val>=t.sz[0]-1) continue; int sf=t.sz[t.col[t.spine[L-1]]]; if(4>=sf-1) continue;}
       int lo=k0, hi=L-1; bool k1=isKind(w,lo,hi,1), k2=isKind(w,lo,hi,2); bool tied=k1||k2;
       for(int top=0;top<2;top++){ bool e[2]; for(int q=0;q<2;q++){ e[q]=excluded(w,L,J[j],{3+q,(bool)top}); npairs++; nex+=e[q]; }
         if(!tied){ if(e[0]||e[1]) bad1++; continue; }
         // Rule 2 table
         int last=w[L-1], prevl=w[L-2]; int verdict; // 0 turns,1 stiff,2 free
         if(k1&&!k2) verdict=(last==1||last==3)?0:(last==0?1:2);
         else if(k2&&!k1){ if(prevl==2) verdict= last==0?0:(last==1?1:2); else verdict= last==2?0:(last==0?1:2);} else verdict=-1;
         if(verdict==0 && e[0]&&e[1]) bad2++;
         if(verdict==1 && e[0]!=e[1]) bad2++;
         if(verdict==2 && (e[0]||e[1])) bad2++;
         // Rule 3: kind I, stiff both ends, no extreme
         if(k1&&!k2&&J[j].val>0&&w[0]==0&&w[L-1]==0&&(e[0]||e[1])) bad3++;
       } }
     return; }
   for(int c=0;c<4;c++){ if(c==0&&i>=2&&w[i-1]==0&&w[i-2]==0) continue; w[i]=c; rec(i+1);} };
   rec(0); printf("L=%d pairs=%ld excluded=%ld rule1bad=%ld rule2bad=%ld rule3bad=%ld\n",L,npairs,nex,bad1,bad2,bad3); fflush(stdout); } }
