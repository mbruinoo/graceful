// C++ version of layers.py: the path (w, p1..pL) cut into 3 pieces, each a zigzag on one layer (layers nest from
// the outside in; the innermost is a block), each inside-out or outside-in, starting left or right; A, B and NX x's,
// NY y's go into the 4 gaps between layers in any order. Prints graceful lines with two compatible ports.
// usage: ./layers L NX NY [P]   P = number of pieces (2 or 3, default 3)
#include "ports.h"
int L,NX,NY,NP; vector<int> par; vector<string> nm; long hits=0; set<vector<int>> seen;
bool compat(const vector<int>& line){ int m=line.size(); int hA=-1,hB=-1; for(int i=0;i<m;i++){ if(line[i]==0)hA=i; if(line[i]==1)hB=i; }
  for(int gA=0;gA<=m;gA++) if(isPort(line,par,gA,hA)) for(int gB=0;gB<=m;gB++) if(gB!=gA && isPort(line,par,gB,hB)){
    bool ok=true; for(string w: {string("xxxyyy"),string("yyyxxx"),string("xyxyxy")}){ vector<int> ln=line; vector<int> pr=par; int a=gA,b=gB;
      for(char c:w){ int hub=c=='x'?0:1; int g=c=='x'?a:b; int h=find(ln.begin(),ln.end(),hub)-ln.begin(); if(!isPort(ln,pr,g,h)){ok=false;break;}
        int v=pr.size(); pr.push_back(hub); ln.insert(ln.begin()+g,v); if(c=='x'){ a = g<=h? g: g+1; if(b>g) b++; } else { b = g<=h? g: g+1; if(a>g) a++; }
        if(!gracefulL(ln,pr)){ok=false;break;} } if(!ok) break; }
    if(ok) return true; }
  return false; }
void parts(const vector<int>& nmz, bool io, bool fl, vector<int>& Lp, vector<int>& Rp){ Lp.clear(); Rp.clear();
  for(int i=0;i<(int)nmz.size();i++){ bool left=((i%2==0)==fl); int v=nmz[i];
    if(io){ if(left) Lp.insert(Lp.begin(),v); else Rp.push_back(v); } else { if(left) Lp.push_back(v); else Rp.insert(Rp.begin(),v); } } }
vector<int> blockz(const vector<int>& nmz, bool io, bool fl){ int f=nmz.size(); vector<int> out(f,-1); if(!f) return out;
  if(io){ int c= fl? f/2 : (f-1)/2; out[c]=nmz[0]; int l=c-1,r=c+1; for(int i=1;i<f;i++){ if(((i-1)%2==0)==fl) out[l--]=nmz[i]; else out[r++]=nmz[i]; } }
  else { int l=0,r=f-1; for(int i=0;i<f;i++){ if((i%2==0)==fl) out[l++]=nmz[i]; else out[r--]=nmz[i]; } }
  return out; }
int main(int argc,char**argv){ L=atoi(argv[1]); NX=atoi(argv[2]); NY=atoi(argv[3]); NP=argc>4?atoi(argv[4]):3;
  int n=3+L+NX+NY; par.assign(n,-1); nm.resize(n); nm[0]="A"; nm[1]="B"; nm[2]="w"; par[0]=2; par[1]=2;
  for(int i=1;i<=L;i++){ nm[2+i]="p"+to_string(i); par[2+i]= i==1?2:1+i; }
  for(int j=0;j<NX;j++){ nm[3+L+j]="x"; par[3+L+j]=0; } for(int j=0;j<NY;j++){ nm[3+L+NX+j]="y"; par[3+L+NX+j]=1; }
  vector<int> P; for(int i=0;i<=L;i++) P.push_back(2+i);
  vector<int> items={0,1}; for(int j=0;j<NX;j++) items.push_back(3+L+j); for(int j=0;j<NY;j++) items.push_back(3+L+NX+j);
  int s=items.size();
  for(int r=1;r<=L;r++) for(int s2=r+1;s2<=L+1;s2++){
    vector<vector<int>> pc; if(NP==3){ if(s2>L) continue; pc={vector<int>(P.begin(),P.begin()+r),vector<int>(P.begin()+r,P.begin()+s2),vector<int>(P.begin()+s2,P.end())}; }
    else { if(s2!=r+1) continue; pc={vector<int>(P.begin(),P.begin()+r),vector<int>(),vector<int>(P.begin()+r,P.end())}; }
    vector<int> ord={0,1,2};
    do { if(NP==2 && ord[1]!=1) continue;
      for(int mask=0;mask<64;mask++){ bool o1=mask&1,o2=mask&2,o3=mask&4,f1=mask&8,f2=mask&16,f3=mask&32; if(NP==2 && (o2||f2)) continue;
        vector<int> l1L,l1R,l2L,l2R; parts(pc[ord[0]],o1,f1,l1L,l1R); parts(pc[ord[1]],o2,f2,l2L,l2R); vector<int> inner=blockz(pc[ord[2]],o3,f3);
        // assign each item a gap 0..3 and an order: enumerate permutations of items, then cut points
        vector<int> perm=items; sort(perm.begin(),perm.end());
        do { bool canon=true; for(int i=0;i<s;i++) for(int j=i+1;j<s;j++) if(perm[i]>=3+L && perm[j]>=3+L && par[perm[i]]==par[perm[j]] && perm[i]>perm[j]) canon=false;
          if(!canon) continue;
          for(int c1=0;c1<=s;c1++) for(int c2=c1;c2<=s;c2++) for(int c3=c2;c3<=s;c3++){
            vector<int> line=l1L; line.insert(line.end(),perm.begin(),perm.begin()+c1); line.insert(line.end(),l2L.begin(),l2L.end());
            line.insert(line.end(),perm.begin()+c1,perm.begin()+c2); line.insert(line.end(),inner.begin(),inner.end());
            line.insert(line.end(),perm.begin()+c2,perm.begin()+c3); line.insert(line.end(),l2R.begin(),l2R.end());
            line.insert(line.end(),perm.begin()+c3,perm.end()); line.insert(line.end(),l1R.begin(),l1R.end());
            if(!gracefulL(line,par)) continue; if(seen.count(line)) continue; if(!compat(line)) continue; seen.insert(line); hits++;
            for(int v:line) printf("%s ",nm[v].c_str()); printf("\n"); }
        } while(next_permutation(perm.begin(),perm.end()));
      } } while(next_permutation(ord.begin(),ord.end())); }
  fprintf(stderr,"L=%d NX=%d NY=%d pieces=%d: %ld two-port layered lines\n",L,NX,NY,NP,hits); }
