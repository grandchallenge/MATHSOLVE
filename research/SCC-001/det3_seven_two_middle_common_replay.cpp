// Two-middle (1,2,2,8/16) common normal and polar necessary envelope.
#define main two_low_predecessor_main
#include "det3_seven_two_low_polar_replay.cpp"
#undef main
long long localok=0,quadok=0,extpol=0,polar_survive=0;
B meet0(const B&A,const B&C){
    B T,I;int rep[14]={};
    for(int x:A.vs()){
        int y=C.rem(x),z=x;
        while(y){int j=31-__builtin_clz((unsigned)y);if(I.a[j]){y^=I.a[j];z^=rep[j];}
            else{I.a[j]=y;rep[j]=z;break;}}
        if(!y)T.add(z);
    }return T;
}
B join0(const B&A,const B&C){B T=A;for(int x:C.a)T.add(x);return T;}
int polrank0(const B&R,const Packet&P){
    B Q=join0(R,P.tangent_constraints);auto W=annih(Q).vs();B A;
    for(int x:W){int t=0;for(int j=0;j<(int)W.size();j++)t|=par(sw(x)&W[j])<<j;A.add(t);}
    return A.d;
}

int lower=1,upper=5159;
vector<vector<int>> targets0;int dp[8]={0,1,5,9,17,21,29,37};
long long local_pass=0,flag_pass=0,source_pass=0,extension_total=0,dimension_pass=0,rank_pass=0;

using U64=uint64_t;
using Fit=array<U64,7>;
vector<pair<Fit,int>> targetfits;map<pair<Fit,int>,bool> fitcache;long long iso_pass=0;
int bit64(U64 x,int i){return (x>>i)&1;}
int polarity(U64 q,int a,int b){return bit64(q,a)^bit64(q,b)^bit64(q,a^b)^bit64(q,0);}
int member(const Fit&f,int x){int m=0;for(int i=0;i<3;i++)m|=bit64(f[i],x)<<i;return m;}
U64 sup(const Fit&f,int i){return i?f[i-1]:~U64(0);}
bool fulliso(const Fit&f,const Fit&g){
    int fc[8]={},gc[8]={};for(int x=0;x<64;x++){fc[member(f,x)]++;gc[member(g,x)]++;}
    for(int i=0;i<8;i++)if(fc[i]!=gc[i])return false;
    vector<int>ord;for(int x=1;x<64;x++)ord.push_back(x);
    sort(ord.begin(),ord.end(),[&](int x,int y){return make_pair(fc[member(f,x)],x)<make_pair(fc[member(f,y)],y);});
    B D;vector<int>P={0},X;for(int x:ord)if(D.rem(x)){
        D.add(x);X.push_back(x);int n=P.size();for(int i=0;i<n;i++)P.push_back(P[i]^x);
    }
    assert(X.size()==6);int Y[64]={};
    // At each depth the entire mapped partial span must preserve support membership
    // and all four forms on its intersections with the supports.
    function<bool(int,B)> dfs=[&](int k,B used){
        if(k==6)return true;
        int n=1<<k;
        for(int y=1;y<64;y++)if(used.rem(y)&&member(g,y)==member(f,X[k])){
            bool ok=true;for(int i=0;i<n;i++){Y[n+i]=Y[i]^y;if(member(g,Y[n+i])!=member(f,P[n+i])){ok=false;break;}}
            if(!ok)continue;
            for(int z=0;z<4&&ok;z++){
                B A;vector<int>I;
                for(int i=1;i<2*n;i++)if(bit64(sup(f,z),P[i])&&A.rem(P[i])){A.add(P[i]);I.push_back(i);}
                for(int i=0;i<(int)I.size()&&ok;i++)for(int j=i+1;j<(int)I.size();j++)
                    if(polarity(f[3+z],P[I[i]],P[I[j]])!=polarity(g[3+z],Y[I[i]],Y[I[j]])){ok=false;break;}
            }
            if(!ok)continue;B T=used;T.add(y);if(dfs(k+1,T))return true;
        }return false;
    };return dfs(0,B{});
}
Fit forms0(const B&R,const B&kk,const array<Packet*,4>&A){
    array<Lift,4>L={lift(R,kk,*A[0]),lift(R,kk,*A[1]),lift(R,kk,*A[2]),lift(R,kk,*A[3])};
    auto W=L[0].I.vs();assert(W.size()==6);int X[64]={};
    for(int x=1;x<64;x++){int i=__builtin_ctz((unsigned)x);X[x]=X[x^(1<<i)]^W[i];}
    Fit F={};for(int z=0;z<4;z++){
        B D;for(int x=0;x<64;x++)if(!L[z].I.rem(X[x])){D.add(x);if(z)F[z-1]|=U64(1)<<x;}
        auto C=D.vs();int n=C.size();int q[6][6]={};
        for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)q[i][j]=par(sw(L[z].get(X[C[i]]))&L[z].get(X[C[j]]));
        for(int x=0;x<(1<<n);x++){
            int w=0,b=0;for(int i=0;i<n;i++)if(x>>i&1){w^=C[i];for(int j=i+1;j<n;j++)if(x>>j&1)b^=q[i][j];}
            if(b)F[3+z]|=U64(1)<<w;
        }
    }return F;
}
bool fitok(const Fit&f,int amp){auto key=make_pair(f,amp);auto it=fitcache.find(key);if(it!=fitcache.end())return it->second;
    bool ok=false;for(auto&[g,a]:targetfits)if(a==amp&&fulliso(f,g)){ok=true;break;}fitcache[key]=ok;return ok;}
