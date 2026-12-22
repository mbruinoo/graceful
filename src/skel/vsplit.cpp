// vsplit NMAX : rows (T, v, y): deg v >= 3 without y, y a leaf on p, p not v and not a leaf of T - y.  Split rule: take one whole branch B of v (root b); L = the rest, a line with v on 0 and a throat; put B into the
// throat, arc v-b.  With t slots between v and the throat, b must stand on slot |B|-1-t of B.  y in B: y comes off B alone and lies before b.  y in L: y comes off L alone and lies on the far side of the throat.
#include "../ready/lines.h"
int main(int c,char**v){int M=atoi(v[1]);unordered_map<u64,unsigned> B0,B1;unordered_map<u64,char> L0,L1;struct Rw{string s;vector<array<u64,4>> br;int kids;bool ok;};
 // B0[tree b] slots of b; B1[tree b, y marked] slots of b with y clean and before b; L0[tree v], L1[tree v,y marked]: exists with a throat (sizes of v's side are fixed by the tree)
 auto clean=[](const u8*a,int N,int y,int e){for(int l=1;l<=N;l++)if((a[l]<y&&y<a[l]+l)!=(l>e))return false;return true;};
 map<int,unordered_map<u64,Rw>> rows;B0[hsh(Tree{1},0,-1,-1)]=1;
 for(int n=2;n<=M;n++){int N=n-1;Enum e;e.N=N;e.mindeg=0;Tree t;
  auto see=[&](const Line&L){build(L,N,t);vector<int> ys;for(int x=0;x<=N;x++)if(t.adj[x].size()==1){int w=t.adj[x][0];if(clean(L.a,N,x,abs(x-w)))ys.push_back(x);}
    for(int b=0;b<=N;b++){B0[hsh(t,b,-1,-1)]|=1u<<b;for(int y:ys)if(y<b)B1[hsh(t,b,-1,y)]|=1u<<b;}
    int lo=0,hi=N;for(int l=1;l<=N;l++){lo=max(lo,(int)L.a[l]);hi=min(hi,L.a[l]+l);}bool th=lo<hi;if(th){L0[hsh(t,0,-1,-1)]=1;for(int y:ys)if(y>lo)L1[hsh(t,0,-1,y)]=1;}
    if(n>=6&&t.adj[0].size()>=3)for(int y:ys){int p=t.adj[y][0];if(p==0||t.adj[p].size()<3)continue;u64 h=hsh(t,0,-1,y);Rw&r=rows[n][h];if(r.s.size())continue;r.s=nm(t,0,-1,y);r.kids=0;for(int b:t.adj[0]){r.kids+=t.adj[b].size()>1;
        // branch and rest
        vector<int> st={b},in(17,0);in[b]=1;bool yin=b==y;int sz=0,tl=0;while(st.size()){int x=st.back();st.pop_back();sz++;yin|=x==y;for(int q:t.adj[x])if(q!=0&&!in[q]){in[q]=1;st.push_back(q);}}
        if(sz<2)continue;function<void(int,int,int)> ev=[&](int x,int pa,int d){if(d%2==0)tl++;for(int q:t.adj[x])if(q!=pa&&!in[q])ev(q,x,d+1);};ev(0,-1,0);
        u64 hb=hsh(t,b,0,yin?y:-1),hl=hsh(t,0,-1,yin?-1:y,b);r.br.push_back({hb,hl,(u64)yin,(u64)(sz*100+tl-1)});}}};
  // both orientations: Enum fixes arc N at 0-N; mirror each line; b runs over all slots, so all lines of the mirrored kind are needed too
  e.f=[&](const Line&L){see(L);Line R=L;for(int l=1;l<=N;l++)R.a[l]=N-L.a[l]-l;see(R);};
  if(N<4){memset(&e.L,0,16);for(int i=0;i<=N;i++)e.uf[i]=i;e.uf[0]=N;e.deg0=1;e.L.a[N]=0;e.rec(N-1);}else e.run(0,0,1);
  long tot[2]={0,0},ok[2]={0,0};vector<string> bad;for(auto&kv:rows[n]){Rw&r=kv.second;r.ok=false;for(auto&q:r.br){int sz=q[3]/100,tt=q[3]%100,s=sz-1-tt;if(s<0)continue;bool a=q[2]?(B1.count(q[0])&&B1[q[0]]>>s&1&&L0.count(q[1])):(B0.count(q[0])&&B0[q[0]]>>s&1&&L1.count(q[1]));r.ok|=a;}int k=r.kids>1;tot[k]++;ok[k]+=r.ok;if(!r.ok&&k)bad.push_back(r.s);}
  printf("n=%d rows with v having one inner neighbour: %ld of %ld reached; two or more: %ld of %ld\n",n,ok[0],tot[0],ok[1],tot[1]);sort(bad.begin(),bad.end());for(size_t i=0;i<bad.size()&&i<4;i++)printf("   not: %s\n",bad[i].c_str());fflush(stdout);}
}
