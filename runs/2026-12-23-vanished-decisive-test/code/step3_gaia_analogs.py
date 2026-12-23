"""Glare analogs from Gaia DR3: pairs with nearly the same blue brightness, difference and separation as target+neighbor, within 3 deg.
Also Gaia positions and proper motions of targets, neighbors and everything within 60 arcsec."""
import json,subprocess,io,numpy as np,pandas as pd,urllib.parse
S=json.load(open('stars.json'))
def tap(q):
    r=subprocess.run(['curl','-sS','-m','300','--data-urlencode','REQUEST=doQuery','--data-urlencode','LANG=ADQL','--data-urlencode','FORMAT=csv','--data-urlencode','QUERY='+q,'https://gea.esac.esa.int/tap-server/tap/sync'],capture_output=True).stdout.decode(); open('requests.log','a').write('gaia_tap 1\n')
    if not r.startswith(('source_id','"source_id"')): print(r[:600])
    return pd.read_csv(io.StringIO(r))
def B(g,c): c=np.asarray(c,float); return g+.02704-.01424*c+.2156*c**2-.01426*c**3+np.minimum(.82*c,1.62)
def sep(r,d,a,b): return np.hypot(((r-a+180)%360-180)*np.cos(np.radians((d+b)/2)),d-b)*3600
for f,s in S.items():
    n=tap(f"SELECT source_id,ra,dec,pmra,pmdec,parallax,phot_g_mean_mag,bp_rp,ruwe,phot_variable_flag FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{s['ra']},{s['dec']},0.0175)) AND phot_g_mean_mag<18"); n['B']=B(n.phot_g_mean_mag,n.bp_rp); n['s']=sep(n.ra,n.dec,s['ra'],s['dec']); print('\n##',f); print(n.sort_values('s').drop(columns='source_id').round(4).to_string())
    n=n.sort_values('s'); s['gaia']=n.to_dict('records'); t=n.iloc[0]; b=n[n.s>15].sort_values('phot_g_mean_mag').iloc[0]; s['nb_gaia']=b.to_dict(); sp=sep(t.ra,t.dec,b.ra,b.dec); print('sep now',round(sp,1),'dB',round(t.B-b.B,2),'dG',round(t.phot_g_mean_mag-b.phot_g_mean_mag,2))
    c=tap(f"SELECT source_id,ra,dec,pmra,pmdec,phot_g_mean_mag,bp_rp FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{s['ra']},{s['dec']},3)) AND phot_g_mean_mag<14.5 AND bp_rp IS NOT NULL"); c['B']=B(c.phot_g_mean_mag,c.bp_rp); c.to_csv(f'gaia_{f}.csv.gz',index=False)
    from scipy.spatial import cKDTree
    def xyz(d): a,e=np.radians(d.ra),np.radians(d.dec); return np.c_[np.cos(e)*np.cos(a),np.cos(e)*np.sin(a),np.sin(e)]
    tr=cKDTree(xyz(c)); rows=[]
    for i in np.where(abs(c.B-b.B)<.7)[0]:
        for j in tr.query_ball_point(xyz(c.iloc[[i]])[0],np.radians((sp+7)/3600)):
            x,y=c.iloc[j],c.iloc[i]; r=sep(x.ra,x.dec,y.ra,y.dec)
            if r<sp-6 or abs(x.B-t.B)>.6 or abs((x.B-y.B)-(t.B-b.B))>.6: continue
            o=[k for k in tr.query_ball_point(xyz(c.iloc[[j]])[0],np.radians(60/3600)) if k not in (i,j) and c.B[k]<x.B+1.5]
            rows.append(dict(B=x.B,dB=x.B-y.B,sep=r,dist=sep(x.ra,x.dec,s['ra'],s['dec'])/3600,others=len(o),ra=x.ra,dec=x.dec,nra=y.ra,ndec=y.dec,color=x.bp_rp,ncolor=y.bp_rp))
    A=pd.DataFrame(rows); A=A[A.dist>.01].sort_values('dist') if len(A) else A; print('stars',len(c)); print(A.round(3).to_string() if len(A) else 'no analogs'); s['ganalogs']=A.to_dict('records')
json.dump(S,open('stars.json','w'),default=float)
