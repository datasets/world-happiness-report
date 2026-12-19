"""Build data/happiness.csv from the World Happiness Report Figure 2.1 panel in archive/ (needs openpyxl)."""
import csv, glob, os
import openpyxl

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
A, D = os.path.join(ROOT, "archive"), os.path.join(ROOT, "data")
path = sorted(glob.glob(os.path.join(A, "WHR*_Data_Figure_2.1*.xlsx")))[-1]
wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
rows = [r for r in wb[wb.sheetnames[0]].iter_rows(values_only=True)]
hdr = [str(c).strip() if c else "" for c in rows[0]]
EXPECT = ["Year", "Rank", "Country name", "Life evaluation (3-year average)", "Lower whisker", "Upper whisker",
          "Explained by: Log GDP per capita", "Explained by: Social support", "Explained by: Healthy life expectancy",
          "Explained by: Freedom to make life choices", "Explained by: Generosity", "Explained by: Perceptions of corruption", "Dystopia + residual"]
assert hdr[:13] == EXPECT, hdr[:13]
OUT = ["year", "report_year", "rank", "country", "life_evaluation", "lower_95", "upper_95", "explained_by_gdp_per_capita",
       "explained_by_social_support", "explained_by_healthy_life_expectancy", "explained_by_freedom", "explained_by_generosity",
       "explained_by_corruption", "dystopia_plus_residual", "note"]
# Evident errors in the source workbook: (year, country) -> (corrected rank, note)
FIXES = {(2018, "Sri Lanka"): (130, "Source workbook gives rank 120 (a tie with Gambia, with no rank 130); its score places it 130th, as in the published WHR 2019.")}
out = []
for r in rows[1:]:
    if r[0] is None or r[2] is None:
        continue
    y = int(r[0])
    num = lambda v: "" if v is None else f"{float(v):.3f}"
    country, rank, note = str(r[2]).strip(), int(r[1]), ""
    if (y, country) in FIXES:
        rank, note = FIXES[(y, country)]
    out.append([y, y + 1, rank, country, num(r[3]), num(r[4]), num(r[5])] + [num(v) for v in r[6:13]] + [note])
out.sort(key=lambda x: (-x[0], x[2]))
keys = [(x[0], x[3]) for x in out]
assert len(keys) == len(set(keys)), "duplicate country-year"
with open(os.path.join(D, "happiness.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(OUT)
    w.writerows(out)
print(len(out), "rows from", os.path.basename(path))
