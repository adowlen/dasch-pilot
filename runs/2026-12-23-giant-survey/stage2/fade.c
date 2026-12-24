// Exact search of one star's nights for a fade, as defined in plan.md version 2. Magnitudes: larger is fainter.
// For every run of nights [i,j]: 180 d to 25 yr long, >=5 nights, >=2 camera series, and in terms of B = median of all OTHER nights:
//   depth = median(inside) - B >= mindepth;  median of the brightest quarter inside - B >= 0.25;
//   |median(5 nights before) - B| <= 0.25 and the same for the 5 after;  depth >= 3 * 1.4826 * MAD(other nights).
// Returns the deepest such run (ties: more nights). Rank trees make every median exact.
// Speed: B must lie within 0.25 of the 5 nights before, so a run can only win if at least half its nights are fainter than (before - 0.25 + depth needed).
// Runs failing that count are passed over, and the trees are brought up to date only when a run passes it. The answer is unchanged.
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
    u64 S=0; int lazy=!(mode&1),tr=lazy?-1:i,cnt=0; double L=bf[i]-.25+(best>mindepth?best:mindepth)-1e-9; if(!lazy){memset(I,0,(N+1)*4);memcpy(O,O0,(N+1)*4);}
    for(int j=i;j<n-5;j++){ if(mask&&mask[j])break; double d=jd[j]-jd[i];if(d>maxd)break; S|=ser[j]; cnt+=m[j]>=L; if(!lazy){add(I,N,r[j],1);add(O,N,r[j],-1);}
      int c=j-i+1; if(c<5||d<mind||__builtin_popcountll(S)<2||n-c<10)continue;
      if(lazy){ if(2*cnt<c||fabs(bf[i]-af[j])>.5+1e-9)continue; if(tr<0){memset(I,0,(N+1)*4);memcpy(O,O0,(N+1)*4);tr=i;} for(;tr<=j;tr++){add(I,N,r[tr],1);add(O,N,r[tr],-1);} }
      double B=tmed(O,lim,s,n-c),depth=tmed(I,lim,s,c)-B; if(depth<mindepth||depth<best||(depth==best&&c<=out[3]))continue;
      if(!(mode&1)&&(fabs(bf[i]-B)>.25||fabs(af[j]-B)>.25))continue;
      int q=(c+3)/4; double bq=q%2?s[kth(I,lim,q/2+1)]:.5*(s[kth(I,lim,q/2)]+s[kth(I,lim,q/2+1)]); if(bq-B<.25)continue;
      int k=0;for(int a=0;a<n;a++)if(a<i||a>j)w[k++]=fabs(m[a]-B); double sc=1.4826*med(w,k); if(depth<3*sc)continue;
      best=depth;found=1;out[0]=i;out[1]=j;out[2]=depth;out[3]=c;out[4]=B;out[5]=sc;out[6]=bq-B;}}
  free(s);free(w);free(bf);free(af);free(r);free(I);free(O);free(O0);free(idx);return found;}
// Median by selection; the same value as med(), faster.
static double qmed(double*v,int n){int k=n/2,l=0,h=n-1;while(l<h){double p=v[(l+h)/2];int i=l,j=h;while(i<=j){while(v[i]<p)i++;while(v[j]>p)j--;if(i<=j){double t=v[i];v[i]=v[j];v[j]=t;i++;j--;}}if(k<=j)h=j;else if(k>=i)l=i;else break;}
  if(n%2)return v[k];double b=v[0];for(int i=1;i<k;i++)if(v[i]>b)b=v[i];return .5*(b+v[k]);}
// Camera zero points from overlaps (README, 'corrected again'). Plates in date order, cameras numbered alphabetically. The camera with the most plates is the reference.
// The others, most plates first, are shifted by the median of plate minus median of its neighbors (other cameras, within w days, at least 5), magnitudes as they stand; 5 passes.
// out[c] = total shift to subtract; good[c] = plates that count (under 20: not shifted; -1: reference or absent).
void shifts(int n,const double*jd,const double*mag,const int*cam,int nc,double w,double*out,int*good){
  double*m=malloc(n*8),*q=malloc(n*8),*v=malloc(n*8);int*A=malloc(n*4),*B=malloc(n*4),*cnt=calloc(nc,4),*ord=malloc(nc*4),no=0,a=0,b=0;memcpy(m,mag,n*8);
  for(int i=0;i<n;i++){cnt[cam[i]]++;while(jd[a]<jd[i]-w)a++;while(b<n&&jd[b]<=jd[i]+w)b++;A[i]=a;B[i]=b;}
  for(int c=0;c<nc;c++){out[c]=0;good[c]=-1;if(!cnt[c])continue;int k=no++;while(k>0&&cnt[ord[k-1]]<cnt[c]){ord[k]=ord[k-1];k--;}ord[k]=c;}
  for(int p=0;p<5;p++)for(int o=1;o<no;o++){int c=ord[o],g=0;if(p&&good[c]<20)continue;
    for(int i=0;i<n;i++)if(cam[i]==c){int k=0;for(int j=A[i];j<B[i];j++)if(cam[j]!=c)v[k++]=m[j];if(k>=5)q[g++]=m[i]-qmed(v,k);}
    good[c]=g;if(g<20)continue;double d=qmed(q,g);out[c]+=d;for(int i=0;i<n;i++)if(cam[i]==c)m[i]-=d;}
  free(m);free(q);free(v);free(A);free(B);free(cnt);free(ord);}
