// The recipe of DISTINCT.md section 2, run on real trees (greedy matching replaces the cited theorem).
// usage: distinct family n h m K kstar theta rho qsmall seed   -> one line; exits 1 if a structural assertion fails
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef vector<int> vi;
mt19937_64 rng; ll rnd(ll k){return (ll)(rng()%(unsigned long long)k);} double U(){return (rng()>>11)*0x1.0p-53;}
#define REQ(c) do{ if(!(c)){ printf("ASSERT FAILED line %d: %s\n",__LINE__,#c); exit(1);} }while(0)
vi parentOf(string f,int n){ vi p(n,-1); // node 0 = root, parents earlier
 if(f=="path") for(int i=1;i<n;i++)p[i]=i-1;
 else if(f=="binary") for(int i=1;i<n;i++)p[i]=(i-1)/2;
 else if(f=="recursive") for(int i=1;i<n;i++)p[i]=rnd(i);
 else if(f=="rbinary"){ vi s={0,0}; for(int i=1;i<n;i++){int k=rnd(s.size());p[i]=s[k];s[k]=s.back();s.pop_back();s.push_back(i);s.push_back(i);} }
 else if(f=="hubs"){ // 5 joined hubs, random small branches of 1..9 nodes
  int i=1; for(;i<5;i++)p[i]=i-1;
  while(i<n){int s=1+rnd(9),r=i; p[i++]=min((int)rnd(5),(int)rnd(5)); for(int k=1;k<s&&i<n;k++,i++)p[i]=r+rnd(i-r);} }
 else if(f=="pref"){ vi e={0}; for(int i=1;i<n;i++){int q=e[rnd(e.size())];p[i]=q;e.push_back(q);e.push_back(i);} }
 else if(f=="star") for(int i=1;i<n;i++)p[i]=0;
 else {puts("family?");exit(2);} return p;}