vector<int> dimrank(const B&R,const B&kk,const array<Packet*,4>&A){
    array<Lift,4>L={lift(R,kk,*A[0]),lift(R,kk,*A[1]),lift(R,kk,*A[2]),lift(R,kk,*A[3])};
    auto pr=[&](const B&T,int m){B B0;auto W=T.vs();for(int x:W){int r=0;for(int j=0;j<(int)W.size();j++){
        int c=0;for(int k=0;k<4;k++)if(m>>k&1)c^=par(sw(L[k].get(x))&L[k].get(W[j]));r|=c<<j;
    }B0.add(r);}return B0.d;};
    vector<int>S={pr(L[0].I,1)};
    for(int m=1;m<8;m++){
        B T=L[0].I;vector<int> J={0};for(int i=0;i<3;i++)if(m>>i&1){T=meet0(T,L[i+1].I);J.push_back(i+1);}
        S.push_back(T.d);
        for(int k=1;k<(1<<(int)J.size());k++){
            int mask=0;for(int i=0;i<(int)J.size();i++)if(k>>i&1)mask|=1<<J[i];S.push_back(pr(T,mask));
        }
    }return S;
}
bool poss(const B&S,const B&V,const array<B,8>&N,const vector<int>&t){
    if(S.d>5)return false;
    for(int m=1;m<8;m++){
        int req=N[m].d-(6-t[dp[m]]),a=inter(S,N[m]);
        if(req<a||req>a+5-S.d||req>inter(V,N[m]))return false;
    }return true;
}

