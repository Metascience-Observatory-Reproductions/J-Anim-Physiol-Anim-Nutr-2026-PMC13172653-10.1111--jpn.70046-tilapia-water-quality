"""Regenerate Supplementary Table S2 ("Daily Water Parameters", days 1-28) of
Casetta et al. 2026 (J Anim Physiol Anim Nutr, doi:10.1111/jpn.70046) with NumPy.

One seed (42), one stream of normal draws, used in the table's row order:
28 draws per row, rounded as printed (2 decimals, or whole numbers).
Writes compare.csv and exits non-zero unless every cell is reproduced.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# row name as printed, mean, SD, decimals printed
ROWS = [
    ("Temperature (°C)",        27.5, 0.5, 2),
    ("Dissolved Oxygen (mg/L)",  5.8, 0.3, 2),
    ("pH",                       7.4, 0.1, 2),
    ("Conductivity (µS/cm)",   450.0, 20.0, 0),
    ("TDS (ppm)",              220.0, 10.0, 0),
]
DAYS = 28

np.random.seed(42)
generated = {}
for name, mean, sd, _ in ROWS:
    generated[name] = np.random.normal(mean, sd, DAYS)   # stream positions continue row after row

published = list(csv.DictReader(open(HERE / "table_s2_daily_water.csv", encoding="utf-8")))

out = []
ok = {name: 0 for name, *_ in ROWS}
for i, row in enumerate(published):
    rec = {"Day": row["Day"]}
    for name, mean, sd, dec in ROWS:
        pub_text = row[name]
        g = float(generated[name][i])
        # the printed cell equals the generated value rounded to the printed decimals
        if float(pub_text) == round(g, dec):
            ok[name] += 1
        d = float(pub_text) - g
        rec[f"{name}_published"] = pub_text
        rec[f"{name}_generated"] = repr(g)
        rec[f"{name}_diff"] = "0" if d == 0 else f"{d:.2e}"
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

pos = 0
for name, mean, sd, dec in ROWS:
    print(f"{name:<24} normal({mean:g}, {sd:g}), draws {pos}-{pos + DAYS - 1}: "
          f"{ok[name]} of {DAYS} cells reproduced")
    pos += DAYS
n_ok, n = sum(ok.values()), DAYS * len(ROWS)
print(f"\n{n_ok} of {n} cells of Table S2 reproduced by np.random.seed(42); np.random.normal().")
sys.exit(0 if n_ok == n else 1)
