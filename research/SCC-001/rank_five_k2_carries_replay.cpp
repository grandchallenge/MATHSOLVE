// SCC-001: complete rank-five k=2 signed-cell necessary-condition replay.
// All arithmetic exact; no independently fitted packet phases.
// See RANK_FIVE_K2_SIGNED_CARRIES.md for the symbolic lemmas.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <utility>
#include <vector>
using namespace std;
using Mask=uint32_t;
using Plane=array<int,4>;
using Cells=array<int,8>;
using Profile=array<int,10>;
void require(bool ok,const char* msg){if(!ok){cerr<<msg<<"\n";exit(1);}}
int pc(Mask x){return __builtin_popcount(x);}
int rankset(Mask x){return __builtin_ctz((unsigned)pc(x));}
int bit(int a,int u){return __builtin_parity((unsigned)((a>>1)&u))^(a&1);}
int cap(int w,int d){return w<=2?min(4,1<<(2-w+d)):0;}
vector<Plane> planes;
vector<Cells> cells;
vector<Profile> infos;
long long profiles=0,lowprofiles=0,cover=0,isolated_reject=0;
long long massprofiles=0,massext=0,signreject=0,passedext=0,passedprofiles=0;
set<int> residual;

void init(){
 for(int x=1;x<32;x++)for(int y=x+1;y<32;y++)if(y<(x^y)){
  planes.push_back({0,x,y,x^y});
  Cells c{};int n=0;
  for(int u=0;u<32;u++)if(u==min({u,u^x,u^y,u^x^y}))c[n++]=u;
  require(n==8,"eight quotient cells");cells.push_back(c);
 }
 require(planes.size()==155,"all common planes");
 Profile p{};
 auto rec=[&](auto&&self,int j,int rem)->void{
  if(j==10){if(!rem&&accumulate(p.begin()+5,p.end(),0)>0)infos.push_back(p);return;}
  for(int i=0;i<=min(rem,2);i++){p[j]=i;self(self,j+1,rem-i);}
 };
 rec(rec,0,5);require(infos.size()==1401,"column information patterns");
}

// An upper-envelope phase test using forced LOWER bounds on deletion loss.
// Lists include even unattainable flags, hence are deliberately generous.
bool envelope_phase(const array<int,32>&w,const array<int,32>&m,
 const array<int,32>&lo,const Plane&L,const Cells&C){
 int good=0,simple=0;bool bad=false;
 for(int u:C){
  vector<int> low,tri;
  for(int v:L){v^=u;if(w[v]<=2)low.push_back(v);if(w[v]==3&&lo[v]<=1)tri.push_back(v);}
  if(low.size()==1){
   if(tri.empty())bad=true;
   if(tri.size()==1){good++;simple++;}
  }
  if(low.size()==2&&tri.empty())simple++;
  if(low.size()==2&&(m[low[0]]<2||m[low[1]]<2)){
   int v=m[low[0]]<2?low[0]:low[1];
   int n=(int)tri.size()+(lo[v]<=1);
   if(!n)bad=true;
   if(n==1){good++;if(!tri.empty())simple++;}
  }
 }
 if(bad||(good&&simple>4))return false;
 // A sole all-active low label forces the common K0 into the polar radical.
 if(w[0]==0&&m[L[1]]==0&&m[L[2]]==0&&m[L[3]]==0){
  good=0;simple=0;bad=false;
  for(int u:C){
   vector<int>low,tri;
   for(int v:L){v^=u;if(w[v]<=2)low.push_back(v);if(w[v]==3&&lo[v]<=1)tri.push_back(v);}
   if(low.size()==1){
    if(tri.empty())bad=true;
    if(tri.size()==1){good++;simple++;}
   }
   if(low.size()==2){
    int high=0;for(int v:low)if(w[v]==2&&lo[v]==0)high++;
    if(tri.empty()){if(!high)bad=true;good++;simple++;}
    else if(tri.size()==1&&!high){good++;simple++;}
   }
  }
  if(bad||(good&&simple>4))return false;
 }
 return true;
}