long long visited_rows=0;
long long gauss0(int n,int k){if(k<0||k>n)return 0;long long g[15][15]={};for(int i=0;i<=n;i++){g[i][0]=1;for(int j=1;j<=i;j++)g[i][j]=g[i-1][j-1]+(1LL<<j)*g[i-1][j];}return g[n][k];}
// Enumerate all subspaces of dimension k in a supplied ordered basis.
void sub0(const vector<int>&L,int k,const function<void(const vector<int>&)>&visit){
    int n=L.size();if(k<0||k>n)return;
    for(int piv=0;piv<(1<<n);piv++)if(wt(piv)==k){
        vector<int> ps;vector<pair<int,int>>free;
        for(int i=0;i<n;i++)if(piv>>i&1){int j=ps.size();ps.push_back(i);for(int t=0;t<i;t++)if(!(piv>>t&1))free.push_back({j,t});}
        for(int x=0;x<(1<<(int)free.size());x++){
            vector<int>W;for(int i:ps)W.push_back(L[i]);
            for(int j=0;j<(int)free.size();j++)if(x>>j&1)W[free[j].first]^=L[free[j].second];visit(W);
        }
    }
}
void extend_exact(const B&S,const B&V,const array<B,8>&N,const vector<int>&t,const function<void(const B&)>&visit){
    B Q;for(int v:V.a)Q.add(S.rem(v));int n=Q.d,k=5-S.d;
    extension_total+=gauss0(n,k);
    // Select the least costly prescribed intersection in V/S.
    int chosen=-1,j0=0;B L0;long long best=gauss0(n,k)+1;
    for(int i=1;i<8;i++){
        B L;for(int v:meet0(N[i],V).a)L.add(S.rem(v));
        int j=N[i].d-6+t[dp[i]]-inter(S,N[i]);
        if(j<0||j>k||j>L.d||k-j>n-L.d)return;
        long long cost=gauss0(L.d,j)*gauss0(n-L.d,k-j)*(1LL<<((L.d-j)*(k-j)));
        if(cost<best){best=cost;chosen=i;j0=j;L0=L;}
    }
    assert(chosen>0);
    B P=L0;vector<int>C;for(int v:Q.vs())if(P.rem(v)){P.add(v);C.push_back(v);}
    assert((int)C.size()==n-L0.d);
    sub0(L0.vs(),j0,[&](const vector<int>&A){
        B P0;for(int a:A)P0.add(a);vector<int>U;for(int v:L0.vs())if(P0.rem(v)){P0.add(v);U.push_back(v);}
        sub0(C,k-j0,[&](const vector<int>&D){
            int z=U.size(),w=D.size();
            for(int h=0;h<(1<<(z*w));h++){
                B R=S;for(int a:A)R.add(a);
                for(int i=0;i<w;i++){
                    int v=D[i];for(int j=0;j<z;j++)if(h>>(i*z+j)&1)v^=U[j];R.add(v);
                }
                assert(R.d==5);visited_rows++;visit(R);
            }
        });
    });
}
void run_middle(){
    U key=code(ids);if(seen.count(key))return;
    for(auto G:gl){array<int,7> z;for(int i=0;i<7;i++)z[i]=G[ids[i]];seen.insert(code(z));}
    array<int,3>K={};
    for(int i=0;i<7;i++)for(int j=0;j<2;j++)for(int k=0;k<3;k++)
        if(P[ids[i]][j]>>k&1)K[k]|=1<<(2*i+j);
    B kk;for(int x:K)kk.add(x);if(kk.d!=3)return;profiles++;if(profiles<lower||profiles>upper)return;
    int ks[8];for(int i=0;i<8;i++)ks[i]=lin(K,i);
    int restricts[14];for(int i=0;i<14;i++)restricts[i]=P[ids[i/2]][i%2];
    auto rest=[&](int x){
        int v=0;while(x){int i=__builtin_ctz((unsigned)x);x&=x-1;v^=restricts[i];}return v;
    };
    Packet A[64];vector<int> low,mid,high;
    for(int I=0;I<64;I++){
        int w=wt(I);if(w>6){A[I].a=99;continue;}
        int mask=0;for(int i=0;i<6;i++)if(I>>i&1)mask|=3<<(2*i);
        vector<int>L,rad;
        for(int x:ks)if(!(x&mask))L.push_back(x);
        for(int x:L){bool ok=true;for(int y:L)if(par(sw(x)&y)){ok=false;break;}if(ok)rad.push_back(x);}
        int n=__builtin_ctz((unsigned)L.size()),r0=__builtin_ctz((unsigned)rad.size());
        int a=w+(n+r0)/2;A[I].a=a;if(a!=2&&a!=3&&a!=5&&a!=6)continue;
        for(int i=0;i<14;i++)if(mask>>i&1)A[I].tangent_constraints.add(1<<i);
        for(int v:L)A[I].tangent_constraints.add(sw(v));
        // Kernel of inactive coordinate restrictions, with representative lifts.
        int V[3]={},R[3]={};
        for(int i=0;i<12;i++)if(mask>>i&1){
            int x=restricts[i],u=1<<i;
            while(x){int j=31-__builtin_clz((unsigned)x);if(V[j]){x^=V[j];u^=R[j];}
                else{V[j]=x;R[j]=u;break;}}
            if(!x)A[I].N.add(u);
        }
        for(int x:rad){
            int u=sw(x),v=rest(u);
            while(v){int j=31-__builtin_clz((unsigned)v);assert(V[j]);v^=V[j];u^=R[j];}
            A[I].N.add(u);
        }
        assert(A[I].N.d==2*a-3);
        if(a==2)low.push_back(I);if(a==3)mid.push_back(I);if(a==5||a==6)high.push_back(I);
    }


    B V=annih(kk); // annihilator of K0 in the ambient covector space
    array<B,6> sourceV;
    for(int i=0;i<6;i++){
        B Q=kk;Q.add(1<<(2*i));Q.add(2<<(2*i));sourceV[i]=annih(Q);
    }
    for(int a:low)for(int b:mid)for(int m:mid){
        if(b>=m)continue;
        int h=a^b^m;if(A[h].a!=5&&A[h].a!=6)continue;
        triples++;
        array<Packet*,4> AA={&A[a],&A[b],&A[m],&A[h]};
        array<B,8>N;for(int I=1;I<8;I++)for(int i=0;i<3;i++)if(I>>i&1)N[I]=join0(N[I],AA[i+1]->N);
        // Separate target hypotheses. Any overlap of ambient normal spaces
        // whose images must be disjoint is necessarily in R.
        vector<pair<int,B>> possible;
        for(int ti=0;ti<(int)targets0.size();ti++){
            auto&t=targets0[ti];if(t.back()!=A[h].a)continue;B S=A[a].N;
            for(int i=1;i<8;i++)for(int j=i+1;j<8;j++)
                if(6-t[dp[i|j]]==12-t[dp[i]]-t[dp[j]])S=join0(S,meet0(N[i],N[j]));
            if(!poss(S,V,N,t))continue;
            bool ok=true;for(int i=0;i<4;i++){
                int r=polrank0(S,*AA[i]),want=i?t[dp[1<<(i-1)]+2]:t[0];
                if(r<want||r>want+2*(5-S.d))ok=false;
            }
            if(ok)possible.push_back({ti,S});
        }
        if(possible.empty())continue;local_pass++;
        int j1=a^b,j2=a^m;int J[4]={0,j1,j2,j1^j2};
        for(int f=1;f<64;f++){
            if(par(f&j1)||par(f&j2))continue;flags++;
            B S;bool vis[64]={},ok=true;
            for(int i=0;i<64;i++)if(!vis[i]&&!par(f&(i^h))){
                int x=0,c=0;for(int j:J){int z=i^j;vis[z]=true;if(A[z].a==2){c++;x^=A[z].N.vs()[0];}}
                if(!c){ok=false;break;}S.add(x);
            }
            if(!ok)continue;covered++;
            for(auto [ti,S0]:possible){
                auto&t=targets0[ti];B T=join0(S,S0);
                if(!poss(T,V,N,t))continue;flag_pass++;
                bool polok=true;for(int i=0;i<4;i++){
                    int r=polrank0(T,*AA[i]),want=i?t[dp[1<<(i-1)]+2]:t[0];
                    if(r<want||r>want+2*(5-T.d))polok=false;
                }
                if(!polok)continue;
                for(int src=0;src<6;src++){
                    B V0=sourceV[src];if(inter(T,V0)!=T.d||!poss(T,V0,N,t)||V0.d<5)continue;
                    source_pass++;
                    extend_exact(T,V0,N,t,[&](const B&R){
                        for(int I=1;I<8;I++)if(6-N[I].d+inter(R,N[I])!=t[dp[I]])return;
                        dimension_pass++;
                        if(!chronological(R,src))return;chrono++;
                        auto rr=dimrank(R,kk,AA);rr.push_back(A[h].a);
                        if(rr==t){rank_pass++;if(fitok(forms0(R,kk,AA),A[h].a)){iso_pass++;if(iso_pass<=3){cout<<"ISO survivor labels "<<a<<","<<b<<","<<m<<","<<h<<" flag "<<f<<" source "<<src<<" rows ";for(int v:R.vs())cout<<v<<",";cout<<" profile "<<profiles<<endl;}}}
                    });
                }
            }
        }
    }
}
void rec_zero(int i,int j){
    if(i==6){for(int k=0;k<15;k++){ids[6]=k;run_middle();}return;}
    for(int k=j;k<15;k++){ids[i]=k;rec_zero(i+1,k);}
}
int main(int argc,char**argv){
 if(argc==3){lower=stoi(argv[1]);upper=stoi(argv[2]);}
 int n,k;cin>>n>>k;assert(n>0&&k==54);for(int i=0;i<n;i++){vector<int> t(k);for(int &x:t)cin>>x;targets0.push_back(t);}
 int nf;cin>>nf;for(int i=0;i<nf;i++){Fit f;for(auto &x:f)cin>>x;int amp;cin>>amp;assert(amp==5||amp==6);targetfits.push_back({f,amp});assert(fulliso(f,f));}
    P.push_back({0,0});for(int x=1;x<8;x++)P.push_back({x,0});
    for(int x=1;x<8;x++)for(int y=x+1;y<8;y++)if(y<(x^y))P.push_back({x,y});
    assert(P.size()==15);
    auto mask=[](array<int,2> p){return (1<<0)|(1<<p[0])|(1<<p[1])|(1<<(p[0]^p[1]));};
    for(int a=1;a<8;a++)for(int b=1;b<8;b++)for(int c=1;c<8;c++){
        array<int,3> T={a,b,c};if(a==b||c==a||c==b||c==(a^b))continue;
        array<int,15> A;
        for(int i=0;i<15;i++){
            int m=mask({lin(T,P[i][0]),lin(T,P[i][1])});int j=0;while(mask(P[j])!=m)j++;A[i]=j;
        }gl.push_back(A);
    }

    assert(gl.size()==168);rec_zero(0,0);
    assert(profiles==5159&&seen.size()==581400);
    cout<<"range "<<lower<<","<<upper<<" profiles "<<profiles<<" triples "<<triples<<" local_pass "<<local_pass<<" flags "<<flags<<" covered "<<covered<<" flag_pass "<<flag_pass<<" source_pass "<<source_pass<<" extensions "<<extension_total<<" visited "<<visited_rows<<" dimension_pass "<<dimension_pass<<" chrono "<<chrono<<" rank_pass "<<rank_pass<<" iso_pass "<<iso_pass<<" distinct_fits "<<fitcache.size()<<"\n";
}
