// Referee AJ: enumerate ALL top blocks at m=1, k=3, legs>=2, for N in [N0,N1]; classify the coin word
// (ladder / alpha / beta / other) and, for blocks with a 2-leg, record (variant, rank of S's tip, lambda).
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <map>
#include <string>
using namespace std;
int m=1,k=3,N; vector<int> len,placed,endv; vector<vector<int>> path; vector<char> used;
map<string,long> cls; long bad=0; map<string,int> s2;
void classify(){
  vector<int> w(m+N+1,-1);
  for(int i=0;i<k;i++){ auto&P=path[i]; int l=P.size();
    for(int j=0;j<l;j++){ int x=P[j]; int prev=j?P[j-1]:0; int c;
      if(j==l-1) c = (prev>x)?3:1;
      else { int nx=P[j+1]; if(j==0) c=(nx>x)?2:0; else c = (prev>x&&nx>x)?4:((prev<x&&nx<x)?0:2); }
      w[x]=c; } }
  int E=0; for(int i=0;i<k;i++) E+= (len[i]%2==0); int O=k-E; int H=(N-k-E)/2;
  vector<int> lad; for(int i=0;i<H;i++)lad.push_back(4); for(int i=0;i<E;i++)lad.push_back(3); for(int i=0;i<O;i++)lad.push_back(1); for(int i=0;i<H+E;i++)lad.push_back(0);
  vector<int> word; for(int v=m+1;v<=m+N;v++) word.push_back(w[v]);
  vector<int> al=lad, be=lad; string c="other";
  if(word==lad) c="ladder";
  else { if(H>=1&&H<N){ al[H-1]=3; al[H]=4; } if(H+E+O<N){ be[H+E+O-1]=0; be[H+E+O]=1; }
    if(E>0&&O>0&&word==al) c="alpha"; else if(E>0&&O>0&&word==be) c="beta"; }
  // also check every interior is a valley/peak: implied by word match
  if(c=="other"){ bad++; if(bad<5){ printf("OTHER N=%d",N); for(auto&P:path){printf(" (");for(int x:P)printf("%d,",x);printf(")");} printf("\n"); } }
  cls[c]++;
  for(int i=0;i<k;i++) if(len[i]==2){ int p=path[i][0], q=path[i][1]; int rq=q-m; char buf[100];
    sprintf(buf,"(E,O)=(%d,%d) %s rank(q)-H=%+d", E,O,c.c_str(), rq-H); string key(buf); if(p-q<=N-2){ if(!s2.count(key)||s2[key]<p-q) s2[key]=p-q; } else s2[key+" lambda>N-2"]++; }
}
void rec(int L){
  if(L==m){ classify(); return; }
  for(int i=0;i<k;i++){ if(placed[i]==len[i]) continue;
    if(placed[i]==0){ bool d=false; for(int j=0;j<i;j++) if(len[j]==len[i]&&placed[j]==0){d=true;break;} if(d) continue; }
    int e=endv[i];
    for(int s=-1;s<=1;s+=2){ int v=e+s*L; if(v<m+1||v>m+N||used[v]) continue; if(len[i]-placed[i]-1 > L-1-m) continue;
      used[v]=1; endv[i]=v; placed[i]++; path[i].push_back(v); rec(L-1); path[i].pop_back(); placed[i]--; endv[i]=e; used[v]=0; } }
}
int main(int argc,char**argv){ int N0=atoi(argv[1]),N1=atoi(argv[2]);
  for(N=N0;N<=N1;N++) for(int a=2;a<=N/3;a++) for(int b=a;b<=(N-a)/2;b++){ int c=N-a-b; if(c<b) continue;
    len={a,b,c}; placed.assign(3,0); endv.assign(3,0); path.assign(3,{}); used.assign(m+N+2,0); rec(m+N); }
  for(auto&x:cls) printf("%s %ld\n",x.first.c_str(),x.second); printf("other=%ld\n",bad);
  for(auto&x:s2) printf("  %s : %d\n",x.first.c_str(),x.second);
}
