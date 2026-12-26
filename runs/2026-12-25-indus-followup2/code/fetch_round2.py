"""Round 2 fetches for the Indus star: Gaia RV time series metrics and AllWISE
profile fit quality (the vetting numbers for the W3/W4 excess). IRSA TAP only."""
import csv, os, urllib.parse, urllib.request

H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(H, 'data'); os.makedirs(DATA, exist_ok=True)

def irsa(q):
    u = 'https://irsa.ipac.caltech.edu/TAP/sync?' + urllib.parse.urlencode({'FORMAT': 'CSV', 'QUERY': q})
    return urllib.request.urlopen(u, timeout=120).read().decode()

rv = irsa("""SELECT rv_nb_transits, rv_nb_deblended_transits, rv_visibility_periods_used,
rv_expected_sig_to_noise, rv_renormalised_gof, rv_chisq_pvalue, rv_time_duration,
rv_amplitude_robust, rv_template_teff, rv_template_logg, rv_template_fe_h, rv_atm_param_origin
FROM gaia_dr3_source WHERE source_id = 6509201371504803840""")
open(os.path.join(DATA, 'gaia_rv_metrics.csv'), 'w').write(rv)
print(rv)

wq = irsa("""SELECT ext_flg, cc_flags, w1rchi2, w2rchi2, w3rchi2, w4rchi2, rchi2,
w1snr, w2snr, w3snr, w4snr FROM allwise_p3as_psd
WHERE CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', 330.18625, -54.38671, 0.0006)) = 1""")
open(os.path.join(DATA, 'allwise_quality.csv'), 'w').write(wq)
print(wq)
print('DONE')
