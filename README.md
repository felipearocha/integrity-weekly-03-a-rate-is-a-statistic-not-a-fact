# A rate is a statistic, not a fact

[![CI](https://github.com/felipearocha/integrity-weekly-03-a-rate-is-a-statistic-not-a-fact/actions/workflows/ci.yml/badge.svg)](https://github.com/felipearocha/integrity-weekly-03-a-rate-is-a-statistic-not-a-fact/actions/workflows/ci.yml)

Week of 2026-11-30 to 2026-12-04. Working notes on one integrity engineering problem: the posts, the code behind the numbers, and tests that hold the code to a hand calculation.

## Run it

```
pip install -r requirements-dev.txt
pytest -q
python code/rate_fit.py
```

Python 3.11 or newer.

## Code

| File | What it computes |
|---|---|
| [`code/rate_fit.py`](code/rate_fit.py) | Two point corrosion rates against a least squares fit through all readings of one CML. |

Each script states its basis in the docstring, runs on synthetic data, and checks its own result against a hand calculation. The tests also confirm the printed output is the one published.

## Posts

| Day | Post | Format |
|---|---|---|
| Monday | [The Average Rate That Hid the Only CML That Mattered](posts/171_average_hid_the_elbow.md) | text-only |
| Tuesday | [The Spool Is in the Scrapyard. Its CMLs Are Still Due.](posts/172_spool_in_the_scrapyard.md) | single image |
| Wednesday | [The Upgrade Spool That Thinned Its Neighbour](posts/173_upgrade_spool_galvanic.md) | single image |
| Thursday | [Is the Acceleration Real?](posts/174_is_the_acceleration_real.md) | single image |
| Friday | [One New Reading, and the Internal Is Due in Six Months](posts/175_due_in_six_months.md) | carousel |

## Scope and limits

- All data and drawings are synthetic. No plant, tag or operating data from any facility.
- The code is a worked example for engineers, not a certified calculation. Confirm every requirement against the edition of the standard that governs your equipment.
- Short quotations from standards are identified with their section. Standards are the property of their publishers and are not reproduced here.

## License

MIT for the code. See [LICENSE](LICENSE).
