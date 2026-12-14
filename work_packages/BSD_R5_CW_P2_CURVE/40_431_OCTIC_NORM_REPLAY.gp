\\ Explicit positive witness; no class group search or analytic data.
need(c,msg)=if(!c,error(msg));
main()={
my(q=y^8-8*y^6+20*y^4-16*y^2+2,f=x^3+x^2-64,b,R,n,P2,P431,t,X,D,z,Z,c,F,j0,odd);
need(polisirreducible(q)&&polisirreducible(f),"field polynomials");
b=nfinit(q);R=rnfinit(b,f);n=nfinit(R);
need(poldegree(n.pol)==24,"compositum");
t=rnfeltreltoabs(R,Mod(y,q));X=rnfeltreltoabs(R,Mod(x,f));D=2+t;
P2=idealprimedec(n,2);P431=idealprimedec(n,431);
j0=select(i->idealval(n,X,P2[i])==0,[1..#P2]);
odd=select(i->P431[i].e==2,[1..#P431]);
need(#P2==3&&#j0==1&&#odd==4,"actual local branches");
need(vector(#P2,i,P2[i].e)==[8,8,8],"split cubic dyadic extension");
z=(-157192525/8*y^7+349325953/16*y^6+2126930189/16*y^5-2363318201/16*y^4-1830861237/8*y^3+4068687989/16*y^2+127319221/4*y-141469531/4)*x^2+(-737690517/8*y^7+1639355577/16*y^6+9981493909/16*y^5-11090841777/16*y^4-8592068693/8*y^3+19093990269/16*y^2+597497765/4*y-663903907/4)*x+(-340528171*y^7+756749263/2*y^6+4607595985/2*y^5-5119686333/2*y^4-3966218040*y^3+8814050639/2*y^2+551626506*y-612934497);
Z=rnfeltreltoabs(R,z);need(Z!=0,"nonzero");
F=idealfactor(n,Z);need(matsize(F)[1]==0,"global unit");
c=rnfeltnorm(R,rnfeltabstorel(R,Z));
need(matsize(nffactor(b,x^2-c))[1]==2,"relative norm square");
need(vector(#P2,j,nfhilbert(n,Z,D,P2[j]))==[1,1,1],"dyadic norm annihilator");
need(vector(#odd,j,idealval(n,Z,P431[odd[j]])%2)==[0,0,0,0],"odd norm annihilator");
need(!nfislocalpower(n,P2[j0[1]],D,2),"next layer genuinely quadratic");
need(!nfislocalpower(n,P2[j0[1]],Z,2),"ordinary nonzero");
need(!nfislocalpower(n,P2[j0[1]],Z*D,2),"ordinary outside cyclotomic torsion");
print("PASS exact unit, relative square norm, all local annihilator conditions, nonzero free ordinary projection");
print("CERTIFICATE_COMPLETE");
};
iferr(main(),E,print("ERROR ",E);quit(1));quit(0);
