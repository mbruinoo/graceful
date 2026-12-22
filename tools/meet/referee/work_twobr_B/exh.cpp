// Referee twobr_B. exh n [shard of] : every graceful line of a tree on slots 0..n-1, node v on slot 0. Everything is tested from the
// definition (edge lists, breadth-first search), not from the recipe's own reasoning.
//  A  the two-bracket recipe: result is a spanning tree, lengths 1..N once each, deg(0) goes up, no child of 0 is lost,
//     at most two brackets differ, m-mu >= 0 and outside C, a's bracket not inside C.
//  B  how often the recipe moves one bracket (B1), how often SOME one-bracket jump raises deg(0) (B2).
//  C  largest gain in deg(0), longest chain to the star, against N - deg(0).
//  D  trades inside one loop (a goes onto v, the node before it takes a's old length, either side): loops without one,
//     loops with no trade of any two nodes at all, lines without any.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <map>
#include <algorithm>
using namespace std;
typedef vector<int> V;            // V[len] = left slot of the bracket of that length
int n; long lines=0,badA=0,one=0,oneany=0,stars=0,nonstar=0,loops=0,noHome=0,noTrade=0,lineNoHome=0,tight=0,maxchain=0,fails1=0; int shown=0; int shard=0,of=1; long cnt=0;
bool parents(const V&L,int*p,int*deg){ // BFS from 0; false if not a spanning tree
  vector<vector<int>> A(n); for(int d=1;d<n;d++){int x=L[d],y=x+d; if(x<0||y>=n)return false; A[x].push_back(y);A[y].push_back(x);}
  for(int i=0;i<n;i++)p[i]=-2; vector<int>q{0};p[0]=-1; for(size_t i=0;i<q.size();i++)for(int y:A[q[i]])if(p[y]==-2){p[y]=q[i];q.push_back(y);}
  *deg=A[0].size(); return (int)q.size()==n; }
bool under(const int*p,int c,int top){ while(c>0){if(c==top)return true;c=p[c];}return false; }
int recipe(const V&L,const int*p,V&M){ // returns brackets moved
  int pi[40],inv[40]; for(int c=1;c<n;c++){pi[c]=abs(c-p[c]);inv[pi[c]]=c;}
  int mu=1; while(mu<n&&p[mu]==0)mu++; if(mu==n){M=L;return 0;}
  int a=inv[mu],x=inv[a]; M=L; M[a]=0; if(under(p,a,x))return 1;
  int m=1; while(!under(p,m,x))m++; if(m-mu<0||under(p,m-mu,x)||under(p,p[a],x))badA++; M[mu]=m-mu; return 2; }
void test(const V&L){
  int p[40],d,q[40],e; if(!parents(L,p,&d)){puts("enumerator broken");exit(1);} lines++;
  if(d==n-1){stars++;return;} nonstar++;
  V M; int k=recipe(L,p,M); int diff=0; for(int i=1;i<n;i++)diff+=M[i]!=L[i];
  bool g=parents(M,q,&e); bool keep=g; if(g)for(int c=1;c<n;c++)if(p[c]==0&&q[c]!=0)keep=false;
  if(!g||!keep||e<=d||diff>2||diff<1)badA++;
  one+=(diff==1);
  bool any=false; for(int i=1;i<n&&!any;i++)if(L[i]!=0){V T=L;T[i]=0;int r[40],f;if(parents(T,r,&f))any=true;} oneany+=any;
  if(!any&&shown<1){shown++;printf("  no single jump raises deg(0):");for(int i=n-1;i;i--)printf(" %d-%d",L[i],L[i]+i);puts("");}
  if(n<=11){V X=L;int c=0,ee=d,r[40];while(ee<n-1){V Y;parents(X,r,&ee);if(ee==n-1)break;recipe(X,r,Y);X=Y;c++;} if(c>n-1-d)badA++; if(c==n-1-d)tight++; if(c>maxchain)maxchain=c;}
  int pi[40]; for(int c=1;c<n;c++)pi[c]=abs(c-p[c]); vector<char>s(n,0); bool lineHome=false,lineHas=false; static int sh=0;
  for(int c=1;c<n;c++)if(!s[c]){V z;int x=c;do{s[x]=1;z.push_back(x);x=pi[x];}while(x!=c); if(z.size()<2)continue; lineHas=true;loops++; int K=z.size(); bool H=false,Tr=false;
    for(int i=0;i<K&&!H;i++)for(int j=0;j<K&&!H;j++)if(i!=j)for(int s1=0;s1<2&&!H;s1++)for(int s2=0;s2<2&&!H;s2++){int A=z[i],B=z[j];int la=pi[B],lb=pi[A];int l1=s1?A:A-la,l2=s2?B:B-lb;if(l1<0||l2<0||l1+la>=n||l2+lb>=n)continue;V T=L;T[la]=l1;T[lb]=l2;int r[40],f;if(!parents(T,r,&f)||r[A]!=(s1?A+la:A-la)||r[B]!=(s2?B+lb:B-lb))continue;Tr=true;if(r[A]==0&&la==A&&pi[B]==A)H=true;}
    noHome+=!H;noTrade+=!Tr;lineHome|=H; if(!Tr&&sh<2){sh++;printf("  loop with no trade:");for(int y:z)printf(" %d",y);printf(" | parents");for(int i=1;i<n;i++)printf(" %d",p[i]);puts("");}}
  if(lineHas&&!lineHome)lineNoHome++;
}
void rec(int d,V&L,V&comp){ if(d==n-6&&of>1&&cnt++%of!=shard)return; if(!d){test(L);return;} for(int x=0;x+d<n;x++){int a=comp[x],b=comp[x+d];if(a==b)continue;V c2=comp;for(int&t:c2)if(t==b)t=a;L[d]=x;rec(d-1,L,c2);} }
int main(int c,char**v){n=atoi(v[1]);if(c>3){shard=atoi(v[2]);of=atoi(v[3]);}V L(n,0),comp(n);for(int i=0;i<n;i++)comp[i]=i;rec(n-1,L,comp);
 printf("n %d lines %ld bad %ld | recipe used one bracket %ld (non-star lines %ld), some single jump raises deg(0) %ld, none %ld | longest chain %ld, chain = N-deg on %ld lines | loops>=2 %ld, no home trade %ld, no trade %ld, lines without home trade %ld\n",n,lines,badA,one,nonstar,oneany,nonstar-oneany,maxchain,tight,loops,noHome,noTrade,lineNoHome);}
