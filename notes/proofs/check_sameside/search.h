// search with fewest options first: places of nodes, lowest and highest missing sum, free places
struct Mrv{W w;int n,m;int id[64],sd[64],sz[2];int nb[64][3],dg[64];int ex[64],ey[64];bool spine[64]; int pos[128]; // m nodes compact
  U D0[64];int pl[64];U fre[2],Ms;long nodes,lim;mt19937 rng;bool found;
  void init(const W&x){w=x;n=w.n;m=0;for(int v=0;v<2*w.L;v++)if(w.isnode(v)){pos[v]=m;id[m]=v;sd[m]=w.side(v);dg[m]=0;m++;}
    int e=0;auto add=[&](int a,int b){a=pos[a];b=pos[b];ex[e]=a;ey[e]=b;e++;nb[a][dg[a]++]=b;nb[b][dg[b]++]=a;};
    for(int i=0;i<w.L;i++){if(i+1<w.L)add(i,i+1);if(w.one(i))add(i,w.L+i);}sz[0]=w.s[0];sz[1]=w.s[1];}
  bool place(int v,int p){ // v unplaced; checks sums
    pl[v]=p;fre[sd[v]]&=~(1ULL<<p);for(int k=0;k<dg[v];k++){int u=nb[v][k];if(pl[u]>=0){U b=1ULL<<(p+pl[u]);if(!(Ms&b))return false;Ms&=~b;}}return true;}
  bool rec(int left){ if(left==0){found=true;return true;} if(++nodes>lim)return false;
    U d[64];int best=1000,bk=-1,bi=0;
    U all[2]={0,0};
    for(int v=0;v<m;v++)if(pl[v]<0){U x=D0[v]&fre[sd[v]];for(int k=0;k<dg[v];k++){int u=nb[v][k];if(pl[u]>=0)x&=Ms>>pl[u];}
        if(!x)return false;d[v]=x;all[sd[v]]|=x;int c=__builtin_popcountll(x);if(c<best){best=c;bk=0;bi=v;if(c==1)break;}}
    if(best>1){if(all[0]!=fre[0]||all[1]!=fre[1])return false;
      // sums
      for(int h=0;h<2;h++){ if(!Ms)break;int s=h?63-__builtin_clzll(Ms):__builtin_ctzll(Ms);int c=0;
        for(int e=0;e<n-1&&c<best;e++){int x=ex[e],y=ey[e];if(pl[x]>=0&&pl[y]>=0)continue;if(pl[x]>=0)swap(x,y);
          if(pl[y]>=0){int q=s-pl[y];if(q>=0&&(d[x]>>q&1))c++;}
          else{U a=d[x];while(a){int p=__builtin_ctzll(a);a&=a-1;if(p>s)break;if(s-p<64&&(d[y]>>(s-p)&1))c++;}}}
        if(c==0)return false;if(c<best){best=c;bk=1;bi=s;}}
      // extreme free places
      for(int S=0;S<2;S++)if(fre[S])for(int h=0;h<2;h++){int p=h?63-__builtin_clzll(fre[S]):__builtin_ctzll(fre[S]);int c=0;for(int v=0;v<m;v++)if(pl[v]<0&&sd[v]==S&&(d[v]>>p&1))c++;if(c==0)return false;if(c<best){best=c;bk=2;bi=S*64+p;}}}
    U f0=fre[0],f1=fre[1],ms=Ms; struct O{short a,p,b,q;};O o[256];int k=0;
    if(bk==0){U x=d[bi];while(x&&k<256){o[k++]={(short)bi,(short)__builtin_ctzll(x),-1,0};x&=x-1;}}
    else if(bk==2){int S=bi/64,p=bi%64;for(int v=0;v<m;v++)if(pl[v]<0&&sd[v]==S&&(d[v]>>p&1))o[k++]={(short)v,(short)p,-1,0};}
    else for(int e=0;e<n-1&&k<255;e++){int x=ex[e],y=ey[e];if(pl[x]>=0&&pl[y]>=0)continue;if(pl[x]>=0)swap(x,y);
        if(pl[y]>=0){int q=bi-pl[y];if(q>=0&&(d[x]>>q&1))o[k++]={(short)x,(short)q,-1,0};}
        else{U a=d[x];while(a&&k<255){int p=__builtin_ctzll(a);a&=a-1;if(p>bi)break;if(d[y]>>(bi-p)&1)o[k++]={(short)x,(short)p,(short)y,(short)(bi-p)};}}}
    for(int i=k-1;i>0;i--)swap(o[i],o[rng()%(i+1)]);
    for(int i=0;i<k;i++){bool ok=place(o[i].a,o[i].p);int l=left-1;if(ok&&o[i].b>=0){ok=place(o[i].b,o[i].q);l--;}
      if(ok&&rec(l))return true;pl[o[i].a]=-1;if(o[i].b>=0)pl[o[i].b]=-1;fre[0]=f0;fre[1]=f1;Ms=ms;if(nodes>lim)return false;}
    return false;}
  // masks for v, first and last spine node; result in out[] by original node number
  bool run(int v,int t,U A,U B,long limit,int*out){U full[2]={(1ULL<<sz[0])-1,(1ULL<<sz[1])-1};for(int i=0;i<m;i++){D0[i]=full[sd[i]];pl[i]=-1;}
    fre[0]=full[0];fre[1]=full[1];Ms=(1ULL<<(n-1))-1;D0[pos[0]]&=A;D0[pos[w.L-1]]&=B;if(t>=0){D0[pos[v]]&=1ULL<<t;}nodes=0;lim=limit;found=false;
    if(!rec(m))return false;memset(out,-1,sizeof(int)*2*w.L);for(int i=0;i<m;i++)out[id[i]]=pl[i];return true;}
};
