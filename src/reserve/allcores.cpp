// Every loose core numbering, every set of r leaves (distinct or shared parents), small n.
// stdin: one tree per line as a level sequence. Prints, per r: share of core numberings that finish,
// the share passing parity, and the worst (tree, leaf set).
#include <bits/stdc++.h>
using namespace std;
int n; vector<vector<int>>a;
int main(){
  string line; map<int,array<long long,5>>S; map<int,pair<double,string>>W;
  while(getline(cin,line)){ istringstream in(line); vector<int>lv; int x; while(in>>x)lv.push_back(x); n=lv.size(); a.assign(n,{}); vector<int>last(n+1);
    for(int i=0;i<n;i++){ if(i){int p=last[lv[i]-1]; a[i].push_back(p); a[p].push_back(i);} last[lv[i]]=i; }
    vector<int>lf; for(int v=0;v<n;v++)if(a[v].size()==1)lf.push_back(v);
    int m=lf.size();
    for(int mask=1;mask<(1<<m);mask++){ int r=__builtin_popcount(mask); vector<char>in(n,0); for(int i=0;i<m;i++)if(mask>>i&1)in[lf[i]]=1;
      vector<int>core; for(int v=0;v<n;v++)if(!in[v])core.push_back(v); if(core.size()<2)continue;
      // BFS order of the core
      vector<int>ord={core[0]},par(n,-1); for(size_t h=0;h<ord.size();h++)for(int w:a[ord[h]])if(!in[w]&&w!=par[ord[h]]){par[w]=ord[h];ord.push_back(w);}
      vector<int>par_leaf; for(int i=0;i<m;i++)if(mask>>i&1)par_leaf.push_back(a[lf[i]][0]);
      vector<int>f(n); vector<char>used(n,0),len(n,0); long long tot=0,par_ok=0,fin=0;
      function<void(int)>go=[&](int k){
        if(k==(int)ord.size()){ tot++; long s=0; vector<int>F; for(int y=0;y<n;y++)if(!used[y]){F.push_back(y);s+=y;} for(int d=1;d<n;d++)if(!len[d])s+=d; for(int p:par_leaf)s+=f[p];
          if(s&1)return; par_ok++;
          vector<char>u(n,0),l(len.begin(),len.end());
          function<bool(int)>fill=[&](int i){ if(i==r)return true; int p=f[par_leaf[i]]; for(int y:F){ int d=abs(y-p); if(u[y]||l[d])continue; u[y]=1;l[d]=1; bool g=fill(i+1); u[y]=0;l[d]=0; if(g)return true;} return false; };
          fin+=fill(0); return; }
        int v=ord[k]; for(int y=0;y<n;y++){ if(used[y])continue; int d=0; if(par[v]>=0){d=abs(y-f[par[v]]); if(len[d])continue; len[d]=1;} used[y]=1; f[v]=y; go(k+1); used[y]=0; if(d)len[d]=0; } };
      go(0);
      auto&s=S[r*100+n]; s[0]++; s[1]+=tot; s[2]+=par_ok; s[3]+=fin; if(fin==0)s[4]++;
      double sh=par_ok?(double)fin/par_ok:0; auto it=W.find(r*100+n); if(it==W.end()||sh<it->second.first){ W[r*100+n]={sh,line+" / leaves mask "+to_string(mask)}; }
    }
  }
  for(auto&[k,s]:S) printf("n %d r %d sets %lld cores %lld parity_ok %.4f finish_of_parity_ok %.4f sets_with_no_finishing_core %lld worst %.4f [%s]\n",k%100,k/100,s[0],s[1],(double)s[2]/s[1],(double)s[3]/max(1LL,s[2]),s[4],W[k].first,W[k].second.c_str());
}
