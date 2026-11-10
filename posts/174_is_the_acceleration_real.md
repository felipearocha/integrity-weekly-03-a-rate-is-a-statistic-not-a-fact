# Is the Acceleration Real?

Thursday 2026-12-03

![Is the Acceleration Real?](../media/174_is_the_acceleration_real.png)

The last interval rate on a shell CML is 0.170 mm/yr. The long term rate is 0.116. Before the vessel moves up the turnaround list, check one thing.

The case: eight readings on one CML over fourteen years, synthetic, with a required thickness of 9.50 mm. On the long term rate the remaining life is 14.5 years. On the last interval alone it is 9.9, and half of that pulls the next internal inspection forward by more than two years.

The usual argument is which of the two rates to pick. But both use only two readings, and each carries the full scatter of those two readings. Six others sit idle. API 510 7.1.1.1 leaves room to use them: "The determination of corrosion rate may include thickness data collected at more than two different times."

The code on the image fits a straight line through all eight and puts a 95% interval on the slope. The fit gives 0.108 mm/yr, with an interval of 0.096 to 0.120, and 15.7 years.

Read the three together. The long term rate sits inside the interval: it agrees with the whole history. The last interval rate sits far outside it. So either corrosion really accelerated in the last two years, or one of the last two readings is off by about 0.1 mm. The fit cannot say which. It says a repeat reading at that CML, which costs almost nothing, should come before any change to the turnaround scope.

Limits, stated plainly. A straight line assumes one constant rate, so do not fit across a known process change. Eight points is a small sample. And this is context for the inspector's rate selection, not a replacement for it.

When a short term rate jumps, do you test it against the full history before it changes a date?

## Requirements quoted

> "The determination of corrosion rate may include thickness data collected at more than two different times."
>
> API 510, 7.1.1.1

## Note

Runs as shown with scipy; the readings are synthetic. Reference: API 510, 11th Edition (2022), 7.1.1.1 for the rates and 7.2.1 for remaining life. The rate selection itself stays with the inspector and corrosion specialist under 7.1.1.2.
