from astroquery.skyview import SkyView
from astropy.coordinates import SkyCoord
import astropy.units as u, subprocess
pos = SkyCoord(330.18621, -54.38669, unit='deg')
for survey, tag in [('WISE 3.4', 'w1'), ('WISE 12', 'w3'), ('WISE 22', 'w4')]:
    urls = SkyView.get_image_list(position=pos, survey=[survey], pixels='220', radius=0.14 * u.deg)
    print(tag, urls)
    out = f'runs/2026-12-25-indus-tiebreak/data/atlas_{tag}.fits'
    subprocess.run(['curl', '-sS', '-k', '-o', out, urls[0]], check=True)
    print(tag, 'downloaded')
