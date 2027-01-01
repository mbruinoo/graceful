// Search for paths of k edges that hang at a node numbered p, place a reserved number H
// somewhere on the path, and pay a waiting length t: the k edge lengths are exactly the
// other k-1 new numbers and t.  Usage: gadget k [lo h0 tau delta]
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <set>
#include <string>
using namespace std;
int main(int argc,char**argv){
  int k=atoi(argv[1]);
  double lo=argc>2?atof(argv[2]):0.02, h0=argc>3?atof(argv[3]):0.8, tau=argc>4?atof(argv[4]):0.15, delta=argc>5?atof(argv[5]):0.01;
  // sample points (p,H,t)
  vector<array<double,3>> S;
  for(int i=0;i<40;i++)for(int j=0;j<3;j++)for(int l=0;l<4;l++){
    double p=lo+(1-lo)*(i+0.5137)/40, H=h0+(1-h0)*(j+0.4711)/3, t=lo+(tau-lo)*(l+0.5391)/4;
    S.push_back({p,H,t});}
  int ns=S.size(); long tried=0,good=0; set<vector<int>> seen;
  vector<pair<vector<char>,string>> keep; 
  for(int pi=0;pi<k;pi++){            // H sits at node pi+1
    vector<int> unk; int col[16]; for(int j=0;j<k;j++){ if(j==pi){col[j]=-1;continue;} col[j]=unk.size(); unk.push_back(j);}
    int nu=k-1;
    vector<int> perm(k); for(int i=0;i<k;i++)perm[i]=i;   // symbols 0..k-2 = unknown labels, k-1 = t
    do{
      for(int sg=0;sg<(1<<k);sg++){
        double M[12][16]; int W=nu+3;
        for(int j=0;j<k;j++){
          for(int c=0;c<W;c++)M[j][c]=0;
          // a_j - a_{j-1} - eps*L = 0 ;  unknown columns, then constants p,H,t moved to right side
          if(col[j]>=0)M[j][col[j]]+=1; else M[j][nu+1]-=1;
          if(j==0)M[j][nu+0]+=1; else if(col[j-1]>=0)M[j][col[j-1]]-=1; else M[j][nu+1]+=1;
          double e=(sg>>j&1)?-1:1; int L=perm[j];
          if(L<nu)M[j][L]-=e; else M[j][nu+2]+=e;
        }
        int piv[16]; int r=0; bool isp[16]={0};
        for(int c=0;c<nu&&r<k;c++){
          int best=-1;double bv=1e-7; for(int i=r;i<k;i++)if(fabs(M[i][c])>bv){bv=fabs(M[i][c]);best=i;}
          if(best<0)continue;
          swap(M[best],M[r]); double d=M[r][c]; for(int x=0;x<W;x++)M[r][x]/=d;
          for(int i=0;i<k;i++)if(i!=r&&fabs(M[i][c])>1e-9){double f=M[i][c];for(int x=0;x<W;x++)M[i][x]-=f*M[r][x];}
          piv[r]=c;isp[c]=1;r++;
        }
        tried++;
        bool ok=true; for(int i=r;i<k&&ok;i++)for(int x=nu;x<W;x++)if(fabs(M[i][x])>1e-7){ok=false;break;}
        if(!ok)continue;
        int nf=nu-r; if(nf<1||nf>2)continue;
        int fr[2],m=0; for(int c=0;c<nu;c++)if(!isp[c])fr[m++]=c;
        // a[c] = B[c].(p,H,t) + F[c].u
        double B[16][3]={{0}},F[16][2]={{0}};
        for(int i=0;i<r;i++){int c=piv[i]; for(int x=0;x<3;x++)B[c][x]=M[i][nu+x]; for(int q=0;q<nf;q++)F[c][q]=-M[i][fr[q]];}
        for(int q=0;q<nf;q++)F[fr[q]][q]=1;
        bool dep=true; for(int c=0;c<nu;c++){ if(fabs(F[c][0])<1e-9&&(nf<2||fabs(F[c][1])<1e-9)){dep=false;break;} }
        if(!dep)continue;
        // all forms different, and different from p,H,t
        vector<array<double,5>> forms; for(int c=0;c<nu;c++)forms.push_back({B[c][0],B[c][1],B[c][2],F[c][0],F[c][1]});
        bool distinct=true; for(int a=0;a<nu&&distinct;a++)for(int b=a+1;b<nu;b++){double d=0;for(int x=0;x<5;x++)d+=fabs(forms[a][x]-forms[b][x]);if(d<1e-7){distinct=false;break;}}
        if(!distinct)continue;
        if(nf!=1)continue;   // one free number (two-parameter solutions contain one-parameter ones)
        vector<char> cov(ns,0); int cnt=0;
        for(int s=0;s<ns;s++){
          double ulo=-1e9,uhi=1e9; bool f=true;
          for(int c=0;c<nu;c++){double b=B[c][0]*S[s][0]+B[c][1]*S[s][1]+B[c][2]*S[s][2],a=F[c][0];
            double x=(lo-b)/a,y=(1-b)/a; if(x>y)swap(x,y); ulo=max(ulo,x);uhi=min(uhi,y); if(uhi-ulo<delta){f=false;break;}}
          if(f){cov[s]=1;cnt++;}
        }
        if(!cnt)continue; good++;
        char buf[900];int n=sprintf(buf,"H@%d",pi+1);
        for(int j=0;j<k;j++){ if(j==pi){n+=sprintf(buf+n," | H");continue;} int c=col[j]; n+=sprintf(buf+n," | %gp%+gH%+gt%+gu",B[c][0],B[c][1],B[c][2],F[c][0]);}
        keep.push_back({cov,string(buf)+"  cov="+to_string(cnt)});
        if(keep.size()>200000){ // thin: keep distinct coverage masks
          set<vector<char>> sc; vector<pair<vector<char>,string>> nk; for(auto&z:keep)if(sc.insert(z.first).second)nk.push_back(z); keep.swap(nk);}
      }
    }while(next_permutation(perm.begin(),perm.end()));
  }
  // greedy cover
  vector<char> have(ns,0); int total=0; vector<string> chosen;
  while(total<ns){int bi=-1,bg=0; for(size_t i=0;i<keep.size();i++){int g=0;for(int s=0;s<ns;s++)g+=keep[i].first[s]&&!have[s]; if(g>bg){bg=g;bi=i;}}
    if(bi<0)break; for(int s=0;s<ns;s++)if(keep[bi].first[s]&&!have[s]){have[s]=1;total++;} chosen.push_back(keep[bi].second+"  new="+to_string(bg));}
  printf("k=%d lo=%g h0=%g tau=%g delta=%g: tried %ld, usable %ld, covered %d of %d sample (p,H,t) with %zu formulas\n",k,lo,h0,tau,delta,tried,good,total,ns,chosen.size());
  for(auto&c:chosen)printf("  %s\n",c.c_str());
  if(total<ns){int shown=0;for(int s=0;s<ns&&shown<8;s+=7)if(!have[s]){printf("  missed p=%.3f H=%.3f t=%.3f\n",S[s][0],S[s][1],S[s][2]);shown++;}}
}
