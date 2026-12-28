#include <stdio.h>
#include <stdlib.h>
#include <gmp.h>
static void f(mpz_t out, mpz_t x, mpz_t c, mpz_t n){
  mpz_mul(out,x,x); mpz_add(out,out,c); mpz_mod(out,out,n);
}
int main(int argc,char**argv){
  if(argc<2){fprintf(stderr,"usage: %s N [c]\n",argv[0]);return 2;}
  mpz_t n,x,y,ys,q,g,t,c,d; mpz_inits(n,x,y,ys,q,g,t,c,d,NULL);
  mpz_set_str(n,argv[1],10);
  if(mpz_even_p(n)){puts("2 0");return 0;}
  unsigned long C = argc>2?strtoul(argv[2],0,10):1;
  mpz_set_ui(c,C);
  mpz_set_ui(y,2); mpz_set_ui(q,1); mpz_set_ui(g,1);
  unsigned long r=1,m=128,k=0; unsigned long long steps=0;
  while(mpz_cmp_ui(g,1)==0){
    mpz_set(x,y);
    for(unsigned long i=0;i<r;i++){f(y,y,c,n);}
    k=0;
    while(k<r && mpz_cmp_ui(g,1)==0){
      mpz_set(ys,y);
      unsigned long lim = (r-k<m)?(r-k):m;
      for(unsigned long i=0;i<lim;i++){
        f(y,y,c,n); mpz_sub(t,x,y); mpz_abs(t,t); mpz_mul(q,q,t); mpz_mod(q,q,n); steps++;
      }
      mpz_gcd(g,q,n); k+=m;
    }
    r*=2;
  }
  if(mpz_cmp(g,n)==0){
    do{ f(ys,ys,c,n); mpz_sub(t,x,ys); mpz_abs(t,t); mpz_gcd(g,t,n); steps++; }while(mpz_cmp_ui(g,1)==0);
  }
  if(mpz_cmp_ui(g,1)>0 && mpz_cmp(g,n)<0){ gmp_printf("%Zd %llu\n",g,steps); return 0; }
  printf("FAIL %llu\n",steps); return 1;
}