void profile_test(const Profile&a,const array<int,32>&I,const array<int,32>&w){
 int r=count_if(a.begin(),a.end(),[](int v){return v>1;});
 if(r<5||r>9)return;
 profiles++;
 if(count_if(w.begin(),w.end(),[](int v){return v<=2;})<8)return;
 lowprofiles++;
 for(size_t l=0;l<planes.size();l++){
  const auto&L=planes[l];const auto&C=cells[l];
  bool ok=true,isolated=false,contained=false;
  int good=0,simple=0;
  for(int u:C){
   vector<int>low,tri;
   for(int v:L){v^=u;if(w[v]<=2)low.push_back(v);if(w[v]==3)tri.push_back(v);}
   if(low.empty()){ok=false;break;}
   if(low.size()==1&&tri.empty())isolated=true;
   if(low.size()==1&&tri.size()==1){
    good++;simple++;
    int b=low[0],t=tri[0];
    if(w[b]==2&&(I[b]&I[t])==I[b])contained=true;
   }
   if(low.size()==2&&tri.empty())simple++;
  }
  if(!ok)continue;
  cover++;
  if(isolated){isolated_reject++;continue;}
  if((good&&simple>4)||contained)continue;
  bool masspass=false,signpass=false;
  for(const auto&p:infos){
   int outside=0;for(int j=0;j<10;j++)if(a[j]<2)outside+=p[j];
   if(!outside)continue; // last emitting row needs a pivot on a nonemitter
   array<int,32>m{},dbar{};
   for(int u=0;u<32;u++)if(w[u]<=2){
    for(int j=0;j<10;j++)if(I[u]>>j&1)dbar[u]+=p[j];
    m[u]=cap(w[u],dbar[u]);
   }
   bool ok=true;
   for(int u:C){int n=0;for(int v:L)n+=m[u^v];if(n<4){ok=false;break;}}
   if(!ok)continue;
   masspass=true;massext++;
   // Dual basis of R associated with the chosen five pivot coordinates.
   // If a mandatory deletion-loss lower bound saturates dbar_I, every
   // dual row whose pivot lies in I is supported wholly in I.
   vector<int>sel;for(int j=0;j<10;j++)for(int h=0;h<p[j];h++)sel.push_back(j);
   require(sel.size()==5,"pivot basis");
   array<int,5>support;support.fill(1023);
   for(int u:C){
    int total=0;for(int v:L)total+=m[u^v];
    for(int v:L){v^=u;int need=4-total+m[v];
     if(!m[v]||need<=0)continue;
     int ld=0;while((1<<(2-w[v]+ld))<need)ld++;
     if(ld==dbar[v])for(int j=0;j<5;j++)if(I[v]>>sel[j]&1)support[j]&=I[v];
    }
   }
   array<int,32>lo{};
   for(int u=0;u<32;u++)for(int j=0;j<5;j++){
    require(support[j]>>sel[j]&1,"pivot remains in support");
    if((support[j]&~I[u])==0)lo[u]++;
   }
   if(!envelope_phase(w,m,lo,L,C)){signreject++;continue;}
   signpass=true;passedext++;
  }
  massprofiles+=masspass;
  if(signpass){
   passedprofiles++;
   require(a==Profile{2,4,8,16,32,0,0,0,0,0},"residual only coordinate zero-present V");
   residual.insert((int)l);
  }
 }
}

