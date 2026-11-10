"""Two point corrosion rates against a least squares fit through all readings of one CML.

What it computes
    The long term rate (first to last reading), the rate over the last interval, and
    the slope of a straight line fitted through every reading with its 95% confidence
    interval, each with the remaining life it implies.

Standard followed
    API 510, 11th Edition (2022). 7.1.1.1 defines the long term and short term rates
    and states that the determination of corrosion rate may include thickness data
    collected at more than two different times. 7.2.1 gives remaining life as
    (t actual - t required) / corrosion rate. 7.1.1.2 leaves the rate selection to the
    inspector in consultation with a corrosion specialist; the fit is context for that
    selection, not a replacement for it.

Units
    Thickness in mm, time in years, rates in mm/yr (loss is positive), life in years.

Limits
    A straight line assumes one constant rate: do not fit across a known process
    change. The interval assumes independent scatter of similar size on every reading.
    Eight points is a small sample. Readings are synthetic.
"""
from scipy import stats

years = [0, 2, 4, 6, 8, 10, 12, 14]          # years since first reading
readings = [12.82, 12.47, 12.32, 12.04, 11.95, 11.68, 11.53, 11.19]  # mm, same CML
T_REQUIRED = 9.50   # mm
span = years[-1] - years[0]
two_point = (readings[0] - readings[-1]) / span
last_gap = years[-1] - years[-2]
last_interval = (readings[-2] - readings[-1]) / last_gap

fit = stats.linregress(years, readings)   # all eight readings
rate = -fit.slope                         # mm/yr, loss positive
t_crit = stats.t.ppf(0.975, len(years) - 2)
half = t_crit * fit.stderr                # half of 95% interval

margin = readings[-1] - T_REQUIRED        # mm above required
rates = {"first to last": two_point,
         "last interval": last_interval,
         "fit, 8 readings": rate}
for name, r in rates.items():
    life = margin / r
    print(f"{name:<16}{r:.3f} mm/yr {life:5.1f} years")
print(f"95% interval    {rate - half:.3f} to {rate + half:.3f}")
import numpy as np

x, y = np.array(years, float), np.array(readings)
sxx = ((x - x.mean()) ** 2).sum()
slope = ((x - x.mean()) * (y - y.mean())).sum() / sxx          # textbook least squares
resid = y - (y.mean() + slope * (x - x.mean()))
stderr = (resid @ resid / (len(x) - 2) / sxx) ** 0.5
assert abs(rate + slope) < 1e-12 and abs(fit.stderr - stderr) < 1e-12
assert abs(two_point - 1.63 / 14) < 1e-12 and abs(last_interval - 0.17) < 1e-9
assert abs(t_crit - 2.4469) < 1e-3                                # t, 6 degrees of freedom
assert rate - half < two_point < rate + half                      # inside the band
assert last_interval > rate + half                                # outside the band
assert abs(margin - 1.69) < 1e-9
assert abs(margin / two_point - 14.5) < 0.05 and abs(margin / last_interval - 9.9) < 0.05
assert abs(margin / rate - 1.69 / 0.1078) < 0.05                  # 15.7 years
