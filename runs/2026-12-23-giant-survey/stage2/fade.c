// Exact search of one star's nights for a fade, as defined in plan.md version 2. Magnitudes: larger is fainter.
// For every run of nights [i,j]: 180 d to 25 yr long, >=5 nights, >=2 camera series, and in terms of B = median of all OTHER nights:
//   depth = median(inside) - B >= mindepth;  median of the brightest quarter inside - B >= 0.25;
//   |median(5 nights before) - B| <= 0.25 and the same for the 5 after;  depth >= 3 * 1.4826 * MAD(other nights).
// Returns the deepest such run (ties: more nights). Rank trees make every median exact.
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u64;
static int cmpd(const void*a,const void*b){double x=*(double*)a,y=*(double*)b;return (x>y)-(x<y);}
static double med(double*v,int n){qsort(v,n,sizeof(double),cmpd);return n%2?v[n/2]:.5*(v[n/2-1]+v[n/2]);}
static int kth(const int*T,int L,int k){int p=0;for(int s=L;s;s>>=1)if(T[p+s]<k){p+=s;k-=T[p];}return p;} // 0-based rank of k-th smallest (k from 1)
static void add(int*T,int n,int i,int d){for(i++;i<=n;i+=i&-i)T[i]+=d;}
typedef struct{double*s;int*T;int L;}Q;
static double tmed(const int*T,int L,const double*s,int n){return n%2?s[kth(T,L,n/2+1)]:.5*(s[kth(T,L,n/2)]+s[kth(T,L,n/2+1)]);}
// mode bits: 1 = skip the before/after rule (not used in the survey, for tests only)
int fade(int n,const double*jd,const double*m,const u64*ser,const char*mask,double mindepth,double mind,double maxd,int mode,double*out){
  if(n<15)return 0; int N=1;while(N<n+1)N<<=1; double*s=malloc(n*8),*w=malloc(n*8),*bf=malloc(n*8),*af=malloc(n*8);int*r=malloc(n*4),*I=malloc((N+1)*4),*O=malloc((N+1)*4),*O0=calloc(N+1,4),*idx=malloc(n*4);
  // ranks, ties broken by position
  memcpy(s,m,n*8);qsort(s,n,8,cmpd);{int*c=calloc(n,4);for(int i=0;i<n;i++){int a=0,b=n;while(a<b){int h=(a+b)/2;if(s[h]<m[i])a=h+1;else b=h;}while(c[a])a++;c[a]=1;r[i]=a;}free(c);}
  for(int i=0;i<n;i++)add(O0,N,r[i],1);
  for(int i=0;i<n;i++){double t[5];bf[i]=af[i]=NAN;if(i>=5){for(int k=0;k<5;k++)t[k]=m[i-5+k];bf[i]=med(t,5);}if(i+5<n){for(int k=0;k<5;k++)t[k]=m[i+1+k];af[i]=med(t,5);}}
  double best=-1;int found=0; int lim=N>>1; double all=n%2?s[n/2]:.5*(s[n/2-1]+s[n/2]);(void)all;(void)idx;(void)lim;
  for(int i=5;i<n-9;i++){ if(mask&&mask[i])continue;
    memset(I,0,(N+1)*4);memcpy(O,O0,(N+1)*4);u64 S=0;
    for(int j=i;j<n-5;j++){ if(mask&&mask[j])break; double d=jd[j]-jd[i];if(d>maxd)break; add(I,N,r[j],1);add(O,N,r[j],-1);S|=ser[j];
      int c=j-i+1; if(c<5||d<mind||__builtin_popcountll(S)<2||n-c<10)continue;
      double B=tmed(O,lim,s,n-c),depth=tmed(I,lim,s,c)-B; if(depth<mindepth||depth<best||(depth==best&&c<=out[3]))continue;
      if(!(mode&1)&&(fabs(bf[i]-B)>.25||fabs(af[j]-B)>.25))continue;
      int q=(c+3)/4; double bq=q%2?s[kth(I,lim,q/2+1)]:.5*(s[kth(I,lim,q/2)]+s[kth(I,lim,q/2+1)]); if(bq-B<.25)continue;
      int k=0;for(int a=0;a<n;a++)if(a<i||a>j)w[k++]=fabs(m[a]-B); double sc=1.4826*med(w,k); if(depth<3*sc)continue;
      best=depth;found=1;out[0]=i;out[1]=j;out[2]=depth;out[3]=c;out[4]=B;out[5]=sc;out[6]=bq-B;}}
  free(s);free(w);free(bf);free(af);free(r);free(I);free(O);free(O0);free(idx);return found;}
