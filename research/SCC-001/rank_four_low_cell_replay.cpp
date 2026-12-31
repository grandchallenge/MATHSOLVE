// Complete affine-flag coverage and sole-low-cell correction census.
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
void require(bool ok,const char* msg){if(!ok){cerr<<msg<<"\n";exit(1);}}
int bit(int a,int u){return __builtin_parity((unsigned)(u&(a>>1)))^(a&1);}
int main(){
 array<int,10>a{2,4,8,16};
 vector<vector<int>> S;
 array<int,3> spacecounts{};
 for(int m=1;m<65536;m+=2){
  int sz=__builtin_popcount((unsigned)m);
  if(sz!=4&&sz!=8&&sz!=16)continue;
  vector<int>v;
  for(int i=0;i<16;i++)if(m>>i&1)v.push_back(i);
  bool ok=true;
  for(int x:v)for(int y:v)if(!(m>>(x^y)&1))ok=false;
  if(ok){S.push_back(v);spacecounts[4-__builtin_ctz((unsigned)sz)]++;}
 }
 require(spacecounts==array<int,3>{1,15,35},"all quotient subspaces");
 map<int,long long> hist[3];
 array<long long,3> covered{},isolated{},one{},two{},three{},remaining{};
 long long profiles=0;
 auto rec=[&](auto&&self,int j,int lo)->void{
  if(j<10){for(int v=lo;v<32;v++){a[j]=v;self(self,j+1,v);}return;}
  int r=count_if(a.begin(),a.end(),[](int v){return v>1;});
  if(r<5||r==10)return;
  profiles++;
  array<int,16>w{};int low=0;
  for(int u=0;u<16;u++){for(int v:a)w[u]+=bit(v,u);low+=w[u]<=2;}
  if(!low)return;
  for(const auto& L:S){
   int k=4-__builtin_ctz((unsigned)L.size());
   if(low<(1<<k))continue;
   int seen=0,min3=99;bool ok=true;
   for(int u=0;u<16;u++)if(!(seen>>u&1)){
    int l=0,h=0;
    for(int v:L){int x=u^v;seen|=1<<x;l+=w[x]<=2;h+=w[x]==3;}
    if(!l){ok=false;break;}
    if(l==1)min3=min(min3,h);
   }
   if(!ok)continue;
   covered[k]++;hist[k][min3]++;
   if(min3==0)isolated[k]++;
   else if(min3==1)one[k]++;
   else if(min3==2&&k<=1)two[k]++;
   else if(min3==3&&k==0)three[k]++;
   else remaining[k]++;
  }
 };rec(rec,4,0);
 require(profiles==701617,"profile count");
 require(covered==array<long long,3>{411528,1875190,151580},"covered");
 require(isolated==array<long long,3>{35460,630118,129999},"isolated");
 require(one==array<long long,3>{49234,736818,19226},"one correction");
 require(two==array<long long,3>{46536,300519,0},"two corrections");
 require(three==array<long long,3>{45314,0,0},"three corrections");
 require(remaining==array<long long,3>{234984,207735,2355},"remaining");
 for(int k=0;k<3;k++){
  cout<<"k "<<k<<" covered "<<covered[k]<<" isolated "<<isolated[k]<<" one "<<one[k]<<" two "<<two[k]<<" three "<<three[k]<<" remaining "<<remaining[k]<<"\n";
  for(auto [h,n]:hist[k])cout<<"min correction count "<<h<<" : "<<n<<"\n";
 }
 cout<<"RANK_FOUR_SOLE_LOW_CELL_REDUCTION PASS\n";
}
