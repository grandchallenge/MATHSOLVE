// Necessary-envelope census for rank-three zero-absent k=1,2.
// Uses the flag enumeration of rank_three_affine_support_replay.cpp.
// All span arithmetic in F2^3. See RANK_THREE_AFFINE_SUPPORT.md.
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <utility>
#include <vector>
using namespace std;
void require(bool ok,const char* msg){if(!ok){cerr<<msg<<"\n";exit(1);}}
int join(int a,int b){
 int c=0;
 for(int i=0;i<8;i++)if(a>>i&1)for(int j=0;j<8;j++)if(b>>j&1)c|=1<<(i^j);
 return c;
}
int rk(int a){return __builtin_ctz(__builtin_popcount(a));}
int bit(int a,int u){return __builtin_parity(u&(a>>1))^(a&1);}
int main(int argc,char**argv){
 int k=argc>1?atoi(argv[1]):1; require(k==1||k==2,"k in {1,2}"); int cap=16>>k; string mode=argc>2?argv[argc-1]:""; bool massonly=mode=="overlap-mass", satonly=mode=="overlap-saturated", momentonly=mode=="overlap-moment"; bool k2env=mode=="k2-envelopes"; require(!k2env||k==2,"k2-envelopes requires k=2"); bool envelopes=mode=="overlap-envelopes"; bool overlap=mode=="overlap"||envelopes||massonly||satonly||momentonly; require(!overlap||k==1,"overlap mode k=1"); bool edgeonly=k2env||overlap||(argc>2&&string(argv[argc-1])=="edgeonly"); bool partition=k==1&&argc>2; require(k==1||argc<=2||edgeonly,"partition mode requires k=1");
 vector<int>S;
 for(int a=1;a<256;a+=2)if(join(a,a)==a)S.push_back(a);
 require(S.size()==16,"all subspaces");
 set<pair<vector<int>,vector<int>>> keys;
 long long flags=0,mass=0,cellpass=0;
 array<int,10>a{2,4,8};
 auto rec=[&](auto&&self,int j,int lo)->void{
  if(j<10){for(int x=lo;x<16;x++){a[j]=x;self(self,j+1,x);}return;}
  int r=count_if(a.begin(),a.end(),[](int v){return v>1;});
  if(r<6||r==10)return;
  array<int,8>I{};
  for(int u=0;u<8;u++)for(int i=0;i<10;i++)if(bit(a[i],u))I[u]|=1<<i;
  vector<int>low;int support=0;
  for(int u=0;u<8;u++){
   int w=__builtin_popcount(I[u]);
   if(w==0)return;
   if(w<=2){low.push_back(u);support|=I[u];}
  }
  require(low.size()<=5,"support versus low flag lemma");
  if(low.empty())return;
  flags++;
  for(int x=0;x<10;x++)for(int y=x;y<10;y++)for(int z=y;z<10;z++){
   // 3 selected coordinates, at most 2 per pair, at least one outside support.
   if(x==z||(a[x]>1&&a[y]>1&&a[z]>1))continue;
   int total=0;array<int,8>m{};
   for(int u:low){
    int i=I[u];
    m[u]=(__builtin_popcount(i)==1?2:1)<<((i>>x&1)+(i>>y&1)+(i>>z&1));
    total+=m[u];
   }
   if(total<8)continue;
   mass++;
   for(int l:S){
    if(rk(l)!=4-k)continue;
    array<int,8>cells{};
    // Each of 2^(k-1) cells requires cap units.
    for(int u:low){int q=u;for(int v=0;v<8;v++)if(l>>v&1)q=min(q,u^v);cells[q]+=min(cap,m[u]);}
    if(count_if(cells.begin(),cells.end(),[&](int v){return v>=cap;})!=(1<<(k-1)))continue;
    cellpass++;
    vector<int>b;
    for(int i=0;i<10;i++)if(support>>i&1)b.push_back(a[i]);
    sort(b.begin(),b.end());
    keys.emplace(b,low);
   }
  }
 };
 rec(rec,3,0);
 require(flags==39407&&mass==87297,"flag census");
 require(cellpass==(k==1?87297:129186)&&keys.size()==(k==1?846:614),"cell census");
 
 cout<<"flag profiles "<<flags<<" mass extensions "<<mass<<" cell extensions "<<cellpass<<" keys "<<keys.size()<<"\n";
 long long tuples=0,pass=0,edge_reject=0,phase_reject=0,partition_reject=0,edgeonly_reject=0,edgeonly_seen=0,overlap_reject=0,zero_first=0,nonzero_first=0; map<pair<int,int>,long long> hist; map<vector<int>,long long> edgepatterns;
 for(const auto& key:keys){
  const auto &a=key.first,&u=key.second;
  int n=a.size(),m=u.size();
  vector<int>p(n+1),I(m);
  for(int j=0;j<m;j++)for(int i=0;i<n;i++)if(bit(a[i],u[j]))I[j]|=1<<i;
  auto spans=[&](auto&&self,int i)->void{
   if(i<n){
    for(int s:S)if(rk(s)<=2){
     bool ok=true;
     for(int j=0;j<8;j++)if((s>>j&1)&&__builtin_parity(j&(a[i]>>1)))ok=false;
     if(ok){p[i]=s;self(self,i+1);}
    }
    return;
   }
   // Necessary chronology on the retained endpoints. Outside positions relaxed.
   int done=0;
   for(int rep=0;rep<n;rep++)for(int j=0;j<n;j++)if(!(done>>j&1)){
    bool ok=true;
    for(int l=0;l<n;l++)if(!(done>>l&1))for(int v=0;v<8;v++)
     if((p[j]>>v&1)&&__builtin_parity(v&(a[l]>>1)))ok=false;
    if(ok)done|=1<<j;
   }
   if(done!=(1<<n)-1)return;
   for(int w:S){
    p[n]=w;
    int all=1;for(int s:p)all=join(all,s);
    if(all!=255)continue;
    bool ok=true;
    for(int j=0;j<n;j++)if(rk(p[j])<=1){
     int c=1;for(int l=0;l<=n;l++)if(l!=j)c=join(c,p[l]);
     if(c!=255)ok=false;
    }
    if(!ok)continue;
    bool unitok=true;
    for(int j=0;j<m;j++)for(int l=0;l<j;l++){
     int diff=I[j]^I[l];
     if(__builtin_popcount(diff)==1){
      int e=__builtin_ctz(diff);
      int c=1;for(int v=0;v<=n;v++)if(v!=e)c=join(c,p[v]);
      if(rk(p[e])!=2||rk(c)!=3)unitok=false;
     }
    }
    if(!unitok)continue;
    tuples++;
    vector<int>C(m),d(m);
    for(int j=0;j<m;j++){
     int c=w;for(int l=0;l<n;l++)if(!(I[j]>>l&1))c=join(c,p[l]);
     C[j]=c;d[j]=3-rk(c);
    }
    // The actual affine offset is unknown: enumerate all eight choices.
    if(any_of(d.begin(),d.end(),[](int x){return x==3;}))continue;
    for(int b=0;b<8;b++){
     vector<int>mass(m);
     for(int j=0;j<m;j++){
      if(!(C[j]>>(u[j]^b)&1))continue;
      // A singleton may have a two-dimensional symplectic fibre.
      if(__builtin_popcount(I[j])==1)mass[j]=min(cap,2<<d[j]);
      else if(d[j]<=min(2,4-k))mass[j]=min(cap,1<<d[j]);
     }
     vector<int>big;
     for(int j=0;j<m;j++)if(__builtin_popcount(I[j])==2&&mass[j]==4)big.push_back(j);
     bool edgeok=true;
     for(int j:big)for(int l:big)if(j<l){
      int common=I[j]&I[l], diff=I[j]^I[l];
      if(__builtin_popcount(common)!=1||C[j]!=C[l]||
         C[j]!=(1|(1<<(u[j]^u[l]))))edgeok=false;
      for(int v=0;v<n;v++)if(diff>>v&1)if(p[v]!=1)edgeok=false;
     }
     if(!edgeok){edge_reject++;continue;}
     int total=0;for(int v:mass)total+=v;
     if(total<8)continue;
     for(int l:S){
    if(rk(l)!=4-k)continue;
      array<int,8>cells{};
      for(int j=0;j<m;j++){int q=u[j];for(int v=0;v<8;v++)if(l>>v&1)q=min(q,u[j]^v);cells[q]+=mass[j];}
      if(count_if(cells.begin(),cells.end(),[&](int x){return x>=cap;})!=(1<<(k-1)))continue;
      // With only attainable edges, two d=2 projected hyperplanes are
      // nonparallel for k=1. A third edge of mass <=2 cannot repair their XOR.
      // The two-edge case needs both large; with 3 edges and 2 large also exclude.
      int active=0, active_singles=0;
      for(int j=0;j<m;j++)if(mass[j]){
       active++; if(__builtin_popcount(I[j])==1)active_singles++;
      }
      if(k==1&&active_singles==0&&big.size()==2&&active<=3){
       phase_reject++;continue;
      }
      if(partition&&active_singles==0&&active==3&&big.size()==1&&total==8){
       // Saturated partition: two quarter-cell supports and one half-cell.
       // Common normal dimensions force all edges to intersect and the low
       // pair's union deletion loss to be at least two.
       vector<int>low;for(int j=0;j<m;j++)if(mass[j]==2)low.push_back(j);
       require(low.size()==2,"saturated mass pattern");
       int H=I[big[0]],B=I[low[0]],C0=I[low[1]];
       int outside=w;for(int v=0;v<n;v++)if(!((B|C0)>>v&1))outside=join(outside,p[v]);
       bool compatible=(H&B)&&(H&C0)&&(B&C0)&&rk(outside)<=1;
       require(!compatible,"unexpected common-normal partition compatible envelope");
       partition_reject++;continue;
      }
      if(edgeonly&&active_singles==0){
       edgeonly_seen++;
       require(total==8,"saturated total edge mass");
       vector<vector<int>> patterns;
       for(int q=0;q<8;q++){
        vector<int> h;
        for(int j=0;j<m;j++)if(mass[j]){
         int v=u[j];for(int x=0;x<8;x++)if(l>>x&1)v=min(v,u[j]^x);
         if(v==q)h.push_back(mass[j]);
        }
        if(h.empty())continue;
        int sum=0;for(int x:h)sum+=x;require(sum==cap,"saturated cell mass");
        sort(h.begin(),h.end());patterns.push_back(h);
       }
       sort(patterns.begin(),patterns.end());vector<int> key;
       for(auto h:patterns){key.insert(key.end(),h.begin(),h.end());key.push_back(0);}
       edgepatterns[key]++;
       if(k==1){
        require(key==vector<int>({1,1,1,1,4,0})&&active==5&&big.size()==1,"five-edge saturation");
        int H=I[big[0]];bool found=false;
        for(int j=0;j<m;j++)for(int v=j+1;v<m;v++)
         if(mass[j]==1&&mass[v]==1&&!(H&I[j])&&!(H&I[v])&&!(I[j]&I[v]))found=true;
        require(found,"disjoint matching containing half edge");
        edgeonly_reject++;continue;
       }
       bool bad=false;
       for(int j=0;j<m;j++)for(int v=j+1;v<m;v++)if(mass[j]&&mass[v]&&(l>>(u[j]^u[v])&1)){
        int outside=w;for(int x=0;x<n;x++)if(!((I[j]|I[v])>>x&1))outside=join(outside,p[x]);
        int normaldim=2*__builtin_popcount(I[j]&I[v])+3-rk(outside)-d[j]-d[v];
        require(normaldim>=0,"nonnegative common normal dimension");
        if(!normaldim)bad=true;
       }
       require(bad==(key==vector<int>({1,1,1,1,0,4,0})),"k2 common-normal exclusion classification");
       if(bad){edgeonly_reject++;continue;}
      }
      if(overlap){
       vector<int> singles,edges;for(int j=0;j<m;j++)if(mass[j]){if(__builtin_popcount(I[j])==1)singles.push_back(j);else edges.push_back(j);}
       require(singles.size()<=3,"at most three attainable singleton flags");
       auto hi=[&](int j,int v){int out=w;for(int x=0;x<n;x++)if(!((I[j]|I[v])>>x&1))out=join(out,p[x]);return 2*__builtin_popcount(I[j]&I[v])+3-rk(out)-d[j]-d[v];};
       bool any=false,zero=false,nonzero=false;
       // The masks below are a relaxation of actual common K0 projections.
       for(int mask=0;mask<(1<<n);mask++){
        vector<int> touched,untouched;bool valid=true;
        for(int j:singles){if(I[j]&mask){if(d[j]>1)valid=false;touched.push_back(j);}else untouched.push_back(j);}
        if(!valid||touched.size()==1)continue;
        // Mod-four cancellation of singleton +/-2 terms. At most three.
        if(touched.size()==2){int j=touched[0],v=touched[1];if(d[j]!=d[v]||(d[j]==0&&hi(j,v)==0))continue;}
        if(touched.size()==3){int full=0;vector<int> halves;for(int j:touched){if(d[j]==1)full++;else halves.push_back(j);}if(full!=0&&(full!=1||hi(halves[0],halves[1])==0))continue;}
        // Nonzero touching case: keep generous mass envelope, including carry.
        if(!touched.empty()){
         int upper=0;for(int j:singles)upper+=mass[j];for(int j:edges)if(I[j]&mask)upper+=mass[j];
         if(upper>=8){any=nonzero=true;break;}continue;
        }
        // Every packet now equals 4 times an affine indicator modulo eight.
        // Singleton phase: zero/full/half support, allowing independently chosen
        // modes (actual common phase only more restrictive). Edges: on/off fixed
        // by projection of the shared kernel line.
        vector<int> ids,co,extra;
        for(int j:edges)if(I[j]&mask){ids.push_back(j);co.push_back(3-d[j]);extra.push_back(0);}
        auto phases=[&](auto&&self,int q)->bool{
         if(q<(int)untouched.size()){
          int j=untouched[q];if(self(self,q+1))return true;
          for(int e=0;e<=1;e++){ids.push_back(j);co.push_back(2-d[j]+e);extra.push_back(e);if(self(self,q+1))return true;ids.pop_back();co.pop_back();extra.pop_back();}return false;
         }
         // Units: measure 1/8, pair intersections in 1/64.
         int sum=0;for(int c:co)sum+=8>>c;if(sum<8)return false;
         int s=ids.size(),pairs=0;
         for(int i=0;i<s;i++){
          int supply=0;
          for(int v=0;v<s;v++)if(i!=v){int h=hi(ids[i],ids[v]);require(h>=0,"normal dimension");int bound=min({co[i],co[v],h+extra[i]+extra[v]});supply+=(1<<bound)-1;if(i<v&&bound==0)pairs+=(8>>co[i])*(8>>co[v]);}
          if(!massonly&&!momentonly&&(!satonly||sum==8)&&(8>>co[i])>sum-8 && supply<(1<<co[i])-1)return false;
         }
         // c(x) odd, <=s: binom(c,2)<=largest odd<=s times (c-1)/2.
         int odd=s%2?s:s-1;if(!massonly&&(!satonly||sum==8)&&pairs>4*odd*(sum-8))return false;
         return true;
        };
        if(phases(phases,0)){any=zero=true;break;}
       }
       if(!any){overlap_reject++;continue;}
       if(zero)zero_first++;
       if(nonzero)nonzero_first++;
      }
      if(envelopes||k2env){
       cout<<"ENV "<<n<<" "<<m<<" "<<b<<" "<<w;
       if(k2env)cout<<" "<<l;
       for(int v:a)cout<<" "<<v;
       for(int v:p)cout<<" "<<v;
       for(int v:I)cout<<" "<<v;
       for(int v:u)cout<<" "<<v;
       for(int v:mass)cout<<" "<<v;
       for(int v:d)cout<<" "<<v;
       cout<<"\n";
      }
      pass++;
      int singles=0;for(int j=0;j<m;j++)if(__builtin_popcount(I[j])==1)singles++;
      hist[{singles,m-singles}]++;

     }
    }
   }
  };
  spans(spans,0);
 }
 require(tuples==(k==1?842626:668756)&&edge_reject==0&&phase_reject==(k==1?456:0)&&pass+partition_reject+edgeonly_reject+overlap_reject==(k==1?15432:19344),"common span census");
 if(k==1)require(!hist.count({0,1})&&!hist.count({0,2}),"one/two-edge sector excluded");
 if(partition)require(partition_reject==336&&pass+edgeonly_reject+overlap_reject==15096&&!hist.count({0,3}),"common partition census");
 if(edgeonly){
  require(edgeonly_reject==432&&edgeonly_seen==(k==1?432:2928)&&pass+overlap_reject==(k==1?14664:18912),"edge-only census");
  map<vector<int>,long long> expected=k==1?map<vector<int>,long long>{{{1,1,1,1,4,0},432}}:map<vector<int>,long long>{{{4,0,4,0},1824},{{2,2,0,4,0},672},{{1,1,1,1,0,4,0},432}};
  require(edgepatterns==expected,"edge-only pattern census");
  for(auto [key,v]:edgepatterns){cout<<"edge cell masses ";for(int x:key)cout<<x<<",";cout<<" : "<<v<<"\n";}
  cout<<"edge-only seen "<<edgeonly_seen<<" excluded "<<edgeonly_reject<<"\n";
 }
 if(overlap)require(pass==(massonly?14664:satonly?4800:3936)&&zero_first+nonzero_first==pass,"overlap ablation census");
 if(overlap)cout<<"overlap exclusions "<<overlap_reject<<" remaining "<<pass<<" zero-touch first witnesses "<<zero_first<<" nonzero-touch first witnesses "<<nonzero_first<<"\n";
 for(auto [key,v]:hist)cout<<key.first<<" singles "<<key.second<<" edges "<<v<<"\n";
 cout<<"span tuples "<<tuples<<" offset edge exclusions "<<edge_reject<<" quotient phase exclusions "<<phase_reject<<" common partition exclusions "<<partition_reject<<" remaining envelopes "<<pass<<"\nPASS\n";
}
