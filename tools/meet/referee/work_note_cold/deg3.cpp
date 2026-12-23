// D(v) against B(v), maximum degree 3, deg v <= 2 (note, section 4). ./deg3 n
// Also Prop 7: balance reachable iff no parity property, and "no alpha iff parity property".
#include <bits/stdc++.h>
using namespace std; typedef uint64_t u64; typedef uint32_t u32;
static u64 mixh(u64 x){x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}
static u64 comb(u64*c,int k){if(k>1&&c[0]>c[1])swap(c[0],c[1]);if(k>2){if(c[1]>c[2])swap(c[1],c[2]);if(c[0]>c[1])swap(c[0],c[1]);}u64 h=99;for(int i=0;i<k;i++)h=mixh(h*31+c[i]);return mixh(h+k);}
int N,a,b,deg_[32],nb[32][3],uf[32];int fnd(int x){while(uf[x]!=x)x=uf[x];return x;}
u64 rh(int v,int p){u64 c[3];int k=0;for(int i=0;i<deg_[v];i++)if(nb[v][i]!=p)c[k++]=rh(nb[v][i],v);return comb(c,k);}
unordered_map<u64,u32> D;long long cnt=0;
void rec(int s){if(s==N-1){cnt++;for(int v=0;v<N;v++)if(deg_[v]<3)D[rh(v,-1)]|=1u<<(v<a?v:v-a);return;}
 for(int i=max(0,s-b+1);i<=min(a-1,s);i++){int u=i,w=a+s-i;if(deg_[u]==3||deg_[w]==3)continue;int x=fnd(u),y=fnd(w);if(x==y)continue;uf[x]=y;nb[u][deg_[u]++]=w;nb[w][deg_[w]++]=u;rec(s+1);deg_[u]--;deg_[w]--;uf[x]=x;}}
struct R{u64 h;int n,k,c[2];int f1,f2,f3,g1,g2,g3;};// binary rooted trees: vertices by degree class incl. parent edge (far = root class), counts of degree 1,2,3
vector<R> T;vector<int> st;
typedef bitset<1200> BS; // sums of w*(2p-(f-1)), offset 600
BS cls(int f,int n1,int n2,int skip){ // n1 vertices weight 1, n2 weight 2, positions distinct, skip not used
  static map<array<int,4>,BS> M;array<int,4>k{f,n1,n2,skip};auto it=M.find(k);if(it!=M.end())return it->second;
  vector<vector<BS>>d(n1+1,vector<BS>(n2+1));d[0][0][600]=1;for(int p=0;p<f;p++)if(p!=skip){int x=2*p-(f-1);auto sh=[&](const BS&q,int s){return s>=0?q<<s:q>>-s;};for(int i=n1;i>=0;i--)for(int j=n2;j>=0;j--){if(i)d[i][j]|=sh(d[i-1][j],x);if(j)d[i][j]|=sh(d[i][j-1],2*x);}}
  return M[k]=d[n1][n2];}
bool meet(const BS&x,const BS&y,int add){for(int i=0;i<1200;i++)if(x[i]){int j=1200-i-add;if(j>=0&&j<1200&&y[j])return true;}return false;}
int main(int c,char**v){N=atoi(v[1]);for(a=1;a<N;a++){b=N-a;for(int i=0;i<N;i++)uf[i]=i,deg_[i]=0;rec(0);}
 st.assign(N+1,0);
 auto mk=[&](int n,vector<int>ch){R r;r.n=n;r.k=ch.size();r.f1=r.f2=r.f3=r.g1=r.g2=r.g3=0;u64 h[3];for(int i=0;i<r.k;i++){R&q=T[ch[i]];r.c[i]=ch[i];h[i]=q.h;r.f1+=q.g1;r.f2+=q.g2;r.f3+=q.g3;r.g1+=q.f1;r.g2+=q.f2;r.g3+=q.f3;}r.h=comb(h,r.k);return r;};
 auto planted=[&](R r){if(r.k==0)r.f1++;if(r.k==1)r.f2++;if(r.k==2)r.f3++;return r;};
 long long pairs=0,ends=0,other=0,noB=0,p7bad=0,qbad=0,sub=0;
 for(int n=1;n<=N;n++){st[n]=T.size();vector<R>nw;auto add=[&](vector<int>ch){R r=mk(n,ch);if(n<N){nw.push_back(planted(r));return;}
   pairs++;int dv=r.k;int f=r.f1+r.f2+r.f3+1,g=N-f;u32 d=0;auto it=D.find(r.h);if(it!=D.end())d=it->second;u32 B=0;BS o=cls(g,r.g2,r.g3,-1);
   for(int t=0;t<f;t++)if(meet(cls(f,r.f2,r.f3,t),o,(dv-1)*(2*t-(f-1))))B|=1u<<t;
   if(d&~B)sub++;
   bool bal=meet(cls(f,r.f2+(dv==2),r.f3,-1),o,0);
   int o1=r.f1+(dv==1),e1=r.f2+(dv==2);bool fo=e1==0,fe=o1+r.f3==0,go=r.g2==0,ge=r.g1+r.g3==0;auto tr=[](int x){return (x*(x-1)/2)&1;};
   bool P=(fo&&ge&&tr(f)!=tr(N))||(go&&fe&&tr(g)!=tr(N));
   if(bal==P)p7bad++;if((d==0)!=P)qbad++;
   if(d!=B){u32 E=1u|1u<<(f-1);if(dv==1&&(B&E)&&d==(B&~E))ends++;else other++;}};
  if(n==1){if(N>1)add({});}
  else{for(int i=st[n-1];i<(int)T.size();i++)if(T[i].n==n-1)add({i});
   for(int x=1;2*x<=n-1;x++){int y=n-1-x;for(int i=st[x];i<st[x+1];i++)for(int j=(x==y?i:st[y]);j<st[y+1];j++)add({i,j});}}
  for(auto&r:nw)T.push_back(r);if(n<N)st[n+1]=T.size();}
 printf("n=%d labellings %lld pairs %lld | only the two ends missing at a leaf %lld, other %lld | D not inside B %lld | Prop 7 failures %lld, 'no alpha iff parity' failures %lld\n",N,cnt,pairs,ends,other,sub,p7bad,qbad);}
