// Exact no-middle local support geometry, shared rowspace necessary census.
#define main two_low_predecessor_main
#include "det3_seven_two_low_polar_replay.cpp"
#undef main
long long localok=0,quadok=0,extpol=0,polar_survive=0;
B meet0(const B&A,const B&C){
    B T;auto v=A.vs();
    for(int x=0;x<(1<<A.d);x++){
        int z=0;for(int i=0;i<A.d;i++)if(x>>i&1)z^=v[i];
        if(!C.rem(z))T.add(z);
    }return T;
}
B join0(const B&A,const B&C){B T=A;for(int x:C.a)T.add(x);return T;}
int polrank0(const B&R,const Packet&P){
    B Q=join0(R,P.tangent_constraints);auto W=annih(Q).vs();B A;
    for(int x:W){int t=0;for(int j=0;j<(int)W.size();j++)t|=par(sw(x)&W[j])<<j;A.add(t);}
    return A.d;
}
bool feasible_rows(const B&S,const array<Packet*,3>&H,const Packet&low){
    if(S.d>5)return false;
    for(auto p:H)if(inter(S,p->N)>2)return false;
    for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){
        B N=join0(H[i]->N,H[j]->N);
        if(N.d-inter(S,N)<6)return false;
    }
    if(polrank0(S,low)>2*(5-S.d))return false;
    for(auto p:H)if(polrank0(S,*p)>2*(5-S.d))return false;
    return true;
}
void run_zero(){
    U key=code(ids);if(seen.count(key))return;
    for(auto G:gl){array<int,7> z;for(int i=0;i<7;i++)z[i]=G[ids[i]];seen.insert(code(z));}
    array<int,3>K={};
    for(int i=0;i<7;i++)for(int j=0;j<2;j++)for(int k=0;k<3;k++)
        if(P[ids[i]][j]>>k&1)K[k]|=1<<(2*i+j);
    B kk;for(int x:K)kk.add(x);if(kk.d!=3)return;profiles++;
    int ks[8];for(int i=0;i<8;i++)ks[i]=lin(K,i);
    int restricts[14];for(int i=0;i<14;i++)restricts[i]=P[ids[i/2]][i%2];
    auto rest=[&](int x){
        int v=0;while(x){int i=__builtin_ctz((unsigned)x);x&=x-1;v^=restricts[i];}return v;
    };
    Packet A[64];vector<int> low,mid;
    for(int I=0;I<64;I++){
        int w=wt(I);if(w>4){A[I].a=99;continue;}
        int mask=0;for(int i=0;i<6;i++)if(I>>i&1)mask|=3<<(2*i);
        vector<int>L,rad;
        for(int x:ks)if(!(x&mask))L.push_back(x);
        for(int x:L){bool ok=true;for(int y:L)if(par(sw(x)&y)){ok=false;break;}if(ok)rad.push_back(x);}
        int n=__builtin_ctz((unsigned)L.size()),r0=__builtin_ctz((unsigned)rad.size());
        int a=w+(n+r0)/2;A[I].a=a;if(a!=2&&a!=4)continue;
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
        if(a==2)low.push_back(I);if(a==4)mid.push_back(I);
    }

    // Empty label cannot be the full constant low: its polar rank on W is at least 2.
    for(int a:low)if(a)for(int mi=0;mi<(int)mid.size();mi++)for(int mj=mi+1;mj<(int)mid.size();mj++){
        int b=mid[mi],m=mid[mj],h=a^b^m;
        if(h<=m||A[h].a!=4)continue;
        triples++;
        array<Packet*,3>H={&A[b],&A[m],&A[h]};
        B S0=A[a].N;
        for(int i=0;i<3;i++)for(int j=i+1;j<3;j++)S0=join0(S0,meet0(H[i]->N,H[j]->N));
        if(!feasible_rows(S0,H,A[a]))continue;localok++;
    }
}
void rec_zero(int i,int j){
    if(i==6){for(int k=0;k<15;k++){ids[6]=k;run_zero();}return;}
    for(int k=j;k<15;k++){ids[i]=k;rec_zero(i+1,k);}
}
int main(){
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
    assert(profiles==5159&&seen.size()==581400&&triples==1007507&&localok==0);
    cout<<"PASS no-middle local common-polar exclusion: profiles="<<profiles
        <<" label quadruples="<<triples<<" survivors="<<localok<<"\n";
    return 0;
}
