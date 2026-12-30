// signed count of labellings mod n: nodes get all of Z_n (root 0), lengths upper-lower are all of 1..n-1.
// Each counts sign(order of node numbers)*sign(order of lengths). First child of the root is fixed at 1 (n prime: units), or not (free=1).
// input: parent arrays, one tree per line "p1 p2 ... p_{n-1}" (parent index < own index). usage: signed n free sums
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <string>
#include <iostream>
#include <sstream>
using namespace std;
int n,fr,sums; int par[40],col[40]; long long S,C;
void rec(int i,unsigned un,unsigned ul,int sg,const int*val0){
  static int val[40];
  if(i==n){S+=sg;C++;return;}
  int lo=1,hi=n-1; if(i==1&&!fr)hi=1;
  for(int x=lo;x<=hi;x++){ if(un>>x&1)continue;
    int p=val[par[i]]; int l= sums? (x+p)%n : (col[i]? (x-p+n)%n:(p-x+n)%n);
    if(!sums&&l==0)continue; if(ul>>l&1)continue;
    int s=sg; if(__builtin_parity(un>>x))s=-s; if(__builtin_parity(ul>>l))s=-s;
    val[i]=x; rec(i+1,un|1u<<x,ul|1u<<l,s,val);}
}
int main(int c,char**v){n=atoi(v[1]);fr=c>2?atoi(v[2]):0;sums=c>3?atoi(v[3]):0;string s;long long tr=0,zero=0,zmod=0;
 while(getline(cin,s)){stringstream q(s);par[0]=-1;col[0]=0;bool ok=true;for(int i=1;i<n;i++){if(!(q>>par[i])){ok=false;break;}col[i]=!col[par[i]];}if(!ok)continue;
  S=C=0;rec(1,1,0,1,nullptr);tr++;if(S==0)zero++;if(S%n==0){zmod++;if(zmod<=8)printf("  0 mod n: %s  signed %lld of %lld\n",s.c_str(),S,C);}
  if(tr<=4||n<=7)printf("%s : signed %lld of %lld, mod n %lld\n",s.c_str(),S,C,((S%n)+n)%n);}
 printf("n=%d trees %lld signed=0: %lld, =0 mod n: %lld\n",n,tr,zero,zmod);}
