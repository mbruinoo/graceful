// All lines with a gap under every arc (alpha-lines) of the lobster word K1 L1 K2 L2 ..., with their clean sets.
// L = -1: no arm.  Depth is counted from the gap, 1, 2, ...; an arc with ends at depths p, q has length p+q-1.
// usage: enum MODE maxset nodes_limit s t K1 L1 K2 L2 ...   (s or t = -1: free, then no restriction on doubling either)
// MODE r: print the rank histogram of the clean vectors and one line of each best rank.  MODE p: print each line of full rank.
#include <bits/stdc++.h>
using namespace std;
int k,m,na,nb,S,T,maxset; char mode; vector<int>K,L;
int par[64],side_[64],tp[64]; // tp: 0 x,1 y,2 leaf of x,3 leaf of y ; grp = group number of leaf
int grp[64]; int pos[2][64]; int at[64]; bool used[64]; vector<int> ch[64]; int x1,xk; vector<vector<int>> cls; int G;
long long cnt=0,nodes=0,lim; map<int,long long> hist; map<int,string> ex; 
int rankv(vector<vector<int>> M){int r=0;int n=G;for(int c=0;c<n&&r<(int)M.size();c++){int p=-1;for(int i=r;i<(int)M.size();i++)if(M[i][c]){p=i;break;}if(p<0)continue;swap(M[p],M[r]);
  for(int i=r+1;i<(int)M.size();i++)if(M[i][c]){long long a=M[i][c],b=M[r][c];long long g=0;for(int j=0;j<n;j++){M[i][j]=M[i][j]*b-M[r][j]*a;g=__gcd(g,(long long)abs(M[i][j]));}if(g>1)for(int j=0;j<n;j++)M[i][j]/=g;}r++;}return r;}
void leaf(){cnt++; vector<int> lv;for(int v=0;v<m;v++)if(tp[v]>=2){ if(S>=0&&side_[v]==side_[x1]&&at[v]>at[x1])continue; if(T>=0&&side_[v]==side_[xk]&&at[v]<at[xk])continue; lv.push_back(v);}
  set<vector<int>> vs; int q=lv.size(); vector<int> D;
  function<void(int)> rec=[&](int i){ if(D.size()){ bool ok=true; for(int v=1;v<m&&ok;v++){int u=par[v];int len=at[u]+at[v]-1;int c=0,r=0;for(int d:D){int o=side_[d]==side_[u]?u:v; if(at[d]<at[o])c++; if(at[d]+at[par[d]]-1<len)r++;} ok=c==r;} if(ok){vector<int>w(G,0);for(int d:D)w[grp[d]]++;vs.insert(w);} }
    if((int)D.size()==maxset)return; for(int j=i;j<q;j++){D.push_back(lv[j]);rec(j+1);D.pop_back();}};
  rec(0); vector<vector<int>> M(vs.begin(),vs.end()); int r=rankv(M); hist[r]++;
  if(mode=='u'){int I=atoi(getenv("PURE"));static set<vector<int>>sn;for(auto&w:vs){bool p=w[I]>0;for(int j=0;j<G;j++)if(j!=I&&w[j])p=false;if(p&&sn.insert(w).second){printf("pure %d after %lld lines %lld nodes\n",w[I],cnt,nodes);fflush(stdout);}}return;}
  if(!ex.count(r)||mode=='p'){ string s; for(int sd=0;sd<2;sd++){ s+=sd?" | ":""; int N=sd?nb:na; for(int i=1;i<=N;i++){int v=pos[sd][i]; char b[16]; static const char*nm[]={"x","y","k","l"}; sprintf(b,"%s%d ",nm[tp[v]],tp[v]==0||tp[v]==1?cls[0][v]:grp[v]/2+1); s+=b;} }
    s+=" :"; for(auto&w:M){s+=" ("; for(int x:w)s+=to_string(x);s+=")";} if(mode=='p'){ if(r==G)puts(s.c_str()); } else ex[r]=s; }
}
bool fits(int v,int d){ if(S>=0&&v==x1&&d!=(side_[v]?nb:na)-S)return false; if(T>=0&&v==xk&&d!=T+1)return false; if(S>=0&&v!=x1&&side_[v]==side_[x1]&&d==(side_[v]?nb:na)-S)return false; if(T>=0&&v!=xk&&side_[v]==side_[xk]&&d==T+1)return false; return true;}
void put(int v,int d){pos[side_[v]][d]=v;at[v]=d;} void rem(int v){pos[side_[v]][at[v]]=-1;at[v]=0;}
bool adj(int u,int v){return par[u]==v||par[v]==u;}
bool firstleaf(int v){ if(tp[v]<2)return true; for(int w=v-1;w>=0&&par[w]==par[v]&&tp[w]>=2;w--) if(!at[w])return false; return true;}
void go(int len){ if(++nodes>lim)return; if(len==0){leaf();return;}
  for(int p=max(1,len+1-nb);p<=min(na,len);p++){int q=len+1-p; int u=pos[0][p],v=pos[1][q];
    if(u>=0&&v>=0){ if(adj(u,v))go(len-1); }
    else if(u>=0){ for(int w=0;w<m;w++)if(!at[w]&&side_[w]==1&&adj(u,w)&&firstleaf(w)&&fits(w,q)){put(w,q);go(len-1);rem(w);} }
    else if(v>=0){ for(int w=0;w<m;w++)if(!at[w]&&side_[w]==0&&adj(v,w)&&firstleaf(w)&&fits(w,p)){put(w,p);go(len-1);rem(w);} }
    else for(int w=1;w<m;w++)if(!at[w]&&!at[par[w]]&&firstleaf(w)){int a=side_[w]?par[w]:w,b=side_[w]?w:par[w]; if(fits(a,p)&&fits(b,q)){put(a,p);put(b,q);go(len-1);rem(a);rem(b);}}
  }}
int main(int c,char**v){mode=v[1][0];maxset=atoi(v[2]);lim=atoll(v[3]);S=atoi(v[4]);T=atoi(v[5]);for(int i=6;i+1<c;i+=2){K.push_back(atoi(v[i]));L.push_back(atoi(v[i+1]));}
  k=K.size();G=2*k;cls.assign(1,vector<int>(64,0));int px=-1;m=0;for(int i=0;i<k;i++){int x=m++;tp[x]=0;par[x]=px;side_[x]=i%2;cls[0][x]=i+1;if(i==0)x1=x;xk=x;px=x;
    for(int j=0;j<K[i];j++){tp[m]=2;par[m]=x;side_[m]=1-i%2;grp[m]=2*i;m++;}
    if(L[i]>=0){int y=m++;tp[y]=1;par[y]=x;side_[y]=1-i%2;cls[0][y]=i+1;for(int j=0;j<L[i];j++){tp[m]=3;par[m]=y;side_[m]=i%2;grp[m]=2*i+1;m++;}}}
  for(int i=0;i<m;i++)(side_[i]?nb:na)++; memset(pos,-1,sizeof pos);
  go(m-1); printf("n=%d lines=%lld%s ranks:",m,cnt,nodes>lim?" (stopped)":""); for(auto&h:hist)printf(" %d:%lld",h.first,h.second); puts(""); if(mode=='r'&&ex.size())printf("  best: %s\n",ex.rbegin()->second.c_str());
}
