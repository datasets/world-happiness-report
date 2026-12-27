Mexico is a happier country than the United States: 12th against 23rd in the 2026 report. This dataset gives the World Happiness Report's average life evaluation, on a scale from 0 to 10, and the ranking it produces, for about 150 countries each year since 2011, with, from 2019, confidence intervals and the report's estimates of how much six factors (income, social support, healthy life expectancy, freedom, generosity and corruption) explain each score.

## What stands out

- **Finland has been top for nine years running.** It has ranked first every year since 2017, scoring 7.76 out of 10 in the latest ranking; Iceland, Denmark, Costa Rica and Sweden follow.
- **The US and Canada have slid.** The United States fell from 11th in 2011 to 23rd, Canada from 5th to 25th and the UK from 18th to 29th.
- **Some climbers.** Costa Rica rose from 12th to 4th, Mexico from 24th to 12th and Germany from 30th to 17th.
- **Afghanistan is last by far.** It scores 1.4 out of 10, against 4.3 in 2011; Sierra Leone and Malawi are next from the bottom.

## Data

- `data/happiness.csv`: one row per country and year: rank and average life evaluation, and from 2019 the 95% confidence interval and the parts of the score explained by each of the six factors and by "Dystopia" plus the residual (all missing for Bahrain, Tajikistan and Palestine in 2023; one factor and the residual are also missing in six other rows between 2022 and 2025).

From 2012 each year's score is a three-year average ending that year, published in the next year's report: the 2025 figures (for 2023-2025) are the World Happiness Report 2026 ranking. The 2011 row is the first report's ranking (2012), based on a longer pooled window, so comparisons with 2011 are approximate. There is no 2013 ranking, because there was no 2014 report.

## Method and caveats

The scores come from the Gallup World Poll, which asks about 1,000 people a year in each country to rate their life on a ladder from 0 (the worst possible life) to 10 (the best). Rankings of countries with close scores are uncertain: use the confidence intervals where available (from 2019). The six factors do not change a country's score; they are the report's estimates of how much of the gap between each country and a hypothetical least happy country ("Dystopia") is accounted for by national averages of GDP per head, social support and so on. The set of countries varies from year to year (from 137 to 158). The source workbook gives Sri Lanka rank 120 in 2018, a tie with Gambia with no rank 130; it is corrected to 130 here and noted in the `note` column. The figures quoted above are for the WHR 2026 edition and will change when the next report is added.

## Source and licence

World Happiness Report, [Data for Figure 2.1](https://worldhappiness.report/data-sharing/) (WHR 2026 edition, 2011-2025), retrieved 19 December 2026 and archived in `archive/`. The report: "This data, and all the other content on our website, is freely available under a Creative Commons Attribution (CC BY 4.0) licence. You are welcome to use, share, and adapt it, provided you give appropriate credit." Cite as: Helliwell, J. F., Layard, R., Sachs, J. D., De Neve, J.-E., Aknin, L. B., & Wang, S. (Eds.). (2026). World Happiness Report 2026. University of Oxford: Wellbeing Research Centre. The underlying survey data are from the Gallup World Poll.

## Upkeep

Living, updated weekly. The report comes out each March; a GitHub Action (`.github/workflows/update.yml`) checks every Monday for a newer Figure 2.1 file on the data-sharing page (`scripts/fetch.sh`), rebuilds the CSV (`scripts/build.py`, Python with openpyxl) and commits it when it changes, after a data check.
