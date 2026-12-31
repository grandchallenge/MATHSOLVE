\\ Exhaustive quartic residual norm test. Certified class/ray data, all dyadic/odd/real ramification directions.
need(c,msg)=if(!c,error(msg));
main()={
my(q=y^4-4*y^2+2,f=x^3+x^2-64,b,R,n,B,P2,P431,t,X,D,ray,H,p,z,c,W=List(),rows=List(),j0,odd,mat,K,w,v,F,s0=0,s1=0);
need(polisirreducible(q)&&polisirreducible(f),"field polynomials");
b=nfinit(q);R=rnfinit(b,f);n=nfinit(R);need(poldegree(n.pol)==12,"compositum degree");
t=rnfeltreltoabs(R,Mod(y,q));X=rnfeltreltoabs(R,Mod(x,f));D=2+t;
P2=idealprimedec(n,2);P431=idealprimedec(n,431);
j0=select(i->idealval(n,X,P2[i])==0,[1..#P2]);odd=select(i->P431[i].e==2,[1..#P431]);
need(#P2==3&&#j0==1&&#odd==4,"complete local branches");
need(vector(#P2,j,P2[j].e)==[4,4,4],"dyadic ramification");
need(!nfislocalpower(n,P2[j0[1]],D,2),"next layer nontrivial");
v=variable(n.pol);w=varlower("w",v);
B=bnfinit(subst(n.pol,v,w),1);need(bnfcertify(B)==1&&B.cyc==[4],"certified class group");
ray=bnrinit(B,[8*431,vector(B.sign[1],i,1)],1);
need(#ray.cyc==19&&vecprod(vector(#ray.cyc,i,ray.cyc[i]%2==0)),"all quadratic ray directions");
print("certified ray invariants ",ray.cyc);
for(i=1,#ray.cyc,
 H=matid(#ray.cyc);H[i,i]=2;p=bnrclassfield(ray,H,1);
 need(poldegree(p)==2,"quadratic class field");
 z=Mod(subst(liftall(polcoeff(p,1)^2-4*polcoeff(p,0)),w,v),n.pol);
 c=rnfeltnorm(R,rnfeltabstorel(R,z));z=z/rnfeltreltoabs(R,c);
 F=idealfactor(n,z);
 need(vecprod(vector(matsize(F)[1],j,F[j,2]%2==0||setsearch([2,431],F[j,1].p))),"outside S parity");
 listput(W,z);
 listput(rows,concat(vector(#P2,j,(1-nfhilbert(n,z,D,P2[j]))/2),vector(#odd,j,idealval(n,z,P431[odd[j]])%2)));
);
mat=matrix(#rows[1],#W,i,j,Mod(rows[j][i],2));K=matker(mat);
need(matrank(mat)==6&&matsize(K)[2]==13,"local norm matrix rank");
for(i=1,matsize(K)[2],
 z=prod(j=1,#W,if(lift(K[j,i]),W[j],1));
 if(nfislocalpower(n,P2[j0[1]],z,2),s0++,need(nfislocalpower(n,P2[j0[1]],z*D,2),"free ordinary projection must vanish");s1++);
);
need(s0+s1==13,"all kernel directions tested");
print("PASS complete norm intersection, rank6, kernel13, ordinary square or next-layer class: ",s0," + ",s1);
print("CERTIFICATE_COMPLETE")
};
iferr(main(),E,print("ERROR ",E);quit(1));quit(0);
