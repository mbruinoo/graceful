// Coarse test: exact-block numberings of random trees with at most D edges at a node.
// usage: ./search n D C seconds seed
// numbering f: nodes -> 0..n-1 one-to-one; block j = lengths (jC,(j+1)C]; cost = sum (count_j - size_j)^2.
#include <bits/stdc++.h>
using namespace std;
int main(int c,char**v){
  int n=atoi(v[1]),D=atoi(v[2]),C=atoi(v[3]);double T=atof(v[4]);mt19937_64 g(atoi(v[5]));double TEMP=c>6?atof(v[6]):0;
  auto R=[&](int m){return (int)(g()%m);};
  vector<vector<int>>a(n);vector<int>open={0};
  for(int i=1;i<n;i++){int k=R(open.size()),p=open[k];a[p].push_back(i);a[i].push_back(p);
    if((int)a[p].size()>=D){open[k]=open.back();open.pop_back();}open.push_back(i);}
  vector<int>f(n),at(n);iota(f.begin(),f.end(),0);shuffle(f.begin(),f.end(),g);
  for(int i=0;i<n;i++)at[f[i]]=i;
  // optional long end by hand: grow a subtree that takes the lengths n-1, n-2, ... one each, and freeze it
  vector<char>fr(n,0);double top=c>7?atof(v[7]):0;
  if(top>0){vector<int>h(n,-1),used(n,0),grown={0};h[0]=0;used[0]=1;int got=0;
    for(int L=n-1;L>=n-(int)(top*n);L--){int bp=-1,bc=-1,bx=0,bs=-1;
      for(int p:grown){int x=h[p]+L<n&&!used[h[p]+L]?h[p]+L:(h[p]-L>=0&&!used[h[p]-L]?h[p]-L:-1);if(x<0)continue;
        for(int q:a[p])if(h[q]<0){int sc=a[q].size()*1000+R(1000);if(sc>bs){bs=sc;bp=p;bc=q;bx=x;}}}
      if(bp<0)break;h[bc]=bx;used[bx]=1;grown.push_back(bc);got++;}
    int x=0;for(int i=0;i<n;i++)if(h[i]<0){while(used[x])x++;h[i]=x;used[x]=1;}
    f=h;shuffle(grown.begin(),grown.end(),g);for(int i:grown)fr[i]=1;for(int i=0;i<n;i++)at[f[i]]=i;
    // shuffle the numbers of the other nodes
    vector<int>o,num;for(int i=0;i<n;i++)if(!fr[i]){o.push_back(i);num.push_back(f[i]);}
    shuffle(num.begin(),num.end(),g);for(size_t k=0;k<o.size();k++){f[o[k]]=num[k];at[num[k]]=o[k];}
    fprintf(stderr,"grew longest %d lengths\n",got);}
  int B=(n-2)/C+1;vector<int>cnt(B),want(B,C);want[B-1]=n-1-(B-1)*C;
  auto blk=[&](int x,int y){return (abs(x-y)-1)/C;};
  for(int i=0;i<n;i++)for(int j:a[i])if(j>i)cnt[blk(f[i],f[j])]++;
  long long cost=0;for(int j=0;j<B;j++)cost+=1LL*(cnt[j]-want[j])*(cnt[j]-want[j]);
  vector<int>ch,delta(B,0);auto t0=chrono::steady_clock::now();long long it=0;
  auto bump=[&](int b,int d){if(!delta[b])ch.push_back(b);delta[b]+=d;};
  while(cost>0){
    if((++it&4095)==0&&chrono::duration<double>(chrono::steady_clock::now()-t0).count()>T)break;
    int u=R(n),w;
    if(g()&1){ // aim: give u a length in an underfull block
      int j=-1;for(int t=0;t<20;t++){int k=R(B);if(cnt[k]<want[k]){j=k;break;}}
      if(j<0)continue;int L=j*C+1+R(want[j]);int p=a[u][R(a[u].size())];
      int x=(g()&1)?f[p]+L:f[p]-L;if(x<0||x>=n)x=2*f[p]-x;if(x<0||x>=n)continue;w=at[x];
    } else w=R(n);
    if(u==w||fr[u]||fr[w])continue;
    int fu=f[u],fw=f[w];ch.clear();
    for(int y:a[u])if(y!=w){bump(blk(fu,f[y]),-1);bump(blk(fw,f[y]),1);}
    for(int y:a[w])if(y!=u){bump(blk(fw,f[y]),-1);bump(blk(fu,f[y]),1);}
    long long d=0;for(int b:ch){long long e=cnt[b]-want[b];d+=(e+delta[b])*(e+delta[b])-e*e;}
    // ch may hold a block twice if its delta passed through 0
    sort(ch.begin(),ch.end());ch.erase(unique(ch.begin(),ch.end()),ch.end());
    d=0;for(int b:ch){long long e=cnt[b]-want[b];d+=(e+delta[b])*(e+delta[b])-e*e;}
    if(d<=0 || (TEMP>0 && (g()>>11)*0x1.0p-53 < exp(-d/TEMP))){for(int b:ch)cnt[b]+=delta[b];cost+=d;swap(f[u],f[w]);at[f[u]]=u;at[f[w]]=w;}
    for(int b:ch)delta[b]=0;
  }
  // recount from the definition
  vector<int>c2(B,0),seen(n,0);for(int i=0;i<n;i++){seen[f[i]]++;for(int j:a[i])if(j>i)c2[blk(f[i],f[j])]++;}
  int bad=0,mx=0,tot=0;for(int j=0;j<B;j++){bad+=c2[j]!=want[j];mx=max(mx,abs(c2[j]-want[j]));tot+=abs(c2[j]-want[j]);}
  for(int i=0;i<n;i++)assert(seen[i]==1);
  if(getenv("WHERE")){int q[10]={0};for(int j=0;j<B;j++)if(c2[j]!=want[j])q[min(9,j*10/B)]++;printf("wrong by tenth of lengths:");for(int k=0;k<10;k++)printf(" %d",q[k]);puts("");}
  printf("n=%d D=%d C=%d blocks=%d wrong_blocks=%d max_off=%d total_off=%d sec=%.1f\n",n,D,C,B,bad,mx,tot,chrono::duration<double>(chrono::steady_clock::now()-t0).count());
}
