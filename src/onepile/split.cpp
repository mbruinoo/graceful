// A "split" path: k edges from a node numbered p.  It places the reserved number H (the two edges
// at H get long lengths X, Y, which now wait for a node) and leaves two small numbers without an
// edge: where there was one waiting pair (H,t) there are two.  The two neighbours of H must be
// small and scale with one free number (at most d, multiples of it), so that the long lengths lose
// only a little.  Mode 0: t is carried over; mode 1: t is paid on this path.
// Usage: split k [lo h0 tau d].  "covered" counts sample values (p,H,t) served by some formula.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <set>
#include <string>
#include <array>
using namespace std;
int main(int argc,char**argv){
  int k=atoi(argv[1]);
  double lo=argc>2?atof(argv[2]):0.01, h0=argc>3?atof(argv[3]):0.8, tau=argc>4?atof(argv[4]):0.12, d=argc>5?atof(argv[5]):0.24, delta=0.005;
  vector<array<double,3>> S;
  for(int i=0;i<40;i++)for(int j=0;j<3;j++)for(int l=0;l<4;l++){
    double p=lo+(1-lo)*i/39.0, H=h0+(1-h0)*j/2.0, t=lo+(tau-lo)*(l+0.1)/3.2; S.push_back({p,H,t});}
  int ns=S.size(); long tried=0,good=0; vector<pair<vector<char>,string>> keep; set<vector<char>> seenc;
  for(int pi=0;pi<k;pi++){
    int col[16],nu=0; for(int j=0;j<k;j++)col[j]=(j==pi)?-1:nu++;
    for(int e1=(pi>0&&pi<k-1)?pi:k;e1<=pi&&e1+1<k;e1++)for(int e2=e1+1;e2<=e1+1;e2++)
    for(int mode=0;mode<2;mode++)
    for(int v1=0;v1<nu;v1++)for(int v2=(mode?v1+1:-1);v2<(mode?nu:0);v2++){
      vector<int> sym; for(int c=0;c<nu;c++)if(c!=v1&&c!=v2)sym.push_back(c); if(mode)sym.push_back(nu); // nu means t
      if((int)sym.size()!=k-2)continue;
      vector<int> eq; for(int j=0;j<k;j++)if(j!=e1&&j!=e2)eq.push_back(j);
      sort(sym.begin(),sym.end());
      do{
        for(int sg=0;sg<(1<<(k-2));sg++){
          double M[12][16]; int W=nu+3,R=k-2;
          auto node=[&](int j,double s,double*row){ // add s * (number of path node j), j=-1 is p
            if(j<0)row[nu+0]-=s; else if(col[j]>=0)row[col[j]]+=s; else row[nu+1]-=s; };
          for(int q=0;q<R;q++){ for(int c=0;c<W;c++)M[q][c]=0; int j=eq[q]; node(j,1,M[q]); node(j-1,-1,M[q]);
            double e=(sg>>q&1)?-1:1; int L=sym[q]; if(L<nu)M[q][L]-=e; else M[q][nu+2]+=e; }
          int piv[16]; int r=0; bool isp[16]={0};
          for(int c=0;c<nu&&r<R;c++){ int best=-1;double bv=1e-7; for(int i=r;i<R;i++)if(fabs(M[i][c])>bv){bv=fabs(M[i][c]);best=i;}
            if(best<0)continue; swap(M[best],M[r]); double dd=M[r][c]; for(int x=0;x<W;x++)M[r][x]/=dd;
            for(int i=0;i<R;i++)if(i!=r&&fabs(M[i][c])>1e-9){double f=M[i][c];for(int x=0;x<W;x++)M[i][x]-=f*M[r][x];}
            piv[r]=c;isp[c]=1;r++; }
          tried++;
          bool ok=true; for(int i=r;i<R&&ok;i++)for(int x=nu;x<W;x++)if(fabs(M[i][x])>1e-7){ok=false;break;}
          if(!ok||nu-r!=1)continue;
          int fr=0; for(int c=0;c<nu;c++)if(!isp[c])fr=c;
          double B[16][3]={{0}},F[16]={0};
          for(int i=0;i<r;i++){int c=piv[i]; for(int x=0;x<3;x++)B[c][x]=M[i][nu+x]; F[c]=-M[i][fr];} F[fr]=1;
          bool dep=true; for(int c=0;c<nu;c++)if(fabs(F[c])<1e-9){dep=false;break;} if(!dep)continue;
          // forms: numbers a_c, and the two long lengths as signed differences
          double Q[2][4]; int es[2]={e1,e2};
          for(int z=0;z<2;z++){ int j=es[z]; for(int x=0;x<4;x++)Q[z][x]=0;
            auto add=[&](int n,double s){ if(n<0)Q[z][0]+=s; else if(col[n]<0)Q[z][1]+=s; else {for(int x=0;x<3;x++)Q[z][x]+=s*B[col[n]][x]; Q[z][3]+=s*F[col[n]];}}; add(j,1); add(j-1,-1); }
          vector<array<double,4>> forms; for(int c=0;c<nu;c++)forms.push_back({B[c][0],B[c][1],B[c][2],F[c]});
          bool distinct=true; for(int a=0;a<nu&&distinct;a++)for(int b=a+1;b<nu;b++){double s=0;for(int x=0;x<4;x++)s+=fabs(forms[a][x]-forms[b][x]);if(s<1e-7){distinct=false;break;}}
          if(!distinct)continue;
          { int c1=col[pi-1],c2=col[pi+1];
            if(fabs(B[c1][1])>1e-9||fabs(B[c2][1])>1e-9) continue;
            if(fabs(B[c1][0]*F[c2]-B[c2][0]*F[c1])>1e-9) continue; }
          vector<char> cov(ns,0); int cnt=0; 
          for(int s=0;s<ns;s++){ bool any=false;
            for(int sg1=-1;sg1<=1&&!any;sg1+=2)for(int sg2=-1;sg2<=1&&!any;sg2+=2){
              double ulo=-1e9,uhi=1e9;
              auto cons=[&](double b,double a,double l,double h){ if(fabs(a)<1e-9){ if(b<l||b>h){ulo=1;uhi=0;} return;} double x=(l-b)/a,y=(h-b)/a; if(x>y)swap(x,y); ulo=max(ulo,x);uhi=min(uhi,y);};
              for(int c=0;c<nu;c++){ double b=B[c][0]*S[s][0]+B[c][1]*S[s][1]+B[c][2]*S[s][2]; cons(b,F[c],lo,(col[pi-1]==c||col[pi+1]==c)?d:(c==v1||c==v2)?tau:1); }
              for(int z=0;z<2;z++){int g=z?sg2:sg1; double b=Q[z][0]*S[s][0]+Q[z][1]*S[s][1]+Q[z][2]*S[s][2]; cons(g*b,g*Q[z][3],0,1);}
              if(uhi-ulo>=delta)any=true;
            }
            if(any){cov[s]=1;cnt++;} }
          if(!cnt)continue; good++;
          if(!seenc.insert(cov).second)continue;
          char buf[900];int n=sprintf(buf,"H@%d long-edges %d,%d unpaid",pi+1,e1+1,e2+1);
          for(int j=0;j<k;j++){ if(j==pi){n+=sprintf(buf+n," | H");continue;} int c=col[j]; n+=sprintf(buf+n," | %s%gp%+gH%+gt%+gu",(c==v1||c==v2)?"v:":"",B[c][0],B[c][1],B[c][2],F[c]);}
          keep.push_back({cov,string(buf)+"  cov="+to_string(cnt)});
        }
      }while(next_permutation(sym.begin(),sym.end()));
    }
  }
  vector<char> have(ns,0); int total=0; vector<string> chosen;
  while(total<ns){int bi=-1,bg=0; for(size_t i=0;i<keep.size();i++){int g=0;for(int s=0;s<ns;s++)g+=keep[i].first[s]&&!have[s]; if(g>bg){bg=g;bi=i;}}
    if(bi<0)break; for(int s=0;s<ns;s++)if(keep[bi].first[s]&&!have[s]){have[s]=1;total++;} chosen.push_back(keep[bi].second+"  new="+to_string(bg));}
  printf("split k=%d lo=%g h0=%g tau=%g d=%g: tried %ld, usable %ld, covered %d of %d with %zu formulas\n",k,lo,h0,tau,d,tried,good,total,ns,chosen.size());
  for(auto&c:chosen)printf("  %s\n",c.c_str());
  if(total<ns){int shown=0;for(int s=0;s<ns&&shown<6;s+=11)if(!have[s]){printf("  missed p=%.3f H=%.3f t=%.3f\n",S[s][0],S[s][1],S[s][2]);shown++;}}
}
