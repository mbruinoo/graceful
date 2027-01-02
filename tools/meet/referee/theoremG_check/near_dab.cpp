// Referee A, own lead: exact search "can v carry 0?" for D(a,b) with a few extra small things.
#include <bits/stdc++.h>
using namespace std;
struct S{
  int n,N; vector<vector<int>>adj; vector<int>par,lab,twin; vector<char>used,len; long long nodes; long long cap=100000000LL;
  // give x the number val; all lengths created must be new. returns false and changes nothing if impossible
  bool put(int x,int val,vector<int>&made){ if(val<0||val>N||used[val])return false; size_t s=made.size();
    for(int y:adj[x]) if(lab[y]>=0){ int d=abs(val-lab[y]); if(len[d]){ while(made.size()>s){len[made.back()]=0;made.pop_back();} return false;} len[d]=1; made.push_back(d);}
    lab[x]=val; used[val]=1; return true; }
  void un(int x){ used[lab[x]]=0; lab[x]=-1; }
  int rec(int L){
    while(L>0&&len[L])L--; if(L==0)return 1; if(++nodes>cap)return -1;
    for(int c=1;c<n;c++){ int p=par[c]; int lp=lab[p],lc=lab[c]; if(lp>=0&&lc>=0)continue;
      if(lc<0&&twin[c]>=0&&lab[twin[c]]<0)continue; // unnumbered leaves of one node are alike: take the first only
      vector<int>made; int r=0;
      auto back=[&](){ while(!made.empty()){len[made.back()]=0;made.pop_back();} };
      if(lp>=0||lc>=0){ int x=lp>=0?c:p; int base=lp>=0?lp:lc;
        for(int v:{base+L,base-L}) if(put(x,v,made)){ r=rec(L-1); if(r)return r; un(x); back(); } }
      else for(int t=0;t+L<=N;t++) for(int dir=0;dir<2;dir++){ int a=dir?t+L:t,b=dir?t:t+L;
             if(used[a]||used[b])continue; if(!put(p,a,made))continue;
             if(put(c,b,made)){ r=rec(L-1); if(r)return r; un(c);} un(p); back(); }
    }
    return 0; }
  int solve(const vector<int>&P){ par=P; n=P.size(); N=n-1; adj.assign(n,{}); for(int i=1;i<n;i++){adj[i].push_back(P[i]);adj[P[i]].push_back(i);}
    lab.assign(n,-1); used.assign(N+1,0); len.assign(N+1,0); twin.assign(n,-1);
    for(int i=1;i<n;i++) if(adj[i].size()==1) for(int j=i-1;j>0;j--) if(adj[j].size()==1&&P[j]==P[i]){twin[i]=j;break;}
    lab[0]=0; used[0]=1; nodes=0; int r=rec(N);
    return r; }
  bool verify(){ vector<char>A(N+1,0),B(N+1,0); for(int i=0;i<n;i++){ if(lab[i]<0||A[lab[i]])return false; A[lab[i]]=1; }
    for(int i=1;i<n;i++){ int d=abs(lab[i]-lab[par[i]]); if(!d||B[d])return false; B[d]=1; } return lab[0]==0; }
};
// v=0, u=1, w=2; a leaves at u, b at w.
// Every "yes" is re-checked from the edges.
static vector<int> base(int a,int b){ vector<int>P={-1,0,0}; for(int i=0;i<a;i++)P.push_back(1); for(int i=0;i<b;i++)P.push_back(2); return P; }
static int add(vector<int>&P,int p){P.push_back(p);return P.size()-1;}
int main(int argc,char**argv){
  int NMAX=atoi(argv[1]); int only=argc>2?atoi(argv[2]):-1; long long cap=argc>3?atoll(argv[3]):100000000LL; time_t t0=time(0);
  const char* kind[]={"D(a,b)","c leaves at v","third pile below v (v-x, c leaves at x)","third pile below u (u-x, c leaves at x)",
      "two small piles below v","two small piles below u","piles below u and below w","path v-x-y, c leaves at y"};
  map<int,int>cnt,fail,unk;
  for(int N=4;N<=NMAX;N++){
    for(int k=0;k<8;k++) if(only<0||k==only) for(int a=1;a<=N;a++) for(int b=1;b<=N;b++) for(int c=1;c<=(k==0?1:4);c++) for(int d=1;d<=((k>=4&&k<=6)?c:1);d++){
      if((k<=1||k==2||k==7||k==4) && a>b) continue; if(k==5&&0) continue;
      vector<int>P=base(a,b); int x,y;
      switch(k){case 0:break; case 1:for(int i=0;i<c;i++)add(P,0);break;
        case 2:x=add(P,0);for(int i=0;i<c;i++)add(P,x);break; case 3:x=add(P,1);for(int i=0;i<c;i++)add(P,x);break;
        case 4:x=add(P,0);y=add(P,0);for(int i=0;i<c;i++)add(P,x);for(int i=0;i<d;i++)add(P,y);break;
        case 5:x=add(P,1);y=add(P,1);for(int i=0;i<c;i++)add(P,x);for(int i=0;i<d;i++)add(P,y);break;
        case 6:x=add(P,1);y=add(P,2);for(int i=0;i<c;i++)add(P,x);for(int i=0;i<d;i++)add(P,y);break;
        case 7:x=add(P,0);y=add(P,x);for(int i=0;i<c;i++)add(P,y);break;}
      if((int)P.size()-1!=N) continue;
      if(difftime(time(0),t0)>480){ printf("stopped at N=%d kind %d a=%d b=%d\n",N,k,a,b); goto done; }
      S s; s.cap=cap; int r=s.solve(P); cnt[k]++;
      if(r==1 && !s.verify()){ printf("BAD SOLUTION\n"); return 1; }
      if(r==0){fail[k]++; if(k>0) printf("FAIL %s: a=%d b=%d c=%d d=%d N=%d\n",kind[k],a,b,c,d,N); else printf("fail D(%d,%d) N=%d\n",a,b,N); fflush(stdout);}
      if(r<0){unk[k]++; printf("UNDECIDED %s: a=%d b=%d c=%d d=%d N=%d\n",kind[k],a,b,c,d,N); fflush(stdout);}
    }
    printf("-- N=%d done (%.0fs)\n",N,difftime(time(0),t0)); fflush(stdout);
  }
  done:
  for(int k=0;k<8;k++) printf("%-45s searched %d failed %d undecided %d\n",kind[k],cnt[k],fail[k],unk[k]);
}
