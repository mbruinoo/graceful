// Hunt for three bad cuts of one parity (Cut lemma of the B file, section 3), and test "free outer ends".
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <random>
#include <vector>
#include "excl.h"
using namespace std;
typedef unsigned char u8;
static mt19937_64 R;
static int rn(int n){return R()%n;}
static void gen(vector<u8>&s,int e){
  s.clear();
  while((int)s.size()<e){
    int t=rn(10), len=1+rn(t<6?16:3);
    if(t<3){int mono=rn(3); for(int i=0;i<len;i++) s.push_back(mono==0?1:mono==1?3:(rn(2)?1:3));}
    else if(t<6){int ph=rn(2); for(int i=0;i<len;i++) s.push_back(((i+ph)&1)?2:0);}
    else for(int i=0;i<len;i++) s.push_back(rn(4));
  }
  s.resize(e);
  if(rn(2)){ static const u8 E[6][2]={{2,1},{0,0},{1,0},{3,0},{0,2},{1,1}}; int i=rn(6); s[e-2]=E[i][0]; s[e-1]=E[i][1]; }
  if(rn(3)==0) s[rn(e)]=rn(4);
}
static long long evals=0;
// bad(k) for a given side; pre = letters before side letter 1 (the short piece), nearest last
static bool badcut(const vector<u8>&S,int k,int h,const vector<vector<pair<int,vector<u8>>>>&Ms,const int*usel,int nu){
  int e=S.size(); const u8*Y=S.data()+k; int LY=e-k;
  int sizeY[2]={0,0}; (void)sizeY;
  int8_t ym[64]; memset(ym,-1,sizeof ym);
  auto yex=[&](int p)->bool{ // both outer places excluded
    if(ym[p]<0){int a=p>=5?1:5; evals++; ym[p]= excluded(Y,LY,p,false,a,false)&&excluded(Y,LY,p,false,a+1,false);}
    return ym[p];
  };
  for(auto&grp:Ms) for(auto&m:grp){
    const u8*M=m.second.data(); int LM=m.second.size();
    static const int FP[6]={0,1,2,0,1,2}; static const bool FT[6]={0,0,0,1,1,1};
    for(int f=0;f<6;f++) for(int d=1;d<=6;d++){
      bool xm[2]; for(int j=0;j<2;j++){evals++; xm[j]=excluded(M,LM,FP[f],FT[f],d+j,true);}
      for(int ui=0;ui<nu;ui++){
        int u=usel[ui];
        bool b0 = xm[0]||yex(d+u), b1= xm[1]||yex(d+u+1);
        if(b0&&b1) return true;
      }
    }
  }
  return false;
}
int main(int argc,char**argv){
  long long N=argc>1?atoll(argv[1]):100000; R.seed(argc>2?atoi(argv[2]):1);
  int hist[8]={0}; long long sides=0, stiffskipped=0, freebad=0, freetests=0, unt=0;
  const int usel[10]={0,1,2,3,4,5,6,7,10,13};
  vector<u8>S; vector<u8> best; 
  for(long long it=0;it<N;){
    int h = rn(3)==0 ? 3 : (rn(2)? 1+rn(3) : 3+rn(21));
    int e = h+14+rn(30); if(e>60) e=60;
    gen(S,e);
    if(!classD(S.data(),e)) continue;
    if(stiff(S.data(),e,h)){stiffskipped++;continue;}
    it++; sides++;
    // short piece letters and M starts
    vector<u8> pre; for(int i=0;i<4;i++) pre.push_back(rn(4));
    // free outer ends: whole side, with and without v-hat
    if(h==3 && nodes(S.data(),e)>=50){
      for(int with=0;with<2;with++){
        vector<u8> w; if(with) w.push_back(rn(4)); w.insert(w.end(),S.begin(),S.end());
        if(!classD(w.data(),w.size())) continue;
        for(int top=0;top<2;top++) for(int p=0;p<12;p++){ freetests++; int a=p>=5?1:5;
          if(excluded(w.data(),w.size(),p,top,a,top)&&excluded(w.data(),w.size(),p,top,a+1,top)) freebad++; }
      }
    }
    for(int par=0;par<2;par++){
      int nb=0; int which[64];
      for(int k=h+4;k<e;k++){
        if((k&1)!=par) continue;
        if(nodes(S.data()+k,e-k)<26) break;
        // M = some letters before the side + side letters 1..k (s<=1), or side letters s..k with s+3<=h+1
        vector<vector<pair<int,vector<u8>>>> Ms(1);
        for(int s=1-3; s<=h-2; s+= (s<1?1:1+rn(3))){
          vector<u8> M; if(s<1){ for(int i=4-(1-s);i<4;i++) M.push_back(pre[i]); M.insert(M.end(),S.begin(),S.begin()+k);} else M.assign(S.begin()+s-1,S.begin()+k);
          if(nodes(M.data(),M.size())<26 || !classD(M.data(),M.size())) continue;
          Ms[0].push_back({s,M});
        }
        if(Ms[0].empty()) continue;
        if(badcut(S,k,h,Ms,usel,10)) which[nb++]=k;
      }
      hist[nb<7?nb:7]++;
      if(nb>=3){ printf("THREE h=%d par=%d side:",h,par); for(int c:S)printf("%d",c); printf(" bad:"); for(int i=0;i<nb;i++)printf(" %d",which[i]); printf("\n"); if(hist[3]+hist[4]>20) goto done; }
    }
  }
 done:
  printf("sides %lld (stiff skipped %lld); bad cuts per side and parity: 0:%d 1:%d 2:%d 3+:%d; free-outer-end tests %lld, failures %lld; evals %lld\n",sides,stiffskipped,hist[0],hist[1],hist[2],hist[3]+hist[4]+hist[5]+hist[6]+hist[7],freetests,freebad,evals);
}