void profile_census(){
 Profile a{2,4,8,16,32};
 array<int,32>I{},w{};
 for(int u=0;u<32;u++){I[u]=u;w[u]=pc(u);}
 auto rec=[&](auto&&self,int j,int lo)->void{
  if(j==10){profile_test(a,I,w);return;}
  for(int v=lo;v<64;v++){
   a[j]=v;
   for(int u=0;u<32;u++){int b=bit(v,u);w[u]+=b;I[u]|=b<<j;}
   self(self,j+1,v);
   for(int u=0;u<32;u++){w[u]-=bit(v,u);I[u]&=~(1<<j);}
  }
 };
 rec(rec,5,0);
 require(profiles==1487200&&lowprofiles==2715&&cover==21620&&isolated_reject==17675,"profile coverage census");
 require(massprofiles==1275&&massext==48700&&signreject==39150&&passedext==9550,"mass and forced-loss census");
 require(passedprofiles==90&&residual.size()==90,"coordinate residual census");
 cout<<"profiles "<<profiles<<" low coverage "<<lowprofiles<<" covered profile-planes "<<cover
     <<" isolated excluded "<<isolated_reject<<"\n";
 cout<<"mass-passing profile-planes "<<massprofiles<<" pivot extensions "<<massext
     <<" phase excluded "<<signreject<<" surviving extensions "<<passedext
     <<" residual coordinate planes "<<residual.size()<<"\n";
}

// Actual column-span bank, one common offset. cap0 edges with d>2 cannot
// contribute modulo 8 and their exponent-three indicator has degree <=1.
// They may be dropped from the nonlinear sign analysis (absorb into quadratic).
bool bank_phase(const array<int,32>&d,const array<int,32>&m,
 const array<bool,32>&attain,const Plane&L,const Cells&C){
 vector<int>zl;for(int v:L)if(m[v])zl.push_back(v);
 require(!zl.empty()&&zl[0]==0&&zl.size()<=2,"zero-cell low list");
 // h=0,1: isotropic K0, rank B(K0,U)=h. h=2 here denotes SYMPLECTIC K0.
 for(int h=0;h<=2;h++){
  if(h==2&&(zl.size()!=2||pc(zl[1])!=1))continue;
  if(h==1&&zl.size()==1)continue;
  int good=0,simple=0;bool bad=false;
  for(int u:C){
   vector<int>low,tri;
   for(int v:L){
    int w=u^v;if(m[w])low.push_back(w);
    if(pc(w)==3&&d[w]<=1&&attain[w])tri.push_back(w);
   }
   bool g=false,s=false;
   if(low.size()==1){
    if(tri.empty())bad=true;
    if(tri.size()==1)g=s=true;
   }
   if(low.size()==2){
    int high=0;
    for(int v:low)if(pc(v)&&d[v]<=(h==2?1:pc(v)+h-2))high++;
    if(u==0){
     // Zero-cell low sign is quadratic except a possible high edge in h=0.
     high=(h==0&&pc(low[1])==2&&d[low[1]]==0);
     int n=(int)tri.size()+high;
     if(!n)bad=true;
     if(n==1)g=s=true;
    }else if(h<=1){
     if(tri.empty()){if(h==0&&!high)bad=true;g=s=true;}
     if(tri.size()==1&&h==0&&!high)g=s=true;
     if(m[low[0]]<2||m[low[1]]<2){
      int v=m[low[0]]<2?low[0]:low[1];
      int n=(int)tri.size()+(pc(v)&&d[v]<=pc(v)+h-2);
      if(!n)bad=true;
      if(n==1)g=s=true;
     }
    }else if(tri.empty())s=true;
   }
   good+=g;simple+=s;
  }
  if(!bad&&(!good||simple<=4))return true;
 }
 return false;
}

