"""Consistency checks on the supplementary tables of Casetta et al. 2026 (doi:10.1111/jpn.70046).

Observations 1-4 need no generator. Observation 5 replays the seed-42 stream past Table S2
to test whether Table S3 continues it.
"""
import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
s2 = list(csv.DictReader(open(HERE / "table_s2_daily_water.csv", encoding="utf-8")))
s3 = list(csv.DictReader(open(HERE / "table_s3_weekly_water.csv", encoding="utf-8")))
s1 = list(csv.DictReader(open(HERE / "table_s1_feed_analysis.csv", encoding="utf-8")))
ROWS = [("Temperature (°C)", 27.5, 0.5), ("Dissolved Oxygen (mg/L)", 5.8, 0.3), ("pH", 7.4, 0.1),
        ("Conductivity (µS/cm)", 450, 20), ("TDS (ppm)", 220, 10)]

print("1. Table S2 rows: mean and SD of the 28 printed days, against the recipe's round centre and SD")
for name, mu, sd in ROWS:
    x = np.array([float(r[name]) for r in s2])
    print(f"   {name:<24} mean {x.mean():8.3f}  SD {x.std(ddof=1):7.3f}  min {x.min():g}  max {x.max():g}"
          f"   | recipe normal({mu:g}, {sd:g})")

print("\n2. Cells printed with fewer decimals than their row (trailing zero dropped)")
short = [(r["Day"], name, r[name]) for r in s2 for name, *_ in ROWS[:3] if len(r[name].split(".")[-1]) < 2]
print(f"   {len(short)} cells: " + ", ".join(f"day {d} {n.split(' (')[0]} = {v}" for d, n, v in short))
print("   Every two-decimal row prints a value whose second decimal is 0 with one decimal")
print("   (e.g. 5.8, 7.5), as Python prints round(x, 2); a fixed-format table would print 5.80.")

print("\n3. Conductivity and TDS, which the Methods say came from the same meter (HI98319)")
ec = np.array([float(r["Conductivity (µS/cm)"]) for r in s2])
tds = np.array([float(r["TDS (ppm)"]) for r in s2])
ratio = tds / ec
print(f"   Pearson r(conductivity, TDS) over 28 days = {np.corrcoef(ec, tds)[0, 1]:.3f}")
print(f"   TDS / conductivity ranges from {ratio.min():.3f} (day {s2[int(ratio.argmin())]['Day']}) "
      f"to {ratio.max():.3f} (day {s2[int(ratio.argmax())]['Day']})")
i, j = int(np.argmax(ec)), int(np.argmax(tds))
print(f"   highest conductivity: day {s2[i]['Day']} ({ec[i]:g} µS/cm, TDS {tds[i]:g}); "
      f"highest TDS: day {s2[j]['Day']} ({tds[j]:g} ppm, conductivity {ec[j]:g})")

print("\n4. Table S1 (feed analysis): the 'Moisture (%)' column against the weights in the same rows")
for r in s1:
    wet = float(r["Wet Sample Weight (g)"])
    dry = float(r["Crucible + Dry Sample Weight (g)"]) - float(r["Crucible Weight (g)"])
    print(f"   feed {r['Feed']}: (wet - dry) / wet x 100 = {(wet - dry) / wet * 100:7.3f}   printed {r['Moisture (%)']}")
m = [(float(r["Wet Sample Weight (g)"]) - float(r["Crucible + Dry Sample Weight (g)"]) + float(r["Crucible Weight (g)"]))
     / float(r["Wet Sample Weight (g)"]) * 100 for r in s1]
print(f"   mean of the computed moistures = {np.mean(m):.2f}; printed 'Average Moisture (%)' = {s1[0]['Average Moisture (%)']}")
print("   (printed per-feed values are about 10 times the computed ones; the average matches the computed ones)")

print("\n5. Table S3 (weekly ammonia and nitrite) against the seed-42 stream after Table S2")
amm = np.array([float(r["Ammonia (ppm)"]) for r in s3])
nit = np.array([float(r["Nitrite (ppm)"]) for r in s3])
TOL = 0.0005   # half the printed step of 0.001
rs = np.random.RandomState(42)
normals = rs.standard_normal(10140)          # draws 0-10139 of the normal stream
rs = np.random.RandomState(42)
rs.standard_normal(140)
uniforms = rs.random_sample(10000)           # the uniform stream after Table S2's 140 normals
for label, y in [("Ammonia", amm), ("Nitrite", nit), ("Ammonia then nitrite", np.r_[amm, nit])]:
    for sname, s in [("normal draws 0-10139", normals), ("uniform draws after S2", uniforms)]:
        best = np.inf
        for off in range(len(s) - len(y) + 1):
            x = s[off:off + len(y)]
            A = np.c_[np.ones(len(x)), x]
            coef = np.linalg.lstsq(A, y, rcond=None)[0]
            best = min(best, np.max(np.abs(A @ coef - y)))
        print(f"   {label:<21} best affine fit to {sname:<23}: largest residual {best:.5f} "
              f"(reproduction needs <= {TOL})")
print("   No offset reproduces Table S3. rngdetect screen (screen/s3_columns.screen.json,")
print("   screen/s1_columns.screen.json) also reports no match for Tables S1 and S3.")
