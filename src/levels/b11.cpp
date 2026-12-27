// Centre w without leaves, branches B (b leaves), A (leaf a), Y (leaf y).  All two-level labellings from which y comes off alone, exactly.
// B above: nodes above B are among A,Y,a,y.  ./b11 bmax
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <algorithm>
int main(int c,char**v){ int M=atoi(v[1]); for(int b=1;b<=M;b++){ int m=b+5; long all=0,good=0; char ex[200]=""; for(int B=m-4;B<=m;B++) for(int w=0;w<B;w++) for(int A=w+1;A<=m;A++) if(A!=B) for(int Y=w+1;Y<=m;Y++) if(Y!=B&&Y!=A){ int l1=A-w,l2=Y-w; if(l1==l2) continue; for(int a=0;a<A;a++) if(a!=w&&a!=B&&a!=Y) { int l3=A-a; if(l3==l1||l3==l2) continue; for(int y=0;y<Y;y++) if(y!=w&&y!=B&&y!=A&&y!=a){ int l4=Y-y; if(l4==l1||l4==l2||l4==l3) continue;
   // the b+1 low neighbours of B are all other numbers
   int X[4]={A,Y,a,y}; int up=0; for(int x:X) up+=x>B; if(up!=m-B) continue; bool ok=true; int D[4],k=0; for(int q=B+1;q<=m;q++) D[k++]=q; for(int x:X) if(x<B) D[k++]=B-x; int E[4]={l1,l2,l3,l4}; std::sort(D,D+4); std::sort(E,E+4); if(memcmp(D,E,sizeof D)) continue; all++; int d=l4;
   for(int q=0;q<B&&ok;q++) if(q!=A&&q!=Y&&q!=a&&q!=y){ bool cr=q<y&&B>y; if(cr!=(B-q>d)) ok=false; } auto t=[&](int lo,int hi){ if((lo<y&&hi>y)!=(hi-lo>d)) ok=false; }; t(w,A); t(w,Y); t(a,A); if(ok){ good++; if(!ex[0]) sprintf(ex,"m=%d B=%d w=%d A=%d a=%d Y=%d y=%d",m,B,w,A,a,Y,y); } } } } printf("b=%2d two-level labellings %ld, y comes off alone in %ld  %s\n",b,all,good,ex); } }
