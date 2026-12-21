// Fast wrap scan (see wscan.py): core = outside-in zigzag of (H, w, p1..pk) with H = A or B (or none) on core slot 0, the other
// hub and NX x's, NY y's inserted anywhere in the core; wrapped by the outside-in zigzag of p_{k+1}..p_L.
// Prints graceful lines that have two compatible ports (checked by inserting xxxyyy, yyyxxx, xyxyxy as in pcs.cpp).
// usage: [U1LEFT=1] ./wscan2 L NX NY   (U1LEFT: p_{k+1} on the far left end instead of the far right;
//        FULL=1: the hub and leaves may go anywhere in the line, not only inside the core)
#include "ports.h"
int L,NX,NY,U1LEFT=0,FULL=0; vector<int> par; vector<string> nm; int nV;
bool compat(const vector<int>& line){ int m=line.size(); int hA=-1,hB=-1; for(int i=0;i<m;i++){ if(line[i]==0)hA=i; if(line[i]==1)hB=i; }
  for(int gA=0;gA<=m;gA++) if(isPort(line,par,gA,hA)) for(int gB=0;gB<=m;gB++) if(gB!=gA && isPort(line,par,gB,hB)){
    // simulate words
    bool ok=true; for(string w: {string("xxxyyy"),string("yyyxxx"),string("xyxyxy")}){ vector<int> ln=line; vector<int> pr=par; int a=gA,b=gB;
      for(char c:w){ int hub=c=='x'?0:1; int g=c=='x'?a:b; int h=find(ln.begin(),ln.end(),hub)-ln.begin(); if(!isPort(ln,pr,g,h)){ok=false;break;}
        int v=pr.size(); pr.push_back(hub); ln.insert(ln.begin()+g,v); if(c=='x'){ a = g<=h? g: g+1; if(b>g) b++; } else { b = g<=h? g: g+1; if(a>g) a++; }
        if(!gracefulL(ln,pr)){ok=false;break;} } if(!ok) break; }
    if(ok) return true; }
  return false; }
int main(int argc,char**argv){ L=atoi(argv[1]); NX=atoi(argv[2]); NY=atoi(argv[3]); if(getenv("U1LEFT")) U1LEFT=1; if(getenv("FULL")) FULL=1;
  // ids: A0 B1 w2 p_i=2+i, x's, y's
  nV=3+L+NX+NY; par.assign(nV,-1); nm.resize(nV); nm[0]="A"; nm[1]="B"; nm[2]="w"; par[0]=2; par[1]=2;
  for(int i=1;i<=L;i++){ nm[2+i]="p"+to_string(i); par[2+i]= i==1?2:1+i; }
  for(int j=0;j<NX;j++){ nm[3+L+j]="x"; par[3+L+j]=0; } for(int j=0;j<NY;j++){ nm[3+L+NX+j]="y"; par[3+L+NX+j]=1; }
  long hits=0;
  for(int k=1;k<=L;k++) for(int H=0;H<3;H++){
    vector<int> names; if(H<2) names.push_back(H); names.push_back(2); for(int i=1;i<=k;i++) names.push_back(2+i); int M=names.size(); vector<int> Z(M); int l=0,r=M-1;
    for(int i=0;i<M;i++){ if(i%2==0) Z[l++]=names[i]; else Z[r--]=names[i]; }
    vector<int> items; if(H<2) items.push_back(1-H); else { items.push_back(0); items.push_back(1); } for(int j=0;j<NX;j++) items.push_back(3+L+j); for(int j=0;j<NY;j++) items.push_back(3+L+NX+j);
    int s=items.size(); int c=M+s;
    // wrap
    int t=L-k; vector<int> left,right; for(int i=0;i<t;i++){ int v=2+k+1+i; if((i%2==0)!=(bool)U1LEFT) right.insert(right.begin(),v); else left.push_back(v); }
    // choose slots in core for the items: an assignment of a sequence of item labels to increasing core slots
    vector<int> sl(s); function<void(int,int)> rec;
    vector<int> perm=items; sort(perm.begin(),perm.end());
    do { // skip permutations that reorder interchangeable leaves
      bool canon=true; for(int i=0;i+1<s;i++) for(int j=i+1;j<s;j++) if(par[perm[i]]==par[perm[j]] && perm[i]>=3+L && perm[j]>=3+L && perm[i]>perm[j]) canon=false;
      if(!canon) continue;
      rec=[&](int i,int from){ if(i==s){ vector<int> base=left; base.insert(base.end(),Z.begin(),Z.end()); base.insert(base.end(),right.begin(),right.end());
          int off = FULL? 0: (int)left.size(); vector<int> line; int bi=0,ii=0; int tot=base.size()+s;
          for(int q=0;q<tot;q++){ if(ii<s && sl[ii]+off==q) line.push_back(perm[ii++]); else line.push_back(base[bi++]); }
          if(gracefulL(line,par) && compat(line)){ hits++; printf("k=%d H=%s: ",k,H<2?nm[H].c_str():"-"); for(int v:line) printf("%s ",nm[v].c_str()); printf("\n"); }
          return; }
        int lim = FULL? (int)(left.size()+Z.size()+right.size())+s : c;
        for(int q=from;q<lim;q++){ sl[i]=q; rec(i+1,q+1); } };
      rec(0,0);
    } while(next_permutation(perm.begin(),perm.end()));
  }
  fprintf(stderr,"L=%d NX=%d NY=%d: %ld two-port wrap lines\n",L,NX,NY,hits); }
