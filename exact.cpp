// Exhaustive audit. Weights 2*i and 2*i+1 count non-neighbours and neighbours of z.
// Fix z=0. For every plain-class colouring, the linked cells optimize independently.
// Output columns: order, ordered vectors, dihedral orbits, maximum minimum cost.
#include <cstdio>
#include <cstdlib>
#include <algorithm>
using namespace std;
int a[10],maxima[27];long long counts[27],orbits[27];
bool canonical(){
  for(int direction : {-1,1}) for(int p=0;p<5;p++) {
    for(int i=0;i<10;i++){
      int j=2*((p+5+direction*(i/2))%5)+i%2;
      if(a[j]>a[i]) break;
      if(a[j]<a[i]) return false;
    }
  }return true;
}
int exact(){
  int best=10000;
  for(int p=0;p<32;p++){
    int cost=0;
    for(int i=0;i<5;i++){
      int l=(i+4)%5, r=(i+1)%5;
      int L=(p>>l)&1, R=(p>>r)&1, M=(p>>i)&1;
      if(R==M)cost+=a[2*i]*a[2*r];
      cost+=a[2*i+1]*min(1+(1-L)*a[2*l]+(1-R)*a[2*r],L*a[2*l]+R*a[2*r]);
    }best=min(best,cost);
  }return best;
}
void rec(int i,int remain,int N){
  if(i==9){
    a[i]=remain;counts[N]++;
    if(!canonical()) return;
    orbits[N]++;
    int cost=exact(); maxima[N]=max(maxima[N],cost);
  }else for(int k=0;k<=remain;k++){a[i]=k;rec(i+1,remain-k,N);}
}
int main(){for(int N=5;N<=26;N++){
 rec(0,N-1,N);printf("%d %lld %lld %d\n",N,counts[N],orbits[N],maxima[N]);fflush(stdout);
 int m=N/5,r=N%5; if(maxima[N]!=m*m+(r>=3)*m+(r==2&&m>=2)) abort();
}}
