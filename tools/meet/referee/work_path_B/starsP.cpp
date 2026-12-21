// starsP.cpp (referee path_B, job 3): graceful lines with v on slot 0 carrying exactly two stars and spares.
//   ./starsP N Z     N dots, at most Z star leaves in all. Peeling is tested by taking the leaf out and measuring. Also tests steps 1, 3, 4, 5, 6 on every single peel or pair they speak of.
// All slots but 0 are neighbours of v (set X) or star leaves (set Z); the star brackets must have exactly the lengths missing from X.
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef unsigned u;
static int N,u1,u2;static vector<int>z,p;static ll lines=0,one=0,both=0,b6=0;
static bool peel(int y){u L=0;auto put=[&](int i,int j){int d=abs(i-j)-(min(i,j)<y&&y<max(i,j));if(L>>d&1)return false;L|=1u<<d;return true;};
  u Z=0;for(int s:z)Z|=1u<<s;for(int x=1;x<=N;x++)if(!(Z>>x&1)&&!put(0,x))return false;for(size_t i=0;i<z.size();i++)if(z[i]!=y&&!put(z[i],p[i]))return false;return true;}
static void go(size_t i,u left){if(i==z.size()){bool a=false,b=false;for(int x:p)(x==u1?a:b)=true;if(!a||!b)return;lines++;bool s1=false,s2=false;for(size_t k=0;k<z.size();k++)if(peel(z[k]))(p[k]==u1?s1:s2)=true,one++;if(s1&&s2)both++;return;}
  for(int c:{u1,u2}){int d=abs(z[i]-c);if(left>>d&1){p[i]=c;go(i+1,left&~(1u<<d));}}}
int main(int c,char**v){N=atoi(v[1])-1;int mz=atoi(v[2]);for(u1=1;u1<=N;u1++)for(u2=u1+1;u2<=N;u2++){vector<int>r;for(int s=1;s<=N;s++)if(s!=u1&&s!=u2)r.push_back(s);
   function<void(size_t,u)>ch=[&](size_t i,u Z){if(z.size()>=2){p.assign(z.size(),0);go(0,Z);}if((int)z.size()==mz)return;for(size_t k=i;k<r.size();k++){z.push_back(r[k]);ch(k+1,Z|1u<<r[k]);z.pop_back();}};ch(0,0);}
  printf("two stars, %d dots, at most %d star leaves: lines %lld, single peels of star leaves %lld, lines with one of each star %lld\n",N+1,mz,lines,one,both);}
