\\ Exact finite-source controls, not a direct modular Chern-cocycle evaluation.
need(c,msg)=if(!c,error(msg));
main()={
my(models=[[1,-1,1,0,0],[1,0,0,-2,1],[1,0,0,-2,-159],[1,0,0,-7,-8],[1,1,0,2,-1],[1,0,0,0,-1]],
Ns=[53,61,4983,1607,1439,431],As=[13,7,19,17,19,11],
cs=[41,65,97,121,97,145],ds=[17,121,137,257,401,233],
bs=[1,1,2,2,2,2],zs=[0,0,2,0,0,0],qs=[0,0,0,0,0,4],
coords=[[-2,1,-1,1],[1,0,-1,1],[2,2,-3,0],[0,0,1,0],[-2,0,-1,-2],[0,1,0,0]],
E,N,A,c,d,M,s,v,r,P,B,SL,L,m,raw,w,f,root,F,Q,T,K,n0,degree,b0,d0);
for(k=1,#models,
 E=ellinit(models[k]);N=ellglobalred(E)[1];A=As[k];c=cs[k];d=ds[k];
 need(N==Ns[k]&&ellrootno(E)==-1&&abs(ellap(E,2))==1,"actual identity");
 need(isprime(A)&&gcd(A,2*N)==1&&ellap(E,A)%2,"extra Euler unit");
 need(gcd(c*d,6*N*A)==1&&gcd(c,d)==1&&c%8==1&&d%8==1,"legitimate smoothers");
 [M,s]=msfromell(E,-1);
 r=[1,c%A,lift(Mod(d,A)^-1),lift(Mod(c,A)/Mod(d,A))];
 v=vector(4,i,2*mseval(M,s,[oo,r[i]/A]));
 need(v==coords[k]&&sum(i=1,4,v[i])%2,"actual odd second difference");
 \\ Augmentation of exact source coefficient is odd: exponents and signs do not affect mod(2,U).
 need((c^2*d^2*v[1]-c*d^2*v[2]-c^2*d*v[3]+c*d*v[4])%2,"unit smoothing");
 \\ This one primitive character is an independent finite reciprocity measurement.
 [M,s]=msfromell(E,1);
 v=vector(32,i,2*mseval(M,s,[oo,lift(Mod(5,128)^(i-1))/128]));
 need(vecprod(vector(#v,i,denominator(v[i])==1)),"integral signs");
 P=lift(Mod(sum(i=1,#v,v[i]*x^(i-1)),x^16+1));
 raw=valuation(Mod(1,2)*subst(P,x,1+y),y);
 need(raw==bs[k]+zs[k]+qs[k]&&raw<16,"exact source character order");
 B=bs[k]+zs[k];L=1;while(L<=B,L*=2);m=4*L;
 \\ Explicit zero-period parabolic path with nonsquare numerator for the uniform proof.
 b0=12*N-1;d0=1-4*N;
 T=[1,-3;0,1]*[1,0;-2*N,1]*[1,2;0,1];
 need(matdet(T)==1&&T[1,2]==b0&&T[2,2]==d0&&gcd(b0,N)==1&&kronecker(d0,b0)==-1,"zero-period Jacobi path");
 print("PASS N=",N," A=",A," cusp periods=",coords[k]," unit source order=",raw," finite degree=",L);
 if(N==431||N==1439,
  f=if(N==431,x^3+x^2-64,x^3+5*x^2+32*x-64);
  w=if(N==431,(-57*x^2+191*x+72)/32,(21*x^2+137*x)/16+55);
  need(norm(Mod(w,f))==1/4,"norm square");
  root=lift(polrootsmod(f,17));need(#root==1&&root[1]==if(N==431,15,7),"actual rational 2-torsion branch");
  need(17%m==1&&gcd(17,6*N*A*c*d)==1,"full finite-level splitting");
  need(kronecker(lift(Mod(subst(w,x,root[1]),17)),17)==-1,"nonzero residual target");
  F=ellinit(E,17);Q=if(N==431,[1,0],[0,4]);
  need(ellisoncurve(F,Q)&&ellgroup(F)==if(N==431,[20],[14]),"actual finite elliptic group");
  need(kronecker(4*Q[1]-root[1],17)==-1,"actual point in nonzero Kummer class");
  need(ellmul(F,Q,ellcard(F)/2)!=[0],"not twice a point");
  SL=6*2^(3*(valuation(m,2)-1));
  degree=SL/m*(A^2-1)*(N+1)/2;
  need(degree==if(N==431,4976640,49766400),"shallower flat covering");
  print("PASS N=",N," target F17 point=",Q," group=",ellgroup(F)," flat degree=",degree)
 )
);
print("CERTIFICATE_COMPLETE")
};
iferr(main(),E,print("ERROR ",E);quit(1));quit(0);
