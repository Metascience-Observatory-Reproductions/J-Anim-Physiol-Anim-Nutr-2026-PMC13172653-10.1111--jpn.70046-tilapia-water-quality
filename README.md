# Reproducing data in "Endocrine‐Nutritional Synergy Between Sex Inversion and Microencapsulated Bioactives Enhances Growth, Intestinal Development, and Oxidative Stability in Nile Tilapia Larvae" with a random number generator

**Summary**

- All 140 cells of the supplementary table "Daily Water Parameters" (Supplementary Table S2:
  temperature, dissolved oxygen, pH, conductivity and TDS on days 1–28) equal NumPy's
  `np.random.seed(42)` followed by `np.random.normal(mean, SD, 28)` for each row in turn, rounded
  as printed.
- The five rows use round centres and SDs (27.5 ± 0.5 °C, 5.8 ± 0.3 mg/L, pH 7.4 ± 0.1,
  450 ± 20 µS/cm, 220 ± 10 ppm) and take consecutive stream positions 0–139, in the table's row
  order.
- The Methods present the table as daily instrument readings ("measured daily before the first
  feeding at 8 a.m. using portable instruments"). We found no statement that the values were
  simulated.
- Conductivity and TDS, which the Methods attribute to the same meter, are uncorrelated over the
  28 days (r = −0.048), and their ratio ranges from 0.432 to 0.557.

**Paper.** Casetta J., Gasparino E., da Silva C. I., Siemer S., Cangianelli G. H.,
Vasconcellos R. S., Ribeiro R. P., Mari G. C., Roesler J., Sofientini J., Marques D. O.,
Claudino‐Silva S. "Endocrine‐Nutritional Synergy Between Sex Inversion and Microencapsulated
Bioactives Enhances Growth, Intestinal Development, and Oxidative Stability in Nile Tilapia
Larvae." *Journal of Animal Physiology and Animal Nutrition* 2026; 110(3): 339–350.
[doi:10.1111/jpn.70046](https://doi.org/10.1111/jpn.70046) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13172653).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article on PMC
   (<https://pmc.ncbi.nlm.nih.gov/articles/PMC13172653/>) or at
   <https://doi.org/10.1111/jpn.70046>, and download its one supplementary file,
   `JPN-110-339-s001.docx` ("supplementary data"). The second table in that file, headed
   "Daily Water Parameters", is the paper's Supplementary Table S2. It has a `Day` header row
   (1–28) and five rows: `Temperature (°C)`, `Dissolved Oxygen (mg/L)`, `pH`,
   `Conductivity (µS/cm)` and `TDS (ppm)`, 140 cells in all. `table_s2_daily_water.csv` in this
   repository is a transcription of those cells, one line per day, so you can check it against
   the original.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/J-Anim-Physiol-Anim-Nutr-2026-PMC13172653-10.1111--jpn.70046-tilapia-water-quality.git
   cd J-Anim-Physiol-Anim-Nutr-2026-PMC13172653-10.1111--jpn.70046-tilapia-water-quality
   ```
3. **Install.** You need Python 3. Then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` generator (`np.random.seed`), whose stream has not
   changed between NumPy versions.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Temperature (°C)         normal(27.5, 0.5), draws 0-27: 28 of 28 cells reproduced
   Dissolved Oxygen (mg/L)  normal(5.8, 0.3), draws 28-55: 28 of 28 cells reproduced
   pH                       normal(7.4, 0.1), draws 56-83: 28 of 28 cells reproduced
   Conductivity (µS/cm)     normal(450, 20), draws 84-111: 28 of 28 cells reproduced
   TDS (ppm)                normal(220, 10), draws 112-139: 28 of 28 cells reproduced

   140 of 140 cells of Table S2 reproduced by np.random.seed(42); np.random.normal().
   ```
   Success is the last line `140 of 140 ...` and exit status 0. The script also writes
   `compare.csv`, with the published value, the generated value and their difference for every
   cell.
5. **Check it by hand, without this repository's code.** Paste this into a Python session with
   NumPy:
   ```python
   import numpy as np
   np.random.seed(42)
   temperature = np.random.normal(27.5, 0.5, 28)
   oxygen = np.random.normal(5.8, 0.3, 28)
   print(np.round(temperature[:4], 2))
   print(np.round(oxygen[:3], 2))
   ```
   It prints:
   ```
   [27.75 27.43 27.82 28.26]
   [5.62 5.71 5.62]
   ```
   | printed value | published cell (docx, "Daily Water Parameters") |
   |---|---|
   | 27.75, 27.43, 27.82, 28.26 | `Temperature (°C)`, days 1, 2, 3, 4 |
   | 5.62, 5.71, 5.62 | `Dissolved Oxygen (mg/L)`, days 1, 2, 3 |

## Table

The supplementary file `JPN-110-339-s001.docx` (caption in the article: "supplementary data")
holds four tables headed "Analysis of minimum nutritional levels of protein (42%) and ether
extract (70 g kg-1) of the feed", "Daily Water Parameters", "Weekly Water Parameters" and
"Statistical Workflow". The Methods (section 2.4, Water Quality) describe the first two water
tables:

> "Water quality parameters were measured daily before the first feeding at 8 a.m. using portable
> instruments. Temperature (°C) and dissolved oxygen (mg L⁻¹) were measured with a YSI ProDSS
> oximeter, pH with a Hanna Instruments HI98107 pHep® meter, and electrical conductivity (µS cm⁻¹)
> and total dissolved solids (ppm) with a Hanna Instruments HI98319 conductivity meter. Ammonia
> (ppm) and nitrite (ppm) were monitored weekly using a colorimetric test kit (API Freshwater
> Master Test Kit) (Supplementary Table S2 and S3)."

The experiment ran for 28 days ("the animals were fed a specific diet eight times daily for 28
days", section 2.2). The Data Availability Statement says "The complete set includes both the raw
data organized in data frames and the detailed statistical script containing all analyses
performed", with a link to a Google Docs document. The main text reports no water-quality means
or SDs.

## Finding

```python
import numpy as np

DAYS = 28                                             # days 1-28 of the trial

np.random.seed(42)                                    # one seed for the whole table

# Rows of "Daily Water Parameters", drawn in the table's order, 28 days each
temperature  = np.random.normal(27.5, 0.5, DAYS)      # Temperature (°C),         draws 0-27
oxygen       = np.random.normal(5.8, 0.3, DAYS)       # Dissolved Oxygen (mg/L),  draws 28-55
ph           = np.random.normal(7.4, 0.1, DAYS)       # pH,                       draws 56-83
conductivity = np.random.normal(450, 20, DAYS)        # Conductivity (µS/cm),     draws 84-111
tds          = np.random.normal(220, 10, DAYS)        # TDS (ppm),                draws 112-139

# Rounded as printed: two decimals for the first three rows, whole numbers for the last two
print("Temperature (°C)", np.round(temperature, 2).tolist())
print("Dissolved Oxygen (mg/L)", np.round(oxygen, 2).tolist())
print("pH", np.round(ph, 2).tolist())
print("Conductivity (µS/cm)", np.round(conductivity).astype(int).tolist())
print("TDS (ppm)", np.round(tds).astype(int).tolist())
```

- **140 of 140 cells reproduced**: every cell of the five rows, at the printed precision.
- Each row is a normal distribution with a round mean and SD: 27.5 ± 0.5 °C, 5.8 ± 0.3 mg/L,
  pH 7.4 ± 0.1, 450 ± 20 µS/cm and 220 ± 10 ppm.
- The rows take consecutive positions of one stream (draws 0–139) in the order they are printed,
  so a single program seeded once with 42 makes the whole table.
- No column is derived from another.
- The paper does not say the values were simulated; the Methods present them as daily readings
  from named instruments.

"How to reproduce" above shows how to run and check this.

## Published vs generated values

First and last three days; built from `compare.csv`, which has all 140 cells with the unrounded
generated values.

<table>
<tr><th rowspan="2">Day</th><th colspan="2">Temperature (°C)</th><th colspan="2">Dissolved Oxygen (mg/L)</th><th colspan="2">pH</th><th colspan="2">Conductivity (µS/cm)</th><th colspan="2">TDS (ppm)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>27.75</td><td>27.75</td><td>5.62</td><td>5.62</td><td>7.32</td><td>7.32</td><td>434</td><td>434</td><td>221</td><td>221</td></tr>
<tr><td>2</td><td>27.43</td><td>27.43</td><td>5.71</td><td>5.71</td><td>7.37</td><td>7.37</td><td>440</td><td>440</td><td>245</td><td>245</td></tr>
<tr><td>3</td><td>27.82</td><td>27.82</td><td>5.62</td><td>5.62</td><td>7.43</td><td>7.43</td><td>468</td><td>468</td><td>218</td><td>218</td></tr>
<tr><td>26</td><td>27.56</td><td>27.56</td><td>5.98</td><td>5.98</td><td>7.44</td><td>7.44</td><td>449</td><td>449</td><td>217</td><td>217</td></tr>
<tr><td>27</td><td>26.92</td><td>26.92</td><td>6.11</td><td>6.11</td><td>7.55</td><td>7.55</td><td>412</td><td>412</td><td>228</td><td>228</td></tr>
<tr><td>28</td><td>27.69</td><td>27.69</td><td>6.08</td><td>6.08</td><td>7.35</td><td>7.35</td><td>449</td><td>449</td><td>208</td><td>208</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **The row statistics are close to the recipe's round parameters.** The 28 printed days have
   mean ± SD 27.415 ± 0.464 °C, 5.750 ± 0.280 mg/L, pH 7.403 ± 0.102, 447.107 ± 15.476 µS/cm and
   220.393 ± 10.840 ppm, against normal(27.5, 0.5), (5.8, 0.3), (7.4, 0.1), (450, 20) and
   (220, 10).
2. **Trailing zeros are dropped.** Nine cells in the two-decimal rows are printed with one decimal
   (for example dissolved oxygen 5.8 on day 5, pH 7.5 on days 4 and 12). These are exactly the
   values whose second decimal is 0, printed the way Python prints `round(x, 2)`.
3. **Conductivity and TDS do not move together.** The Methods give both as readings from the same
   HI98319 meter. Over the 28 days their correlation is r = −0.048, and TDS / conductivity ranges
   from 0.432 (day 23) to 0.557 (day 2). The day with the highest conductivity (day 23, 488 µS/cm)
   has TDS 211 ppm; the day with the highest TDS (day 2, 245 ppm) has conductivity 440 µS/cm.
4. **Table S1 (feed analysis) is not generated, but one column is scaled.** The printed
   "Moisture (%)" values (112.884, 115.817, 110.000, 105.153, 119.662) are about ten times the
   moisture computed from the same rows' weights (11.288 to 11.966). The printed
   "Average Moisture (%)", 11.27, equals the mean of the computed values.
5. **Table S3 (weekly ammonia and nitrite) does not continue the stream.** No affine map of any
   5 or 10 consecutive normal draws 0–10,139 of seed 42, or of the uniform draws that follow
   Table S2, reproduces the printed values to ±0.0005; the smallest largest-residual is 0.00075
   (nitrite alone). `rngdetect screen` reports no match for Tables S1 and S3 either
   (`screen/`).

## Not explained

- **Tables S1 and S3** are not reproduced by any generator we tried (observations 4 and 5, and
  the saved screen output in `screen/`). Table S3 has only five values per column, which is too
  few for the screen to test each column on its own; the screen tested the ten values together.
- Why Table S2 equals the generator's output is not established by this repository.

## Open checks

- The Data Availability Statement links the authors' raw data and script in a Google Docs
  document. We did not download it. It may show how Table S2 was produced, and whether the
  growth and histology data (not published as tables in the open-access files) share the stream.
- Whether the HI98319 meter reports TDS as a fixed multiple of conductivity, which would make the
  ratio spread in observation 3 informative, was not checked against the instrument's manual.
- No earlier version (thesis, preprint, conference abstract) of this work was searched for.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen,
  2026-12-21).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- `np.random.normal(loc, scale, n)` on the legacy generator returns `loc + scale * z`, where `z`
  are the polar-method standard normals of `RandomState(42)`. Each row consumes 28 of them, an
  even number, so no cached normal carries over between rows.
  order. Both give the same 140 values.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | JPN-110-339-s001.docx [table 2], row 'Tem | `np.random.seed(42)`, then `np.random.normal(27.5, 0.5, 28)` | — | 0–27 | 28 of 28 |
| F1B2 | JPN-110-339-s001.docx [table 2], row 'Dis | `np.random.seed(42)`, then `np.random.normal(5.8, 0.3, 56)` | — | 28–55 | 28 of 28 |
| F1B3 | JPN-110-339-s001.docx [table 2], row 'pH' | `np.random.seed(42)`, then `np.random.normal(7.4, 0.1, 84)` | — | 56–83 | 28 of 28 |
| F1B4 | JPN-110-339-s001.docx [table 2], row 'Con | `np.random.seed(42)`, then `np.random.normal(450, 20, 112)` | — | 84–111 | 28 of 28 |
| F1B5 | JPN-110-339-s001.docx [table 2], row 'TDS | `np.random.seed(42)`, then `np.random.normal(220, 10, 140)` | — | 112–139 | 28 of 28 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `table_s2_daily_water.csv` | Supplementary Table S2 ("Daily Water Parameters"), transcribed, one line per day |
| `table_s3_weekly_water.csv` | Supplementary Table S3 ("Weekly Water Parameters"), transcribed |
| `table_s1_feed_analysis.csv` | Supplementary Table S1 (feed analysis), transcribed |
| `replay.py` | regenerates Table S2 and writes `compare.csv`; exits non-zero on any mismatch |
| `compare.csv` | published, generated and diff for every Table S2 cell |
| `checks.py` | supporting observations 1–5 |
| `screen/` | the CSVs of Tables S1 and S3 given to `rngdetect screen`, and its output (no match) |
| `requirements.txt` | NumPy |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "The authors received no specific funding for this work."
