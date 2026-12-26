// for listed words and pairs: looks for a larger block (searched on the spot, tested from the definition) whose rest is in the tables or in the statement
// seekA rounds secs Tfile < list ; prints what is left; whole word tried with blocks of all splits
#include "base.h"
int main(int c,char**v){sides();int rounds=atoi(v[1]),secs=atoi(v[2]);TB.load(v[3]);vector<tuple<W,int,int>>J;string x;int p,q;while(cin>>x>>p>>q)J.push_back({S2W(x),p,q});atomic<u64>ok{0},left{0},nr{0};mutex mu;auto t0=chrono::steady_clock::now();
 par(J.size(),4,[&](int,u64 a0,u64 b0){for(u64 z=a0;z<b0;z++){auto&[w,p,q]=J[z];int L=w.size(),n=nodes(w);bool done=false;if(chrono::steady_clock::now()-t0>chrono::seconds(secs))nr++;else{
   mt19937 rg(z+1);vector<int>s(L+1,0),c0(L+1,0),c1(L+1,0);for(int i=0;i<L;i++){s[i+1]=s[i]+NN[w[i]];int d=i&1;c0[i+1]=c0[i]+(d?OO[w[i]]:CC[w[i]]);c1[i+1]=c1[i]+(d?CC[w[i]]:OO[w[i]]);}int ls=(L-1)&1;
   struct Sp{int i,j,k;};vector<Sp>sp;for(int i=1;i<L;i++)for(int j=1;i+j<L;j++){int k=s[i]+n-s[L-j],m=n-k;if(k>28||k<6)continue;if(m>TB.N&&m<22)continue;int A=c0[i]+c0[L]-c0[L-j],B=c1[i]+c1[L]-c1[L-j];if(p>=A||q>=(ls?B:A))continue;sp.push_back({i,j,k});}
   shuffle(sp.begin(),sp.end(),rg);stable_sort(sp.begin(),sp.end(),[](const Sp&a,const Sp&b){return abs(a.k-17)/3<abs(b.k-17)/3;});
   for(int r=0;r<rounds&&!done;r++)for(auto&t:sp){W X(w.begin(),w.begin()+t.i),Y(w.end()-t.j,w.end());const u8*M=&w[t.i];int LM=L-t.i-t.j,m=n-t.k;G g;auto f=g.strand(X,0);auto h=g.strand(Y,(L-t.j)&1);Sol S(g);S.rng=&rg;S.limit=1500L<<(2*r);if(f.first==h.second)continue;S.require(f.first,p);S.require(h.second,q);signed char memo[32][32];memset(memo,-1,sizeof memo);
     S.leaf=[&]{if(!good(g,S.pl))abort();int a=g.cnt[g.side[f.second]]-1-S.pl[f.second],b=g.cnt[g.side[h.first]]-1-S.pl[h.first];for(int v=0;v<2;v++){int x=a-(v==0),y=b-(v==1);if(x<0||y<0)continue;auto&mm=memo[x][y];if(mm<0)mm=ask(M,LM,m,x,y,n);if(mm){done=true;return true;}}return false;};S.run();if(done)break;}}
   if(done)ok++;else{left++;lock_guard<mutex>l(mu);printf("%s %d %d\n",W2S(w).c_str(),p,q);}}},4);
 fprintf(stderr,"asked %lu closed by a block %lu left %lu (not run %lu)\n",J.size(),ok.load(),left.load(),nr.load());}
