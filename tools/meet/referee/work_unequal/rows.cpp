// Referee A: (I), Lemma 16 (II) and its addition on random graphs labelled in rows (degrees <= 3).
#include <bits/stdc++.h>
using namespace std;
int main(){
  mt19937 g(12345); auto R=[&](int n){return (int)(g()%n);};
  long long nI=0,nII=0,nAdd=0,bad=0,badAdd=0,badI=0, three=0,two=0,zero=0,tight=0; double minslack=1e18;
  for(long long it=0;it<6000000;it++){
    int maxsz=1+R(it%3==0?3:(it%3==1?6:14)), T=2+R(it%5==0?14:6);
    int used[2]={0,0}; vector<int> st,sz; int s0=R(2);
    vector<int> num,side,up,deg,row;
    int F=0; int mode=R(3);
    for(int r=0;r<T;r++){
      int sd=(r+s0)&1, n=1+R(maxsz); int base=used[sd]; used[sd]+=n; int first=num.size();
      for(int i=0;i<n;i++){num.push_back(base+i);side.push_back(sd);up.push_back(0);deg.push_back(0);row.push_back(r);}
      st.push_back(first); sz.push_back(n);
      if(r==0) continue;
      int pf=st[r-1], pn=sz[r-1];
      int e=0, target=R(3*(n+pn)/2+1);
      while(e<target){
        vector<pair<int,int>> c;
        for(int a=pf;a<pf+pn;a++){ if(deg[a]>=3) continue; int y=F-num[a]; int b=first+(y-base); if(y>=base&&y<base+n&&deg[b]<3) c.push_back({a,b}); }
        if(c.empty()) break;
        pair<int,int> p;
        if(mode==0) p=c[R(c.size())];
        else { // prefer some node: pile up degree
          int best=-1,bs=-1000; for(size_t j=0;j<c.size();j++){int v= mode==1? deg[c[j].second]*4+R(6) : -(deg[c[j].first]+deg[c[j].second])*4+R(6); if(v>bs){bs=v;best=j;}} p=c[best];}
        deg[p.first]++;deg[p.second]++;up[p.second]++;F++;e++;
      }
      // check row r
      long long X=used[sd],Y=used[sd^1],S=X+Y,D=X-Y; long long B=0, sum2eta=0;
      int end=num.size();
      for(int v=0;v<end;v++){ int wt = row[v]==r? 2-up[v] : 2-deg[v]; B+=wt; sum2eta+=(long long)wt*(S-2*num[v]); }
      // (I): sum w*eta = S/2+B^2/8+B/4-D^2/2 ; times 8
      nI++; if(4*sum2eta != 4*S+B*B+2*B-4*D*D) badI++;
      // (II): only when every node above has degree >=1
      bool ok=true; for(int v=0;v<first;v++) if(deg[v]==0){ok=false;break;}
      if(!ok) continue;
      long long p=0,c=0,l=0,beta=0,be2=0; vector<long long> leafeta2;
      for(int v=0;v<end;v++){
        long long e2=S-2*num[v];
        if(row[v]==r){ int u=up[v]; if(u==1)p++; if(u<=2)c+=2-u; if(u==3){beta++;be2+=e2;three++;} if(u==2)two++; if(u==0)zero++; }
        else { if(deg[v]==1){l++;leafeta2.push_back(e2);} if(deg[v]==3){beta++;be2+=e2;} }
      }
      // times 2: 2p^2 <= 4S+(l-b)^2+l^2+2c+2l+4*sum(2 eta)
      long long rhs=4*S+(l-beta)*(l-beta)+l*l+2*c+2*l+4*be2; nII++;
      if(2*p*p>rhs) bad++;
      double sl=(rhs-2*p*p)/2.0; if(sl<minslack)minslack=sl; if(sl<1)tight++;
      // addition: eta >= c/4-|eps|/2+G, eps=delta-c/2, for the leaves: times 4
      long long eps2=2*D-c; // 2*eps
      long long m4 = c - llabs(eps2); // 4*(c/4-|eps|/2)
      sort(leafeta2.rbegin(),leafeta2.rend());
      for(size_t j=1;j<=leafeta2.size();j++){ long long G4=2*leafeta2[j-1]-m4; // 4G for smallest of top j
        if(G4<0) continue; nAdd++; if(2*p*p > rhs - 2*(long long)j*G4) badAdd++; }
      for(long long e2: leafeta2) if(2*e2<m4) badAdd+=1000000;
    }
  }
  printf("I %lld bad %lld | II %lld bad %lld | addition %lld bad %lld | row-nodes with 3,2,0 up: %lld %lld %lld | min slack %.2f\n",nI,badI,nII,bad,nAdd,badAdd,three,two,zero,minslack);
}
