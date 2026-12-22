// All graceful lines of all trees on n nodes with v (slot 0) of largest degree. A nest of size m: the lengths 1..m-1 lie on m consecutive slots
// (they then form a branch C), length m joins C to the rest, every other bracket passes over all of C. Depth t = distance of the root of C from
// the edge of C away from the joining bracket's other end.  For each rooted tree: largest nest, and whether some leaf of a nest of size >= 2
// comes off alone (the smaller tree then has a line with the nest C - y).   usage: nest n [SHOW]
#include <bits/stdc++.h>
#include <omp.h>
using namespace std;struct I{int mx=0,mt=0,gr=0,gt=0;long ln=0;};int n,N;
int main(int c,char**v){n=atoi(v[1]);int show=c>2?atoi(v[2]):0;N=n-1;vector<unordered_map<string,I>>M(omp_get_max_threads());
 vector<array<int,2>>jb;for(int a=0;a<=1;a++)for(int b=0;b<=2;b++)jb.push_back({a,b});
 #pragma omp parallel for schedule(dynamic,1)
 for(size_t z=0;z<jb.size();z++){auto&mp=M[omp_get_thread_num()];int p[20];int uf[21][20];
  function<void(int)>leaf=[&](int){vector<int>g[20];for(int l=1;l<=N;l++)g[p[l]].push_back(p[l]+l),g[p[l]+l].push_back(p[l]);size_t D=g[0].size();for(int i=1;i<n;i++)if(g[i].size()>D)return;
    int mx=0,mt=0,gr=0,gt=0;int lo=99,hi=-1;for(int m=2;m<=N;m++){lo=min(lo,p[m-1]);hi=max(hi,p[m-1]+m-1);if(lo==0)break;if(hi-lo+1!=m)continue;int a=p[m],b=a+m;bool ia=a>=lo&&a<=hi,ib=b>=lo&&b<=hi;if(ia==ib)continue;bool ok=true;for(int l=m+1;l<=N&&ok;l++)ok=p[l]<lo&&p[l]+l>hi;if(!ok)continue;
      int r=ia?a:b,t=ia?r-lo:hi-r;if(m>mx)mx=m;mt=max(mt,t);
      for(int y=lo;y<=hi&&!(gr&&gt);y++)if(y!=r&&g[y].size()==1){int d=abs(g[y][0]-y);bool k=true;for(int l=1;l<=N&&k;l++)if(l!=d){bool cr=p[l]<y&&y<p[l]+l;k=(l>d)==cr;}if(k){gr=1;if(t)gt=1;}}}
    function<string(int,int)>cn=[&](int u,int q){vector<string>s;for(int w:g[u])if(w!=q)s.push_back(cn(w,u));sort(s.begin(),s.end());string o="(";for(auto&x:s)o+=x;return o+")";};
    I&e=mp[cn(0,-1)];e.ln++;e.mx=max(e.mx,mx);e.mt=max(e.mt,mt);e.gr|=gr;e.gt|=gt;};
  function<void(int)>rec=[&](int l){if(l==0){leaf(0);return;}for(int i=0;i+l<=N;i++){int a=uf[l+1][i],b=uf[l+1][i+l];if(a==b)continue;p[l]=i;for(int k=0;k<n;k++)uf[l][k]=uf[l+1][k]==b?a:uf[l+1][k];rec(l-1);}};
  // fix lengths N (only one place), N-1 (two places), N-2 (three places)
  for(int k=0;k<n;k++)uf[N+1][k]=k;p[N]=0;for(int k=0;k<n;k++)uf[N][k]=k==N?0:k;bool ok=true;int pl[2]={jb[z][0],jb[z][1]};for(int q=0;q<2;q++){int l=N-1-q,i=pl[q];int a=uf[l+1][i],b=uf[l+1][i+l];if(a==b){ok=false;break;}p[l]=i;for(int k=0;k<n;k++)uf[l][k]=uf[l+1][k]==b?a:uf[l+1][k];}if(ok)rec(N-3);}
 unordered_map<string,I>A;for(auto&m:M)for(auto&e:m){I&x=A[e.first];x.ln+=e.second.ln;x.mx=max(x.mx,e.second.mx);x.mt=max(x.mt,e.second.mt);x.gr|=e.second.gr;x.gt|=e.second.gt;}
 long non=0,nog=0,not1=0,big=0;double sm=0;for(auto&e:A){non+=e.second.mx<2;nog+=!e.second.gr;not1+=!e.second.gt;sm+=e.second.mx;big+=2*e.second.mx>=n;if(show&&!e.second.gr)printf("   no leaf comes off inside a nest: %s lines %ld largest nest %d\n",e.first.c_str(),e.second.ln,e.second.mx);}
 printf("n=%d rooted trees with a line %zu | no nest of size >=2: %ld | no leaf comes off inside a nest: %ld | none with depth >=1: %ld | nest holds half the nodes: %ld | mean largest nest %.2f\n",n,A.size(),non,nog,not1,big,sm/A.size());}
