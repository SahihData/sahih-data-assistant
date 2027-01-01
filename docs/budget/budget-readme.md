# Pakistan Provincial Budget vs Actual Spending, FY2017 to FY2026

What Punjab, Sindh, Khyber Pakhtunkhwa and Balochistan planned to spend, what they revised it to, and what they actually spent, for FY2017 to FY2026. Every published version of every figure is kept, with the document, table and month it came from, so you can see how a number changed between the budget, the revised estimate and the accounts.

- **Coverage:** 4 provinces, FY2017 to FY2026 (FY2017 = July 2016 to June 2017)
- **Main table:** 120 rows (4 provinces x 10 years x 3 items: current, development, total)
- **Revision archive:** 1,419 published figures from 82 publications
- **Discrepancy log:** 115 cases where official documents disagree
- **Unit:** Rs million, nominal (no inflation adjustment)
- **Version:** 1.1, released 30 December 2026 (1.1 adds Stata and R files; no figures changed)
- **Published by:** Sahih Data
- **Compiled by:** Faizan Ali

All figures come from provincial Finance Departments, provincial Accountants General, the Auditor-General of Pakistan and the Finance Division. This release adds the transcription, the cross-checks, the flags and the log of disagreements. It is not an official statistic and is not endorsed by any of the publishers.

## Files

| File | What it holds |
|---|---|
| `data/provincial_budget_vs_actual_fy2017_fy2026_panel.csv` | The main table: budget estimate, revised estimate, provincial actual and Finance Division actual for each province, year and item, with the source of each and flags |
| `data/provincial_budget_revision_archive.csv` | The revision archive: every published version of every figure, one row per figure |
| `data/discrepancies.csv` | 115 cases where two official documents give different figures, with both figures and a likely reason |
| `data/coverage.csv` | Which versions exist for each province, year and item |
| `data/provincial_budget_vs_actual_fy2017_fy2026.xlsx` | All of the above as one workbook, with a read-me and codebook sheet |
| `docs/codebook.md` | Definitions, the panel rule and notes on every province's sources |
| `docs/sources.md` | Every publication used, how it was read and how many figures came from it |
| `scripts/` | The Python scripts that read the PDFs and rebuild every file, and the download scripts |
| `stata/*.dta` | Every table as a Stata file (Stata 14 or later), with variable labels, value labels for province and item, and a numeric fiscal year `fy` |
| `stata/load_budget_vs_actual.do` | Do-file that builds the .dta files from the CSVs, with all labels, and runs a short example |
| `r/load_budget_vs_actual.R` | R script that loads every CSV with labels and factors and runs the same example |

## Using it in Stata or R

**Stata:** open a ready-made file, for example `use stata/provincial_budget_vs_actual_fy2017_fy2026_panel.dta`, or run `do stata/load_budget_vs_actual.do` from the repository folder to rebuild every .dta from the CSVs and run the example. On Kaggle all files sit in one folder, and the do-file finds the CSVs there too; elsewhere set `global SAHIH_DATA "path"` first.

**R:** `source("r/load_budget_vs_actual.R")` puts every table in the list `sahih` and runs the example. It needs the readr package; with haven installed it also reads the .dta file.

The example shows how much of its budget each province spent and whether development spending falls short more than current spending.

The Stata and R files hold the same values as the CSVs. They add only this coding:

| Variable | Coding |
|---|---|
| `province` | 1 Punjab; 2 Sindh; 3 Khyber Pakhtunkhwa; 4 Balochistan (same codes in every table; the archive and discrepancy CSVs write the names in lower case) |
| `item` | Main table only: 1 Current (non-development) = `current_total`; 2 Development = `development`; 3 Total = `total` |
| `fy` | Fiscal year as a number, the year it ends: 2017 = FY2017 = July 2016 to June 2017 |

In R the coded columns are factors with these labels, in this order. The panel unit is province and item: in Stata, `egen panel_id = group(province item)` then `xtset panel_id fy`. The discrepancy log is saved as `budget_vs_actual_discrepancies.dta` and `budget_vs_actual_coverage.dta`, so the file names do not clash with the other Sahih Data dataset.

## Main table columns

| Column | Meaning |
|---|---|
| `province` | Punjab, Sindh, Khyber Pakhtunkhwa, Balochistan |
| `fiscal_year` | FY2017 to FY2026; FY2017 = July 2016 to June 2017 |
| `item` | `current_total` (all non-development spending), `development`, `total` |
| `budget_estimate` | The budget passed in June before the year: the first published table figure |
| `revised_estimate` | The revised estimate published at the year's end: the last published figure |
| `actual_province` | Actual spending from the province's own accounts or audited statements: the last published figure |
| `actual_finance_division` | Actual spending from the Finance Division's *Fiscal Operations* July-June report (total = current + development) |
| `fd_actual_pct_of_budget` | Finance Division actual as % of the budget estimate |
| `budget_source`, `revised_source`, `actual_province_source`, `actual_fd_source` | Publication and table each figure came from |
| `flags` | How a figure was derived and any caution; blank means none |

