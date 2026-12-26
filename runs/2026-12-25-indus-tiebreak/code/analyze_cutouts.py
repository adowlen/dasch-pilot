import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from astropy.coordinates import SkyCoord
import astropy.units as u

star = SkyCoord(330.18621, -54.38669, unit='deg')
psf_fwhm = {'w1': 6.1, 'w3': 6.5, 'w4': 12.0}
for band in ['w1', 'w3', 'w4']:
    hdu = fits.open(f'runs/2026-12-25-indus-tiebreak/data/atlas_{band}.fits')[0]
    img = hdu.data.astype(float)
    w = WCS(hdu.header)
    px, py = [float(v) for v in w.world_to_pixel(star)]
    cx, cy = int(round(px)), int(round(py))
    r = 12
    stamp = img[cy-r:cy+r+1, cx-r:cx+r+1].copy()
    bg = np.nanmedian(np.concatenate([stamp[0,:], stamp[-1,:], stamp[:,0], stamp[:,-1]]))
    stamp -= bg
    peak = np.nanmax(stamp)
    yy, xx = np.mgrid[0:2*r+1, 0:2*r+1]
    mask = stamp > 0.3 * peak
    flux = np.where(mask, stamp, 0)
    cenx = (flux * xx).sum() / flux.sum()
    ceny = (flux * yy).sum() / flux.sum()
    varx = (flux * (xx - cenx)**2).sum() / flux.sum()
    vary = (flux * (yy - ceny)**2).sum() / flux.sum()
    cen_sky = w.pixel_to_world(cx - r + cenx, cy - r + ceny)
    off = star.separation(cen_sky).arcsec
    pixscale = (w.proj_plane_pixel_scales()[0]).to(u.arcsec).value
    fwhm = 2.355 * np.sqrt((varx + vary) / 2) * pixscale
    print(f'{band}: catalog px ({px:.1f},{py:.1f}); centroid offset {off:.2f} arcsec; measured FWHM {fwhm:.1f} arcsec vs PSF {psf_fwhm[band]}; peak {peak:.3g}; bg {bg:.3g}')
