// leave.cpp LO HI [K=2] [CAP]: lines of spiders with at most K legs at v (K = 2: paths), v on slot 0. From each of the K zigzag lines with r nodes (one leg zigzags, 0 to K-1 further legs are single leaves on the last slots), LO <= r <= HI: every first leaf-or-pair step that does not give a zigzag line again,
// then every further step, exhaustively. Prints r, the largest number of nodes added, lines reached. For r >= 6 only (for r = 3, 4 the growth never stops).
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <set>
#include <algorithm>
using namespace std;typedef vector<int> P;
static int K=2;
static P zig(int R,int leaf){P p(R+leaf,-1);int a=0;bool lo=true;int l=0,h=R-1;for(int k=1;k<R;k++){int b=lo?h--:++l;p[b]=a;a=b;lo=!lo;}for(int i=0;i<leaf;i++)p[R+i]=0;return p;}
static void ups(const P&p,set<P>&S){int m=p.size();vector<int>lo(m),hi(m);P ch(m,0);for(int c=1;c<m;c++){int d=abs(c-p[c]);lo[d]=min(c,p[c]);hi[d]=max(c,p[c]);ch[p[c]]++;}
  auto tip=[&](int x){return x==0?ch[0]<K:ch[x]==0;};vector<char>us;
  auto put=[&](int j,int g,int h){us.assign(m+j+1,0);for(int d=m-1;d;d--){int e=d+(lo[d]<g&&g<=hi[d])+(j==2&&lo[d]<h&&h<=hi[d]);if(us[e])return;us[e]=1;}
    int fr[2],k=0;for(int d=1;d<m+j;d++)if(!us[d])fr[k++]=d;auto nw=[&](int x){return x+(g<=x)+(j==2&&h<=x);};
    P q(m+j,-1);for(int c=1;c<m;c++)q[nw(c)]=nw(p[c]);int n[2]={g,h+1};
    for(int t=0;t<j;t++){vector<int>o[2];for(int i=0;i<j;i++){int l=fr[i^t];for(int s:{n[i]-l,n[i]+l})if(s>=0&&s<m+j&&s!=n[0]&&(j==1||s!=n[1])){int x=s-(s>=g)-(j==2&&s>=h+1);if(tip(x))o[i].push_back(s);}}
      if(j==1)for(int a:o[0]){P z=q;z[n[0]]=a;S.insert(z);}
      else for(int a:o[0])for(int b:o[1])if(a!=b||(a==0&&ch[0]+2<=K)){P z=q;z[n[0]]=a;z[n[1]]=b;S.insert(z);}}};
  for(int g=1;g<=m;g++){put(1,g,0);for(int h=g;h<=m;h++)put(2,g,h);}}
int main(int c,char**v){for(int r=atoi(v[1]);r<=atoi(v[2]);r++){K=c>3?atoi(v[3]):2;static set<P>cur[400];for(auto&x:cur)x.clear();const int CAP=c>4?atoi(v[4]):56;int best=0,n=0;for(int i=0;i<K;i++)cur[0].insert(zig(r-i,i));
    for(int a=0;a<CAP;a++)for(auto&p:cur[a]){if(a){best=max(best,a);n++;}set<P>S;ups(p,S);for(auto&q:S){int m=q.size();if(!a){bool z=false;for(int i=0;i<K;i++)z|=q==zig(m-i,i);if(z)continue;}cur[m-r].insert(q);}}
    printf("%d %d %d\n",r,best,n);fflush(stdout);}}