## The revision archive

A budget figure in Pakistan is printed several times: as the budget estimate in June, as the revised estimate a year later, as an actual in the accounts printed in later budget documents, and sometimes again in audited financial statements or a later White Paper. These versions often differ. The archive keeps each one as its own row, so nothing is overwritten.

| Column | Meaning |
|---|---|
| `province`, `fiscal_year`, `item` | What the figure is about (the archive has more items than the main table, such as `current_revenue`, `current_capital` and Punjab's food account lines) |
| `version` | `budget_estimate`, `revised_estimate`, `actual`, `actual_provisional` (part-year), `actual_finance_division`, `budget_original_audited` / `budget_revised_audited` (budget columns in audited statements), `utilization_chart` |
| `rs_million` | The figure in Rs million |
| `value_as_published`, `unit_as_published` | The number and unit exactly as printed |
| `source_doc`, `published`, `table` | The publication, the month it came out and the table or page |
| `read_method` | `pdf_text` (795), `app_text` (245, text extracted by a tool), `image_read` (58, read by eye from scans), `chart_label` (55), `derived` (266, calculated from printed parts) |
| `note` | How the figure was handled |

The main table picks from the archive by a fixed rule: the first published budget estimate, the last published revised estimate and the last published provincial actual.

## The discrepancy log

`data/discrepancies.csv` lists 115 cases:

- **Same figure, different documents (61):** the same year and version printed differently in two publications.
- **Provincial actual vs Finance Division actual (50):** the province's own accounts and the Finance Division's report differ.
- **Parts do not add to total (4).**

Each row gives both figures, both sources, the gap in Rs million and per cent, and a likely reason. The likely reasons are the compiler's reading, not the publishers' explanation.

## Gaps

There are no provincial actuals for these cells (32 of 120 main-table rows):

- Balochistan current_total: FY2026
- Balochistan development: FY2026
- Balochistan total: FY2026
- Khyber Pakhtunkhwa current_total: FY2017, FY2026
- Khyber Pakhtunkhwa development: FY2017, FY2026
- Khyber Pakhtunkhwa total: FY2026
- Punjab current_total: FY2026
- Punjab development: FY2026
- Punjab total: FY2026
- Sindh current_total: FY2017-FY2026
- Sindh development: FY2017-FY2026
- Sindh total: FY2026

- **FY2026** has budget, revised and Finance Division figures, but the provinces' own accounts for it were not yet printed.
- **Sindh** publishes no actuals in *Budget at a Glance*. Its actual totals come from the Accountant General's audited Financial Statements, which print no current/development split and cover more than *Budget at a Glance* (their own budget columns run 0.2% to 14% higher). The flags give actual as a share of the same statement's revised budget, which is the fairer comparison.
- **Khyber Pakhtunkhwa FY2017:** only the total actual is printed (Actual Revenue & Expenditure Report 2018-19).

## Figures read from scans

58 figures in the archive were read by eye from scanned pages with no text layer: Sindh's audited Financial Statements and Khyber Pakhtunkhwa's Annual Budget Statement 2026-27. They carry `read_method` = `image_read`, and 12 main-table rows that use them carry the flag "read by eye from a scanned page" (Sindh total actuals FY2017-FY2025; Khyber Pakhtunkhwa FY2025 actuals). Sindh totals were checked as the sum of their revenue and capital payments where legible, and years printed in two statements agree. Check them against the scans before relying on a single figure.

## Read before using

- **Definitions differ by province.** Khyber Pakhtunkhwa counts debt principal and Ways & Means repayment as current spending; Punjab's current total leaves out Account-II wheat trading; Balochistan's includes state trading in food. Compare a province with itself over time before comparing provinces.
- **The Finance Division's provincial current spending appears to be current revenue spending only.** Punjab's own accounts match it within 1% in FY2018-FY2025. Where current capital spending is large, `fd_actual_pct_of_budget` for `current_total` understates how much was spent.
- **Khyber Pakhtunkhwa development actuals were revised upward** in later White Papers (for example FY2019 from Rs 114,120 to 143,000 million), likely because foreign-funded project spending was added. The main table follows one basis per province; both versions are in the archive.
- **Finance Division figures are provisional.** Its July-June reports are marked provisional.
- More notes per province are in `docs/codebook.md`.

## Rebuilding

The scripts read the source PDFs, which are not included. Download them with `scripts/download_budget_sources.ps1` and `scripts/download_missing.ps1` (Windows PowerShell), or by hand from `docs/sources.md`. Figures read by eye from scans are typed into `build_budget_archive.py`. Then run, with Python 3 and `openpyxl`:

```
python3 scripts/extract_actuals_fiscal_ops.py <folder with Fiscal Operations PDFs> actuals_fiscal_ops_fy2017_fy2026.csv
python3 scripts/build_budget_archive.py <sources folder> actuals_fiscal_ops_fy2017_fy2026.csv budget_revision_archive.csv
python3 scripts/check_archive.py budget_revision_archive.csv discrepancies.csv
python3 scripts/build_release.py <folder with the two CSVs> data/
```

`extract_actuals_fiscal_ops.py` names the Fiscal Operations PDFs by the file names they were saved under; change the `FILES` list to your own names.

## Sources and credit

Figures are taken from publications of the Finance Departments of Punjab, Sindh, Khyber Pakhtunkhwa and Balochistan; the Accountants General of Sindh and Balochistan; the Auditor-General of Pakistan; and the Finance Division, Government of Pakistan. The full list is in `docs/sources.md`. Rights in those publications stay with their publishers. Please cite them as well as this dataset.

## Licence

- **Data, codebook, flags, notes and documentation:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may share and adapt them, including commercially, as long as you credit this dataset.
- **Scripts in `scripts/`:** MIT licence.

The licence covers this compilation and the work added to it. It does not grant any right in the source publications themselves. See `LICENSE.md`.

If you are a publisher of one of the sources and want a figure changed or removed, open an issue or write to affenay999@gmail.com.

## How to cite

> Faizan Ali (2026). *Pakistan Provincial Budget vs Actual Spending, FY2017-FY2026: budget, revised and actual figures with a revision archive* (Version 1.1) [Data set]. Sahih Data. https://github.com/SahihData/pakistan-provincial-budget-vs-actual. Compiled from provincial Finance Department, Accountant General and Finance Division publications.


## Automated spending summary

This repo runs a small AI pipeline with GitHub Actions. Whenever the panel CSV is updated, or the workflow is run by hand from the Actions tab, it:

1. Loads the data with pandas and keeps development spending for FY2017 to FY2025.
2. Uses each province's own actual figures, and fills gaps with Finance Division figures, which are flagged.
3. Calculates each province's total budget, total spending and share spent, and converts amounts to billions of rupees.
4. Sends that table to Google Gemini, which writes one line per province plus a notes line. All maths is done in pandas; the AI only writes.
5. Emails the summary through Gmail and saves it as SUMMARY.md.

### Latest result (FY2017 to FY2025 combined)

| Province | Budget (Rs billion) | Spent (Rs billion) | Share spent |
|---|---|---|---|
| Sindh | 3,953.8 | 2,366.6 | 59.9% |
| Khyber Pakhtunkhwa | 2,692.4 | 1,655.5 | 61.5% |
| Balochistan | 1,646.9 | 1,135.0 | 68.9% |
| Punjab | 4,852.0 | 4,415.3 | 91.0% |

Sindh's figures, and Khyber Pakhtunkhwa's for FY2017, come from the Finance Division because the provinces publish no development actuals for them.

Files: `.github/workflows/budget-summary.yml` and `scripts/summarize.py`. The Gemini key and Gmail login are stored as GitHub secrets, never in the code.

## Why are there two actual figures?

Each year has two actual spending figures, from two different sources.

- actual_province comes from the province's own accounts: its later budget documents, white papers or audited financial statements. This is the main actual in the dataset.
- actual_finance_division comes from the federal Finance Division's Fiscal Operations report (July-June), which puts all four provinces in one national summary. It is provisional, and its total is current plus development spending, with the statistical discrepancy left out.

The two rarely match. They are published at different times, the Finance Division figure is provisional, and the two sources can count spending differently. For example, Sindh's audited statements cover more than its Budget at a Glance. Khyber Pakhtunkhwa's FY2019 development actual is Rs 143.0 billion in its own accounts and Rs 113.8 billion in the Finance Division's report.

Use actual_province as the main figure. Where a province publishes no actual, the Finance Division figure fills the gap and the row is flagged.


A machine-readable citation is in `CITATION.cff`. Also from Sahih Data: *Pakistan Fiscal Panel, FY2002-FY2026* (https://github.com/SahihData/pakistan-fiscal-panel).

## Corrections

Found an error? Open an issue with the province, year, item and the page of the source publication. Corrections are listed in `CHANGELOG.md`.
