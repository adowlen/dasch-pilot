/* Window search for slow fades (sign=+1) or brightenings (sign=-1).
   Input: plate-level differential magnitudes of one star, sorted by night. */
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define MAXS 64
static int cmp(const void*a,const void*b){double x=*(double*)a,y=*(double*)b;return (x>y)-(x<y);}
static double med(double*a,int n){ if(n<=0) return NAN; qsort(a,n,sizeof(double),cmp); return n&1?a[n/2]:0.5*(a[n/2-1]+a[n/2]); }
static unsigned long long rs; static double rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (rs>>11)*(1.0/9007199254740992.0);}
static double flank_max=0.15, edge_min=0.15;
/* out: 14 numbers per event: i,j(night idx),t0,t1,D,score,nnights,nagree,ndisagree,fb,fa,nfb,nfa,sc */
#define NO 14
int search(int np,const int*night,const double*tn,const int*ser,const double*x0,const double*csd,double sign,unsigned long long seed,
           int want2,double minscore,int maxev,double*out,int*maskio,int nn,double*nightval,double*zero,double*ssig){
  if(np<20||nn<15) return 0;
  double*tmp=malloc(sizeof(double)*(np+8)),*x=malloc(sizeof(double)*np); int cnt[MAXS]={0}; double cmed[MAXS];
  for(int s=0;s<MAXS;s++){zero[s]=NAN;ssig[s]=NAN;}
  for(int s=0;s<MAXS;s++){int k=0;for(int p=0;p<np;p++)if(ser[p]==s)tmp[k++]=x0[p]; cnt[s]=k; if(k>=20) zero[s]=med(tmp,k); k=0; for(int p=0;p<np;p++)if(ser[p]==s)tmp[k++]=csd[p]; if(k) cmed[s]=med(tmp,k)+1e-3;}
  /* units: one value per series per night */
  int*un=malloc(sizeof(int)*np),*us=malloc(sizeof(int)*np),nu=0; double*uv=malloc(sizeof(double)*np),*ur=malloc(sizeof(double)*np);
  int p=0; while(p<np){int q=p; while(q<np&&night[q]==night[p])q++; for(int a=p;a<q;a++){int s=ser[a],dup=0; if(cnt[s]<20)continue; for(int b=p;b<a;b++)if(ser[b]==s)dup=1; if(dup)continue;
      int k=0; double r=0; for(int b=a;b<q;b++)if(ser[b]==s){tmp[k++]=sign*(x0[b]-zero[s]); r+=csd[b]/cmed[s];} un[nu]=night[p];us[nu]=s;uv[nu]=med(tmp,k); r/=k; ur[nu]=r>1?r:1; nu++;} p=q;}
  if(seed){ rs=seed*0x9E3779B97F4A7C15ULL+88172645463325252ULL; for(int i=0;i<20;i++)rnd(); int*id=malloc(sizeof(int)*nu);
    for(int s=0;s<MAXS;s++){int k=0;for(int u=0;u<nu;u++)if(us[u]==s)id[k++]=u; for(int a=k-1;a>0;a--){int b=(int)(rnd()*(a+1)); double t=uv[id[a]];uv[id[a]]=uv[id[b]];uv[id[b]]=t; t=ur[id[a]];ur[id[a]]=ur[id[b]];ur[id[b]]=t;}} free(id);}
  for(int s=0;s<MAXS;s++) if(cnt[s]>=20){int k=0; for(int u=0;u<nu;u++)if(us[u]==s)tmp[k++]=uv[u]; double m=med(tmp,k); k=0; for(int u=0;u<nu;u++)if(us[u]==s)tmp[k++]=fabs(uv[u]-m); double q=1.4826*med(tmp,k); ssig[s]=q>0.05?q:0.05;}
  /* nights */
  double*v=calloc(nn,sizeof(double)),*g=calloc(nn,sizeof(double)); int*c=calloc(nn,sizeof(int)),*first=malloc(sizeof(int)*(nn+1)); for(int i=0;i<=nn;i++)first[i]=nu; 
  for(int u=nu-1;u>=0;u--)first[un[u]]=u; for(int i=nn-1;i>=0;i--)if(first[i]>first[i+1])first[i]=first[i+1];
  for(int u=0;u<nu;u++){double e=ssig[us[u]]*ur[u]; v[un[u]]+=uv[u]; g[un[u]]+=e*e; c[un[u]]++;}
  int*ix=malloc(sizeof(int)*nn),m=0; for(int i=0;i<nn;i++){ if(c[i]){ v[i]/=c[i]; g[i]/=(double)c[i]*c[i]; ix[m++]=i; nightval[i]=v[i]; } else nightval[i]=NAN; }
  /* year-to-year wander */
  double yb[400],eb[400]; int ny=0; int a=0; while(a<m){int b=a;double yr=floor(tn[ix[a]]),ss=0;int k=0;while(b<m&&floor(tn[ix[b]])==yr){tmp[k++]=v[ix[b]];ss+=g[ix[b]];b++;} if(k>=3&&ny<400){yb[ny]=med(tmp,k);eb[ny++]=1.571*ss/k/k;} a=b;}
  double sc2=0.01; if(ny>=5){double t2[400]; memcpy(t2,yb,sizeof(double)*ny); double mm=med(t2,ny); for(int i=0;i<ny;i++)t2[i]=fabs(yb[i]-mm); double q=1.4826*med(t2,ny); double e=med(eb,ny); sc2=q*q-e; if(sc2<0.0009)sc2=0.0009;}
  double*fb=malloc(sizeof(double)*m),*fa=malloc(sizeof(double)*m); int*nb=malloc(sizeof(int)*m),*na=malloc(sizeof(int)*m);
  for(int i=0;i<m;i++){int k=0; for(int q=i-1;q>=0&&k<10&&tn[ix[i]]-tn[ix[q]]<=10;q--)tmp[k++]=v[ix[q]]; nb[i]=k; fb[i]=k>=5?med(tmp,k):NAN; k=0; for(int q=i+1;q<m&&k<10&&tn[ix[q]]-tn[ix[i]]<=10;q++)tmp[k++]=v[ix[q]]; na[i]=k; fa[i]=k>=5?med(tmp,k):NAN;}
  int nev=0; double*so=malloc(sizeof(double)*(m+1));
  while(nev<maxev){ double best=minscore; double B[NO]; int found=0,bi=0,bj=0;
    for(int i=0;i<m;i++){ if(maskio[ix[i]]||v[ix[i]]<=edge_min||!(fabs(fb[i])<=flank_max))continue; int k=0; double ss=0; int nyr=0; double ly=-1;
      for(int j=i;j<m;j++){ int I=ix[j]; if(maskio[I]) break; double L=tn[I]-tn[ix[i]]; if(L>10)break; double z=v[I]; int q=k; while(q>0&&so[q-1]>z){so[q]=so[q-1];q--;} so[q]=z;k++; ss+=g[I]; double yy=floor(tn[I]); if(yy!=ly){ly=yy;nyr++;}
        if(k<5||L<0.5||z<=edge_min||!(fabs(fa[j])<=flank_max))continue; double D=k&1?so[k/2]:0.5*(so[k/2-1]+so[k/2]); if(D<0.3)continue;
        double f=0; if(fb[i]>f)f=fb[i]; if(fa[j]>f)f=fa[j]; double S=(D-f)/sqrt(1.571*ss/k/k+sc2/nyr); if(S<=best)continue;
        /* cameras */ int nag=0,ndis=0; for(int s=0;s<MAXS;s++){ if(cnt[s]<20)continue; int w=0; for(int u=first[ix[i]];u<nu&&un[u]<=I;u++)if(us[u]==s)tmp[w++]=uv[u]; if(w<2)continue; double z2=med(tmp,w); double lim=0.5*D>0.15?0.5*D:0.15; if(z2>=lim)nag++; else ndis++; }
        if(want2?nag<2:nag!=1)continue; best=S;found=1;bi=i;bj=j; double T[NO]={ix[i],I,tn[ix[i]],tn[I],D,S,k,nag,ndis,fb[i],fa[j],nb[i],na[j],sqrt(sc2)}; memcpy(B,T,sizeof(T)); } }
    if(!found)break; memcpy(out+NO*nev,B,sizeof(B)); nev++; for(int i=bi;i<=bj;i++)maskio[ix[i]]=1; }
  free(tmp);free(x);free(un);free(us);free(uv);free(ur);free(v);free(g);free(c);free(first);free(ix);free(fb);free(fa);free(nb);free(na);free(so); return nev; }
