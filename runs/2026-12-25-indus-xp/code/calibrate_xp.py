import numpy as np
from gaiaxpy import calibrate
sampling = np.arange(336, 1022, 2)
df, _ = calibrate('runs/2026-12-25-indus-xp/data/xp_continuous_raw.fits',
                  sampling=sampling,
                  output_path='runs/2026-12-25-indus-xp/data',
                  output_file='xp_sampled', output_format='csv')
print(df.shape)
print(df.columns.tolist()[:6])
