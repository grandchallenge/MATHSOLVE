\\ Exact Neron-normalized ordinary analytic ledger. No BSD or algebraic characteristic oracle.
need(c,msg)=if(!c,error(msg));
main()={
  my(models=[[1,-1,1,0,0],[1,0,0,-2,1],[1,0,0,-2,-159],[1,0,0,-7,-8],[1,1,0,2,-1]],
     Ns=[53,61,4983,1607,1439],degrees=[1,1,4,2,2],lead=[0,0,3,1,1],
     E,N,M,s,alpha,a,prev,q,v,P,j0,der,root,limit);
  for(k=1,#models,
    E=ellinit(models[k]);N=ellglobalred(E)[1];need(N==Ns[k],"curve identity");
    a=ellap(E,2);need(abs(a)==1,"ordinary");
    alpha=1;for(j=2,16,if((alpha^2-a*alpha+2)%2^j,alpha+=2^(j-1)));
    need((alpha^2-a*alpha+2)%2^16==0,"unit root");alpha=Mod(alpha,2^16);
    [M,s]=msfromell(E,1);need(mseval(M,s,[oo,0])==0,"central zero");
    prev=[2*mseval(M,s,[oo,1/2])];
    limit=6;
    for(n=2,limit,
      q=vector(2^(n-2),i,2*mseval(M,s,[oo,lift(Mod(5,2^n)^(i-1))/2^n]));
      need(vecprod(vector(#q,i,denominator(q[i])==1)),"half integrality");
      if(n==3,need((q[1]==q[2])==(k>=3),"exact quadratic character zero test");print(N," exact signed conductor-8 symbol sum=",q[1]-q[2]));
      v=vector(#q,i,alpha^-n*(q[i]-alpha^-1*prev[(i-1)%#prev+1]));
      need(sum(i=1,#v,v[i])==0,"augmentation");
      if(n==6,
        P=sum(i=1,#v,Mod(lift(v[i])%2,2)*(1+x)^(i-1));
        need(P!=0,"nonzero residual measure");
        j0=valuation(P,x);
        der=lift(sum(i=1,#v,(i-1)*v[i]))%16;
        need(j0==degrees[k]&&der!=0&&valuation(der,2)==lead[k],"exact analytic ledger");
        print(N," mu=0 lambda=",j0," derivative mod16=",der," e=",valuation(der,2))
      );
      prev=q
    );
    if(k>=4,print(N," exact nonzero distinguished root=-2 by degree two and exact character zero"))
  );
  print("CERTIFICATE_COMPLETE");
};
iferr(main(),E,print("ERROR ",E);quit(1));quit(0);
