// Referee A, own brute force for branches (b,1,1).  g++ -O2 -fopenmp -o brute brute.cpp && ./brute 20
// Every graceful labelling: all places for w, B, A, Y, a, y; the leaves of B get the rest. Nothing is assumed about which way up,
// where B is, or the shape of the lengths. "Comes off" is tested literally: delete, close the gap, test graceful again.
#include <bits/stdc++.h>
using namespace std;
int main(int c,char**v){int N=atoi(v[1]);puts("b | graceful | two-level | y off, two-level | some leaf of B off, two-level | bare count: y off, any levels | <=3 levels, a the only wrong node, y off | formula (i) ok | the two-level ones");
 for(int b=1;b<=N;b++){int n=b+6;long G=0,T=0,OK=0,BO=0,AN=0,ONE=0;string ex;
 #pragma omp parallel for reduction(+:G,T,OK,BO,AN,ONE) schedule(dynamic)
 for(int w=0;w<n;w++)for(int B=0;B<n;B++)if(B!=w)for(int A=0;A<n;A++)if(A!=w&&A!=B){int l1=abs(B-w),l2=abs(A-w);if(l1==l2)continue;for(int Y=0;Y<n;Y++)if(Y!=w&&Y!=B&&Y!=A){int l3=abs(Y-w);if(l3==l1||l3==l2)continue;
  for(int a=0;a<n;a++)if(a!=w&&a!=B&&a!=A&&a!=Y){int l4=abs(A-a);if(l4==l1||l4==l2||l4==l3)continue;for(int y=0;y<n;y++)if(y!=w&&y!=B&&y!=A&&y!=Y&&y!=a){int l5=abs(Y-y);if(l5==l1||l5==l2||l5==l3||l5==l4)continue;
   unsigned long s=0;auto add=[&](int d){if(s>>d&1)return false;s|=1ul<<d;return true;};add(l1);add(l2);add(l3);add(l4);add(l5);bool ok=true;for(int q=0;q<n&&ok;q++)if(q!=w&&q!=B&&q!=A&&q!=Y&&q!=a&&q!=y)ok=add(abs(B-q));if(!ok)continue;G++;
   vector<array<int,2>>e={{w,B},{w,A},{w,Y},{A,a},{Y,y}};vector<int>bl;for(int q=0;q<n;q++)if(q!=w&&q!=B&&q!=A&&q!=Y&&q!=a&&q!=y){e.push_back({B,q});bl.push_back(q);}
   vector<char>lo(n,0),hi(n,0);for(auto&x:e){lo[min(x[0],x[1])]=1;hi[max(x[0],x[1])]=1;}int mixed=0;for(int q=0;q<n;q++)mixed+=lo[q]&&hi[q];bool two=!mixed;T+=two;
   auto off=[&](int z){unsigned long t=0;for(auto&x:e){if(x[0]==z||x[1]==z)continue;int p=x[0]-(x[0]>z),r=x[1]-(x[1]>z),d=abs(p-r);if(t>>d&1)return false;t|=1ul<<d;}return true;}; // n-2 distinct lengths in 1..n-2: graceful
   bool o=off(y);AN+=o;if(two&&o){OK++;
    #pragma omp critical
    {char z[99];sprintf(z," w%d A%d a%d B%d Y%d y%d",w,A,a,B,Y,y);ex+=z;}}
   if(two)for(int q:bl)if(off(q)){BO++;break;}
   bool rest=(A>w)==(B>w)&&(Y>w)==(B>w)&&(y<Y)==(w<Y);for(int q:bl)rest&=(q<B)==(w<B);if(o&&rest&&(a>A)==(A>w))ONE++;
  }}}}
 // formula (i)
 vector<array<int,2>>e;int w=b-1,B=b+5,A=b,a=b+3,Y=b+4,y=b+2;e={{w,B},{w,A},{w,Y},{A,a},{Y,y},{B,b+1}};for(int q=0;q<=b-2;q++)e.push_back({B,q});set<int>L,V;for(auto&x:e){L.insert(abs(x[0]-x[1]));V.insert(x[0]);V.insert(x[1]);}bool f=(int)L.size()==n-1&&(int)V.size()==n&&*V.begin()==0&&*V.rbegin()==n-1;set<int>M;for(auto&x:e)if(x[1]!=y)M.insert(abs((x[0]-(x[0]>y))-(x[1]-(x[1]>y))));f&=(int)M.size()==n-2&&*M.rbegin()==n-2;
 printf("%d | %ld | %ld | %ld | %ld | %ld | %ld | %s |%s\n",b,G,T,OK,BO,AN,ONE,f?"yes":"NO",ex.c_str());fflush(stdout);}}