int main(int c,char**v){ string fam=v[1]; int n=atoi(v[2]),h=atoi(v[3]),m=atoi(v[4]),K=atoi(v[5]),ks=atoi(v[6]); double th=atof(v[7]),rho=atof(v[8]); int small=atoi(v[9]); rng.seed(atoi(v[10]));
 vi p=parentOf(fam,n); vi topo(n); 
 // cut nodes, then closure under "lowest common ancestor", with the root
 vi rest(n,1); vector<char> S(n,0); for(int i=n-1;i>=0;i--){ if(rest[i]>h||i==0)S[i]=1; else rest[p[i]]+=rest[i]; }
 auto closure=[&](vector<char>&A){ vi cnt(n,0); A[0]=1; for(int i=n-1;i>0;i--){ if(cnt[i]>=2)A[i]=1; if(A[i]||cnt[i])cnt[p[i]]++; } };
 closure(S);
 vi depth(n,-1),top(n,-1),tail(n,-1),size(n,0),kids(n,0); 
 for(int i=1;i<n;i++) if(!S[i]){ if(S[p[i]]){depth[i]=0;top[i]=i;kids[p[i]]++;} else {depth[i]=depth[p[i]]+1;top[i]=top[p[i]];} size[top[i]]++; REQ(size[top[i]]<=h);}
 { vi low(n,0); for(int i=1;i<n;i++) if(S[i]&&!S[p[i]]){ REQ(tail[p[i]]<0); tail[p[i]]=i; REQ(++low[top[p[i]]]<=1);} }   // at most one lower hub per piece
 vector<char> Hi(n,0); int nh=0,ns=0; for(int i=0;i<n;i++) if(S[i]&&kids[i]>=ks)Hi[i]=1; bool any=count(Hi.begin(),Hi.end(),1)>0; if(any)closure(Hi);
 for(int i=0;i<n;i++){ REQ(!Hi[i]||S[i]); nh+=Hi[i]; ns+=S[i]; }
 // rounds: 0 = roots at high hubs, 1 = roots at low hubs, 1+d = depth d
 int J=2; vi rd(n,-1); for(int i=1;i<n;i++) if(!S[i]){ rd[i]= depth[i]? 1+depth[i] : (Hi[p[i]]?0:1); J=max(J,rd[i]+1);} 
 vi cnt(J,0); vector<vi> R(J); for(int i=1;i<n;i++) if(rd[i]>=0){cnt[rd[i]]++;R[rd[i]].push_back(i);}
 int ZH=nh?(int)(5*nh/rho)+4:0; int Z=ZH+(int)(5*(ns-nh)/rho)+4; if(ns<=2&&ks>n)Z=ZH+4;
 ll np=n-ns; ll M0=(ll)((1+th)*np/(1-2*rho))+1; int B=(M0+m-1)/m; 
 int g=max(1,min(B,(int)sqrt((double)B*max(1,ZH)))); if(nh){B=(B+g-1)/g*g;} int M=m*B, Top=Z+M;
 vector<double> q(J+2); vi good(J); for(int j=0;j<J;j++){good[j]=cnt[j]>=small; q[j]=good[j]?(1+th)*cnt[j]/M:0;} 
 const int RES=J, HUB=J+1, NONE=J+2; q[J]=q[J+1]=rho; double sum=0; for(double x:q)sum+=x; REQ(sum<=1+1e-9);
 auto draw=[&](double skip0){ double u=U(); if(!skip0){ } else u=u*(1-q[0])+q[0]; for(int j=0;j<=J+1;j++){ if(u<q[j])return j; u-=q[j]; } return NONE; };
 vi X(Top,NONE),D(Top,NONE); for(int x=Z;x<Top;x++)X[x]=draw(0);
 for(int d=1;d<Z;d++){ D[d]= U()<q[0]?NONE:draw(1); } if(!nh||!good[0]) for(int d=1;d<Top;d++) D[d]= U()<q[0]?NONE:draw(1);
 vector<char> usedL(Top,0),usedD(Top,0); vi lab(n,-1); 
 // hubs: high ones in [0,ZH), low ones in [ZH,Z); hub-hub lengths distinct and in the reserve
  vector<vi> ch(n); for(int i=1;i<n;i++) if(S[i]&&S[p[i]])ch[p[i]].push_back(i);
 for(int pass=0;pass<2;pass++) for(int i=0;i<n;i++) if(S[i]&&(int)(!Hi[i])==pass){ vi nb; if(i&&S[p[i]]&&lab[p[i]]>=0)nb.push_back(lab[p[i]]); for(int k:ch[i]) if(lab[k]>=0)nb.push_back(lab[k]); REQ(nb.size()<=2);
   int a=pass?ZH:0,b=pass?Z:ZH; bool ok=false; int st=rnd(b-a); for(int t=0;t<b-a&&!ok;t++){ int x=a+(st+t)%(b-a); if(usedL[x])continue; ok=true; int d0=-1; for(int y:nb){int d=abs(x-y); if(D[d]!=HUB||usedD[d]||d==d0)ok=false; d0=d;} if(ok){usedL[x]=1;lab[i]=x;for(int y:nb)usedD[abs(x-y)]=1;} }
   if(!ok){puts("hub placement failed");return 3;} }
 // micro-intervals and the matched length classes for round 0
 vi owner; if(nh&&good[0]){ int per=B/g; vi hs; ll kap=0; for(int i=0;i<n;i++) if(Hi[i]){hs.push_back(i);kap+=kids[i];}
   vi a; for(int s:hs) for(int t=0;t<(ll)per*kids[s]/kap;t++)a.push_back(s); int big=hs[0]; for(int s:hs) if(kids[s]>kids[big])big=s; while((int)a.size()<per)a.push_back(big); 
   for(int b=0;b<m;b++){shuffle(a.begin(),a.end(),rng);owner.insert(owner.end(),a.begin(),a.end());}
   vi hit(Top,0); for(int d=Z;d<Top;d++){ int t=(d-Z)/g; int e=d+lab[owner[t]]; bool in=e<Top&&(e-Z)/g==t; if(in){ REQ(!hit[e]++); D[d]= X[e]==0?0:draw(1);} else D[d]= U()<q[0]?NONE:draw(1); } }
 vector<vi> Xs((J+1)*m); for(int x=Z;x<Top;x++) if(X[x]<=J)Xs[X[x]*m+(x-Z)/B].push_back(x);
 vi blk(n,-1); vector<char> served(n,0); ll special=0,unm=0,fail=0,matched=0;  
 auto put=[&](int i,int x){lab[i]=x;REQ(!usedL[x]);usedL[x]=1;blk[i]=(x-Z)/B;};
 for(int j=0;j<J;j++){ shuffle(R[j].begin(),R[j].end(),rng); vector<int> later; 
  for(int i:R[j]){ int y=lab[p[i]]; bool sp=!good[j]||tail[i]>=0; int b,a=blk[p[i]];
   if(depth[i]==0)b=rnd(m); else { bool E=a<K||a>m-1-K||abs(m-1-2*a)<=K; if(E)sp=true; b=m-1-a-K+rnd(2*K+1); if(!E)REQ(b>=0&&b<m&&b!=a);}
   if(sp){special++;later.push_back(i);continue;}
   vi&A=Xs[j*m+b]; bool ok=false; int s=A.size(); 
   // greedy: try from a random place; matched entries are removed
   if(s){int st=rnd(s); for(int t=0;t<s&&!ok;t++){ int k=(st+t)%s,x=A[k],d=abs(x-y); if(j==0&&owner[(x-Z)/g]!=p[i])continue; if(j==0&&(d<Z||(d-Z)/g!=(x-Z)/g))continue; if(j==0)REQ(D[d]==0&&!usedD[d]); if(D[d]!=j||usedD[d])continue; ok=true; put(i,x);usedD[d]=1;A[k]=A.back();A.pop_back(); }}
   if(ok){matched++;served[i]=1;} else {unm++;later.push_back(i);} }
  for(int i:later){ int y=lab[p[i]],y2=tail[i]>=0?lab[tail[i]]:-1; bool ok=false; for(int tr=0;tr<1&&!ok;tr++){ vi&A=Xs[RES*m+rnd(m)]; int s=A.size(); if(!s)break; int st=rnd(s); for(int t=0;t<s&&!ok;t++){int k=(st+t)%s,x=A[k],d=abs(x-y),e=y2>=0?abs(x-y2):0; if(D[d]!=RES||usedD[d])continue; if(y2>=0&&(D[e]!=RES||usedD[e]||e==d))continue; ok=true;put(i,x);usedD[d]=1;if(y2>=0)usedD[e]=1;A[k]=A.back();A.pop_back();}}
   if(!ok){ fail++; // no room: any free number, lengths may repeat
     for(;;){int x=Z+rnd(M); if(!usedL[x]&&(X[x]==NONE||X[x]<j)){put(i,x);break;}} } }
 }
 if(c>11){ int want=atoi(v[11]); vi sv(n,0); for(int i=1;i<n;i++) if(!S[i])sv[top[i]]+=served[i]; // first piece of that size with every node served
  for(int i=1;i<n;i++) if(!S[i]&&depth[i]==0&&size[i]==want&&sv[i]==want){ printf("PIECE B=%d Z=%d m=%d hub=%d\n",B,Z,m,lab[p[i]]); for(int k=i;k<n;k++) if(!S[k]&&top[k]==i) printf("node %d parent %d label %d parentlabel %d depth %d\n",k,p[k],lab[k],lab[p[k]],depth[k]); break; } }
 // recount from scratch
 vector<char> sl(Top,0),sd(Top,0); ll dist=0; for(int i=0;i<n;i++){REQ(lab[i]>=0&&lab[i]<Top&&!sl[lab[i]]);sl[lab[i]]=1; if(i){int d=abs(lab[i]-lab[p[i]]);REQ(d>0);dist+=!sd[d];sd[d]=1;}}
 if(!fail)REQ(dist==n-1);
 printf("%-9s n=%d hubs=%d high=%d rounds=%d matched=%.4f by_design=%.4f unmatched=%.4f no_room=%lld numbers/n=%.4f distinct=%lld of %d%s\n",fam.c_str(),n,ns,nh,J,matched/(double)n,special/(double)n,unm/(double)n,fail,Top/(double)n,dist,n-1,dist==n-1?"  ALL DIFFERENT":"");
}
