// runs.cpp : two bare legs a, b on q with t slots behind it, throat given up (two.py).  Least number of breaks between zigzag runs over all fillings.
// Along each leg, a step "continues" if it turns round and its length differs from the last one by the same +1 or -1 as before (the second arc of a run fixes the sign).
//   runs M [maxbreaks]      table: rows a, columns t = 0..M-2; '#' = more than maxbreaks
#include <cstdio>
#include <cstdlib>
using namespace std; int M,T,A,B,best; bool us[200],oc[200]; long nd;int P[200],bestP[200];
void go(int leg,int k,int x,int L,int dir,int dl,int c){ // k nodes of this leg placed, at x, last length L, last direction
  if(c>=best||nd>200000000)return; nd++;
  int len=leg?B:A; if(k==len){ if(leg){best=c;for(int i=0;i<=M;i++)bestP[i]=P[i];return;} go(1,0,0,0,0,0,c);return;}
  auto st=[&](int y,int l,int d,int ndl,int nc){ if(y<=T||y>T+M||l<1||l>M||us[l]||oc[y])return; us[l]=oc[y]=1;P[(leg?A:0)+k+1]=y;go(leg,k+1,y,l,d,ndl,nc);us[l]=oc[y]=0;};
  if(k==0){for(int l=M;l>T;l--)st(l,l,1,0,c);return;}
  for(int e=-1;e<=1;e+=2)if(dl==0||dl==e)st(x-dir*(L+e),L+e,-dir,e,c);
  if(c+1<best)for(int l=M;l>=1;l--)for(int d=-1;d<=1;d+=2){ if(d==-dir&&(l==L+dl||(dl==0&&abs(l-L)==1)))continue; st(x+d*l,l,d,0,c+1);} }
int main(int c,char**v){M=atoi(v[1]);int mx=c>2?atoi(v[2]):5;bool show=c>3;int H[20]={0};
 for(A=2;A<=M/2;A++){B=M-A;printf("a=%2d ",A);for(T=0;T<=M-2;T++){int r=mx+1;for(int m=0;m<=mx;m++){best=m+1;nd=0;go(0,0,0,0,0,0,0);if(best<=m){r=best;break;}} H[r>19?19:r]++;
   if(show){printf("\n t=%d breaks %d:",T,r);for(int i=1;i<=M&&r<=mx;i++)printf("%s%d",i==A+1?" | ":" ",bestP[i]-T-1);}else putchar(r>mx?'#':'0'+r);}puts("");}
 printf("M %d: ",M);for(int i=0;i<=mx+1;i++)printf("%d%s:%d ",i,i>mx?"+":"",H[i]);puts("");}
