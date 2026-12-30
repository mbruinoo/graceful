// Rules with random ties. g++ -O2 -fopenmp -o ties ties.cpp ; ./ties TREES TRIES   (one try = one start node, drawn at random, and one random settling of ties)
// Rules: 0 longest edge first; 1 + smallest branch first; 2 + "going up, any branch; a leaf at the longest edge, any" (bred). Prints per size: trees labelled, and the mean chance of one try.
#include <bits/stdc++.h>
using namespace std; typedef mt19937_64 R;
int main(int c,char**v){ifstream in(v[1]);int K=atoi(v[2]);string l;map<string,vector<vector<vector<int>>>>A;while(getline(in,l)){stringstream s(l);string name;int n;s>>name;auto h=name.find(58);n=stoi(h==string::npos?name:name.substr(h+1));vector<vector<int>>g(n);int a,b;while(s>>a>>b){g[a].push_back(b);g[b].push_back(a);}A[name].push_back(g);}
  for(auto&[name,Q]:A){printf("%-14s",name.c_str());for(int rule=0;rule<3;rule++){int ok=0;double pr=0;
    #pragma omp parallel for schedule(dynamic) reduction(+:ok,pr)
    for(size_t i=0;i<Q.size();i++){auto&g=Q[i];int n=g.size(),N=n-1;R r(i*7+rule);int w=0;
      for(int t=0;t<K;t++){int s=r()%n;vector<int>x(n,-1),par(n,-1),ord{s},bl(n,1);for(size_t j=0;j<ord.size();j++)for(int u:g[ord[j]])if(u!=par[ord[j]]){par[u]=ord[j];ord.push_back(u);}for(int j=n-1;j;j--)bl[par[ord[j]]]+=bl[ord[j]];
        vector<char>fr(n,1),un(n,1);x[s]=0;fr[0]=0;int k=1;vector<int>F;for(int u:g[s])F.push_back(u);
        for(;k<n;k++){int top=N;while(!un[top])top--;long best=LONG_MIN;int cnt=0,bv=0,by=0;
          for(int L=top;L>0;L--)if(un[L]){for(int u:F){int p=x[par[u]];for(int up:{0,1}){int y=up?p+L:p-L;if(y<0||y>N||!fr[y])continue;long q=(long)L*n+(L==top?(long)N*n:0);if(rule){q-=(long)bl[u]*N;if(rule==2)q+=(long)bl[u]*N*(up+(bl[u]==1&&L==top));}
              if(q>best){best=q;cnt=0;}if(q==best&&r()%++cnt==0){bv=u;by=y;}}}
            if(best>LONG_MIN&&(L==top||rule==0))break;}
          if(best==LONG_MIN)break;x[bv]=by;fr[by]=0;un[abs(by-x[par[bv]])]=0;F.erase(find(F.begin(),F.end(),bv));for(int u:g[bv])if(u!=par[bv])F.push_back(u);}
        if(k==n){w++;vector<char>a(n),b(n);for(int u=0;u<n;u++){a[x[u]]=1;if(par[u]>=0)b[abs(x[u]-x[par[u]])]=1;}for(int u=0;u<n;u++)if(!a[u]||(u&&!b[u]))abort();}}
      ok+=w>0;if(rule==2&&!w){
        #pragma omp critical
        {fprintf(stderr,"missed by rule 2: %s",name.c_str());for(int u=0;u<n;u++)for(int z:g[u])if(u<z)fprintf(stderr," %d-%d",u,z);fputs("\n",stderr);}}pr+=double(w)/K;}
    printf(" | rule %d: %d/%zu, one try %.4f",rule,ok,Q.size(),pr/Q.size());}puts("");fflush(stdout);}}
