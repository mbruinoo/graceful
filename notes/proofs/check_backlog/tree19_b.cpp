// Item 5b. The 19-node tree. Built edge by edge in the order of the sums 0..17 on sides of 13 and 6 places, never naming a node: the other side must end with 3 edges everywhere, the root's side with
// degrees 2, 3, 3, 1 x 10. Each finished labelling is then compared with the tree. The list is over labellings up to symmetries of the tree. Also checks the three labellings printed in the note.
#include <bits/stdc++.h>
using namespace std; typedef long long ll; int X[18],Y[18],dA[13],dB[6]; ll res[13],tall,anyt[13];
bool isT(int&r){ r=-1; vector<int> A[13],B[6]; for(int s=0;s<18;s++){A[X[s]].push_back(Y[s]);B[Y[s]].push_back(X[s]);}
 for(int i=0;i<13;i++) if(dA[i]==2) r=i; if(r<0) return false; set<int> ds; set<int> cs;
 for(int y:A[r]){ int l=0,d=-1; for(int x:B[y]) if(x!=r){ if(dA[x]==1) l++; else d=x; } if(l!=1||d<0) return false; ds.insert(d); for(int c:A[d]) if(c!=y){ cs.insert(c); int m=0; for(int x:B[c]) m+=dA[x]==1; if(m!=2) return false; } }
 return ds.size()==2&&cs.size()==4; }
void go(int s, array<int,19> p){ if(s==18){ int two=0,three=0; for(int i=0;i<13;i++){two+=dA[i]==2;three+=dA[i]==3;} if(two!=1||three!=2) return; tall++; int r; bool t=isT(r); for(int i=0;i<13;i++) if(dA[i]==2) anyt[i]++; if(t) res[r]++; return; }
 for(int i=max(0,s-5);i<=min(s,12);i++){ int j=s-i; if(dB[j]==3||dA[i]==3||p[i]==p[13+j]) continue; int big=0; for(int q=0;q<13;q++) big+=(dA[q]+(q==i))>=2; if(big>3) continue;
  auto q=p; for(int x=0;x<19;x++) if(q[x]==p[i]) q[x]=p[13+j]; dA[i]++;dB[j]++;X[s]=i;Y[s]=j; go(s+1,q); dA[i]--;dB[j]--; } }
int main(){ array<int,19> p; iota(p.begin(),p.end(),0); go(0,p); printf("labellings with these degrees %lld\nplace of the node of degree 2: ",tall); for(int i=0;i<13;i++) printf(" %d:%lld",i,anyt[i]); printf("\nthe tree itself:               "); for(int i=0;i<13;i++) printf(" %d:%lld",i,res[i]); puts("");
 const char*L[3]={"12-13 12-14 10-13 11-15 12-17 8-14 9-16 5-13 7-16 4-14 6-17 3-15 3-16 1-15 3-18 2-18 0-17 0-18","12-13 11-13 12-15 12-16 10-15 9-15 7-14 6-14 8-17 3-13 5-16 4-16 1-14 4-18 2-17 1-17 1-18 0-18","12-13 12-14 10-13 11-15 12-17 8-14 9-16 5-13 7-16 4-14 6-17 6-18 2-15 3-17 0-15 0-16 1-18 0-18"};
 for(auto l:L){ stringstream f(l); memset(dA,0,sizeof dA); memset(dB,0,sizeof dB); int x,y,k=0; char c; bool ok=true; while(f>>x>>c>>y){ k++; ok&=(y-x==k)&&x<13&&y>12&&y<19; if(!ok) break; X[k-1]=x;Y[k-1]=18-y; dA[x]++;dB[18-y]++; } ok&=k==18; int r=-1; ok=ok&&isT(r); printf("printed labelling: %s, root on %d\n",ok?"right":"WRONG",r);} }