void bank_census(){
 set<Mask>all{1};
 for(int n=1;n<32;n++){
  auto copy=all;
  for(Mask s:copy){Mask t=s;for(int v=0;v<32;v++)if(s>>v&1)t|=Mask(1)<<(v^n);all.insert(t);}
 }
 vector<Mask>S(all.begin(),all.end());int N=(int)S.size();
 require(N==374&&S[0]==1,"all subspaces of F2^5");
 map<Mask,int>idx;for(int i=0;i<N;i++)idx[S[i]]=i;
 vector<vector<int>>join(N,vector<int>(N));
 for(int i=0;i<N;i++)for(int j=0;j<N;j++){
  Mask z=0;
  for(int x=0;x<32;x++)if(S[i]>>x&1)for(int y=0;y<32;y++)if(S[j]>>y&1)z|=Mask(1)<<(x^y);
  join[i][j]=idx.at(z);
 }
 array<vector<int>,5>P;
 for(int j=0;j<5;j++)for(int i=0;i<N;i++)if(rankset(S[i])<=2&&!(S[i]>>(1<<j)))P[j].push_back(i);
 array<int,5>p{};
 require(P[0].size()==1&&P[1].size()==2&&P[2].size()==5&&P[3].size()==15&&P[4].size()==51,"triangular pair-span choices");
 long long banks=0,global=0,massplane=0,offsets=0,phasepass=0;
 auto rec=[&](auto&&self,int j)->void{
  if(j<5){for(int v:P[j]){p[j]=v;self(self,j+1);}return;}
  array<int,32>E{};
  for(int m=1;m<32;m++){int z=__builtin_ctz((unsigned)m);E[m]=join[E[m^(1<<z)]][p[z]];}
  for(int o=1;o<N;o++){
   if(rankset(S[join[o][E[31]]])!=5)continue;
   banks++;
   array<int,32>d{},cs{},mc{};int mass=0;
   for(int u=0;u<32;u++){
    int c=join[o][E[31^u]];cs[u]=c;d[u]=5-rankset(S[c]);
    int w=pc(u);
    if(w<=2){mc[u]=(w==2&&d[u]>2)?0:cap(w,d[u]);mass+=mc[u];}
   }
   if(mass<32)continue;
   global++;
   for(int l:residual){
    const auto&L=planes[l];const auto&C=cells[l];bool ok=true;
    for(int u:C){int n=0;for(int v:L)n+=mc[u^v];if(n<4){ok=false;break;}}
    if(!ok)continue;
    massplane++;
    for(int b=0;b<32;b++){
     array<int,32>m{};array<bool,32>attain{};
     for(int u=0;u<32;u++){attain[u]=(S[cs[u]]>>(u^b))&1;if(attain[u])m[u]=mc[u];}
     bool ok=true;
     for(int u:C){int n=0;for(int v:L)n+=m[u^v];if(n<4){ok=false;break;}}
     if(!ok)continue;
     offsets++;
     if(bank_phase(d,m,attain,L,C))phasepass++;
    }
   }
  }
 };
 rec(rec,0);
 require(banks==1809426&&global==777088&&massplane==4073728&&offsets==8576&&phasepass==0,"actual common bank census");
 cout<<"full-rank triangular banks "<<banks<<" global mass "<<global<<" bank-plane mass "<<massplane
     <<" common offset passes "<<offsets<<" signed survivors "<<phasepass<<"\n";
}

void carry_replay(){
 const array<int,7>val{0,2,-2,4,-4,8,-8};int checks=0;
 for(int a:val)for(int b:val)for(int c:val)for(int d:val){
  int z=a+b+c+d;if((z%8+8)%8!=4)continue;
  int A=0,Aq=0,B=0,Bq=0,C=0;
  for(int x:{a,b,c,d}){
   if(abs(x)==2){A++;Aq+=x<0;}
   if(abs(x)==4){B++;Bq+=x<0;}
   if(abs(x)==8)C++;
  }
  int e2=(A*(A-1)/2)&1,e4=A==4;
  int L=e2+Aq+B;
  require(!(A&1)&&(L&1),"carry parity");
  int g=(e4+L*(L-1)/2+Aq+Bq+C)&1;
  require(g==(((z/4%4+4)%4)>>1),"exact signed fourth bit");
  checks++;
 }
 cout<<"signed carry cases "<<checks<<"\n";
}
int main(){init();carry_replay();profile_census();bank_census();cout<<"PASS\n";}
