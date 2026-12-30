// Referee's own exhaustive A-cordiality decider for two stars (written without reading the writer's programs).
// Tree: centres x,y with degrees d1,d2; mid=0: edge xy; mid=1: x-w-y.
// Only symmetry used: translation (f(x)=0) and leaves of one centre taken in non-decreasing order.
#include <bits/stdc++.h>
using namespace std;
int k,e; vector<int> mo; int add[64][64];
struct S{
 int nc[64],ec[64],nq,nr,eq,er,nh,eh; long long steps,lim;
 int d1,d2,mid,a,b,w; vector<int> L,M; int l1,l2;
 bool np(int v){int cap=nq+(nr>0);if(nc[v]>=cap)return false;if(nr&&nc[v]+1>nq){if(nh>=nr)return false;nh++;}nc[v]++;return true;}
 void nm(int v){if(nr&&nc[v]>nq)nh--;nc[v]--;}
 bool ep(int v){int cap=eq+(er>0);if(ec[v]>=cap)return false;if(er&&ec[v]+1>eq){if(eh>=er)return false;eh++;}ec[v]++;return true;}
 void em(int v){if(er&&ec[v]>eq)eh--;ec[v]--;}
 int res;
 int leaf(int i,int from){
  if(i==l1+l2)return 1;
  if(++steps>lim)return -1;
  if(i==l1)from=0;
  int c=i<l1?a:b;
  for(int v=from;v<k;v++){ if(!np(v))continue; int s=add[c][v]; if(!ep(s)){nm(v);continue;}
   (i<l1?L:M).push_back(v); int r=leaf(i+1,v); if(r)return r; (i<l1?L:M).pop_back(); em(s);nm(v);}
  return 0;
 }
 int run(){
  int n=d1+d2+mid, m=n-1; nq=n/k;nr=n%k;eq=m/k;er=m%k;
  l1=d1-1;l2=d2-1; steps=0;
  for(int bb=0;bb<k;bb++)for(int ww=0;ww<(mid?k:1);ww++){
   memset(nc,0,sizeof nc);memset(ec,0,sizeof ec);nh=eh=0;L.clear();M.clear();a=0;b=bb;w=ww;
   if(!np(a)||!np(b))continue;
   if(mid){ if(!np(w))continue; if(!ep(add[a][w])||!ep(add[w][b]))continue;} else {if(!ep(add[a][b]))continue;}
   int r=leaf(0,0); if(r)return r;
  }
  return 0;
 }
 // independent check of a found labelling
 bool verify(){vector<int>N(k),E(k);N[a]++;N[b]++;for(int v:L){N[v]++;E[add[a][v]]++;}for(int v:M){N[v]++;E[add[b][v]]++;}
  if(mid){N[w]++;E[add[a][w]]++;E[add[b][w]]++;}else E[add[a][b]]++;
  auto ok=[&](vector<int>&c){return *max_element(c.begin(),c.end())-*min_element(c.begin(),c.end())<=1;};
  return ok(N)&&ok(E)&&(int)L.size()==d1-1&&(int)M.size()==d2-1;}
};
int main(int argc,char**argv){
 long long lim=atoll(argv[1]); int minn=atoi(argv[2]),maxn=atoi(argv[3]); // sizes n = k+minn .. k+maxn
 k=1;for(int i=4;i<argc;i++){mo.push_back(atoi(argv[i]));k*=mo.back();}
 e=1;for(int m:mo)e=lcm(e,m);
 auto enc=[&](int x){vector<int>r;for(int m:mo){r.push_back(x%m);x/=m;}return r;};
 for(int i=0;i<k;i++)for(int j=0;j<k;j++){auto p=enc(i),q=enc(j);int c=0,mu=1;for(size_t t=0;t<mo.size();t++){c+=((p[t]+q[t])%mo[t])*mu;mu*=mo[t];}add[i][j]=c;}
 string G;for(int m:mo)G+="Z"+to_string(m)+(string)".";
 for(int off=minn;off<=maxn;off++)for(int mid=0;mid<2;mid++){int n=k+off;if(n<2)continue;
  int no_div=0,no_non=0,yes_div=0,yes_non=0,und_div=0,und_non=0;string nl,dl;
  int sum=n-mid;
  for(int d1=1;d1<=sum/2;d1++){int d2=sum-d1; S s;s.d1=d1;s.d2=d2;s.mid=mid;s.lim=lim;int r=s.run();
   if(r==1&&!s.verify()){puts("BAD WITNESS");return 1;}
   bool div=d1%e==0&&d2%e==0; string p="("+to_string(d1)+","+to_string(d2)+")";
   if(r==0){(div?no_div:no_non)++;nl+=p+(div?"e ":" ");} else if(r==1)(div?yes_div:yes_non)++; else {(div?und_div:und_non)++;dl+=p+(div?"e ":" ");}
  }
  printf("%s k=%d e=%d n=k%+d %s | e|d: NO %d yes %d und %d | other: NO %d yes %d und %d | NO: %s| und: %s\n",G.c_str(),k,e,off,mid?"middle":"direct",no_div,yes_div,und_div,no_non,yes_non,und_non,nl.c_str(),dl.c_str());fflush(stdout);
 }
}
