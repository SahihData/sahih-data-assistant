# Pakistan Fiscal Panel, FY2002 to FY2026

Federal interest payments, NFC transfers to the provinces and public education spending for Pakistan, one row per figure, with the publication it came from, an independent second source where one exists, and a flag wherever official sources disagree.

- **Coverage:** fiscal years FY2002 to FY2026 (FY2002 = July 2001 to June 2002)
- **Rows:** 350 in the long panel (14 series by government, 25 years each)
- **Unit:** Rs million, nominal (no inflation adjustment)
- **Version:** 1.1, released 30 December 2026 (1.1 adds Stata and R files; no figures changed)
- **Published by:** Sahih Data
- **Compiled by:** Faizan Ali

All figures come from Government of Pakistan and State Bank of Pakistan publications. This release adds the cleaning, the cross-checks, the flags and the log of disagreements. It is not an official statistic and is not endorsed by any of the publishers.

## What is in it

| Series | Governments | Main source |
|---|---|---|
| Interest payments (total, domestic debt, foreign debt) | Federal | Finance Division, *Pakistan Fiscal Operations*, July-June reports |
| NFC transfers to provinces | All provinces, Punjab, Sindh, Khyber Pakhtunkhwa, Balochistan | Finance Division, *Pakistan Fiscal Operations*, provincial tables |
| Education spending | Federal, the four provinces, Pakistan total | PRSP budgetary expenditure tables (PRSP reports and *Pakistan Economic Survey*); FY2024 from Pakistan Institute of Education, *Public Financing in Education 2025-26* |

### Files

| File | What it holds |
|---|---|
| `data/pakistan_fiscal_panel_fy2002_fy2026_long.csv` | The main table: one row per series, government and year |
| `data/pakistan_fiscal_panel_fy2002_fy2026.xlsx` | The same data as a workbook: read-me and codebook, one wide sheet per series, the education cross-check, discrepancies and the long panel |
| `data/discrepancies.csv` | 14 cases where official publications give different figures, with both figures and which one the panel uses |
| `data/series/*.csv` | The wide series tables the panel is built from, including `education_crosscheck_es_vs_pie.csv` (Economic Survey against FABS actuals, FY2020-FY2026) |
| `scripts/` | Python scripts that hold the transcribed figures, run the checks and rebuild every file in `data/` |
| `docs/verification_note_interest.md` | How each interest figure was checked |
| `docs/sources.md` | Every source publication with its address |
| `stata/*.dta` | Every table as a Stata file (Stata 14 or later), with variable labels, value labels for series and government, and a numeric fiscal year `fy` |
| `stata/load_fiscal_panel.do` | Do-file that builds the .dta files from the CSVs, with all labels, and runs a short example |
| `r/load_fiscal_panel.R` | R script that loads every CSV with labels and factors and runs the same example |

## Using it in Stata or R

**Stata:** open a ready-made file, for example `use stata/pakistan_fiscal_panel_fy2002_fy2026_long.dta`, or run `do stata/load_fiscal_panel.do` from the repository folder to rebuild every .dta from the CSVs and run the example. On Kaggle all files sit in one folder, and the do-file finds the CSVs there too; elsewhere set `global SAHIH_DATA "path"` first.

**R:** `source("r/load_fiscal_panel.R")` puts every table in the list `sahih` and runs the example. It needs the readr package; with haven installed it also reads the .dta file.

The example shows the average yearly growth of federal interest payments and their ratio to NFC transfers.

The Stata and R files hold the same values as the CSVs. They add only this coding:

| Variable | Coding |
|---|---|
| `series` | 1 Interest payments, total; 2 Interest payments, domestic debt; 3 Interest payments, foreign debt; 4 NFC transfers to provinces; 5 Education spending |
| `government` | 1 Federal; 2 Punjab; 3 Sindh; 4 Khyber Pakhtunkhwa; 5 Balochistan; 6 All provinces; 7 Pakistan (total). Also used in `education_crosscheck_es_vs_pie` |
| `fy` | Fiscal year as a number, the year it ends: 2002 = FY2002 = July 2001 to June 2002 (all tables except the discrepancy log) |

In R the coded columns are factors with these labels, in this order. The panel unit is series and government: in Stata, `egen panel_id = group(series government)` then `xtset panel_id fy`. The discrepancy log is saved as `fiscal_panel_discrepancies.dta`, so the file names do not clash with the other Sahih Data dataset.

## Columns (long panel)

| Column | Meaning |
|---|---|
| `series` | Interest payments (total, domestic debt, foreign debt), NFC transfers to provinces, or Education spending |
| `government` | Federal, Punjab, Sindh, Khyber Pakhtunkhwa, Balochistan, All provinces (NFC total) or Pakistan (total) (education) |
| `fiscal_year` | FY2002 to FY2026; FY2002 = July 2001 to June 2002 |
| `value` | Rs million, nominal |
| `unit` | Always "Rs million" |
| `source` | Publication and table the figure was read from |
| `source_url` | Address of that publication, where one is known |
| `second_source` | Independent publication that confirms the figure, or the gap to it |
| `flag` | See below; blank means no known issue |
| `note` | Coverage, the NFC award in force, and any correction made |

### Flags

| Flag | Meaning | Rows |
|---|---|---|
| `single source` | No independent second publication found (NFC provincial rows FY2002-FY2010) | 40 |
| `provisional` | The source report is marked provisional (FY2002) | 8 |
| `derived, not printed` | Computed from published levels and growth rates (education FY2006) | 6 |
| `partial year (July-March)` | Only nine months are published so far (education FY2026) | 6 |
| `sources differ >10%` | Economic Survey and FABS actuals differ by more than 10% | 6 |
| `incomplete reporting` | Full-year figure is below the same year's nine-month figure (education FY2025: Punjab, KP, Pakistan total) | 3 |
| `sources differ` | Finance Division and SBP differ (NFC total FY2026, Rs 20 billion) | 1 |

## Definitions

- **Interest payments:** federal government mark-up payments only. Provincial interest is excluded. The line is called "Interest" before FY2013 and "Mark-up payments" after. Full-year July-June accounts as printed, which the Finance Division marks provisional; not budget or revised estimates.
- **NFC transfers:** the federal "Transfer to Provinces" line, which covers the divisible pool plus straight transfers. Three regimes apply: the 1997 award to FY2006, the 2006 distribution order for FY2007-FY2010, and the 7th NFC Award from FY2011. Khyber Pakhtunkhwa appears as NWFP in sources before FY2011.
- **Education spending:** public education expenditure from the PRSP budgetary expenditure tables, current plus development. FY2024 is missing from the Economic Survey, so it comes from FABS actual expenditure in the Pakistan Institute of Education report; its total covers the federal government and the four provinces, not AJK and Gilgit-Baltistan.

## How it was built and checked

1. Each figure was read from the text layer of the source PDF, downloaded from the publisher's site, and typed into the scripts in `scripts/`.
2. The scripts check that the parts add up: domestic plus foreign interest equals total, and the four provinces equal the NFC total, within Rs 1 million for rounding in the source.
3. Each figure was compared with a second publication where one exists:
   - **Interest, FY2002-FY2026:** every year matches either a later *Economic Survey* (Table 4.5) or the SBP *Monthly Statistical Bulletin*. SBP prints Rs billion to one decimal, so those years are confirmed to within Rs 100 million.
   - **NFC, FY2011-FY2025:** the total and all four provinces match SBP's annual reports and statistical supplements. For FY2002-FY2010, the FY2002 and FY2005-FY2007 totals match SBP annual reports; for other early years SBP shows budget estimates or a narrower measure (see `data/discrepancies.csv`). Provincial rows for FY2002-FY2010 have no independent source and carry the `single source` flag. The FY2026 total differs from SBP by Rs 20 billion.
   - **Education, FY2020-FY2026:** compared with FABS actuals and budget allocations from the Pakistan Institute of Education (`data/series/education_crosscheck_es_vs_pie.csv`).
4. Where sources disagree, the panel keeps one figure and logs both in `data/discrepancies.csv`.

To rebuild every file: `python3 scripts/build_interest_table.py`, `python3 scripts/build_nfc_education_tables.py`, `python3 scripts/build_education_crosscheck.py`, then `python3 scripts/build_release.py` (needs `openpyxl`).

## Known issues to read before using it

- **Education FY2025 is incomplete.** The *Economic Survey 2025-26* gives Punjab Rs 177,985 million for the full year, below the Rs 381,516 million that the *Economic Survey 2024-25* printed for July-March of the same year. KP looks too low as well. Use FY2025 with care, or not at all.
- **Education FY2026 covers July-March only.**
- **Education FY2024 comes from a different accounting source** (FABS actuals, not PRSP), so the break between FY2023, FY2024 and FY2025 is partly a change of source.
- **Federal interest FY2007:** older *Economic Survey* editions (2007-08, 2008-09) print a different federal interest series, which turns the FY2007 rise from 56% into 37%. The panel follows Fiscal Operations, which later Surveys also follow.
- **NFC, FY2007-FY2010, Sindh:** SBP's provincial tables, built from provincial budget statements, show transfers 31-47% lower than the Finance Division. SBP's measure appears to leave out straight transfers such as gas royalties.
- **Provisional figures:** the Finance Division marks all its July-June fiscal operations reports provisional. No figure was checked against the Controller General of Accounts' audited annual accounts.

## Sources and credit

Figures are taken from publications of:

- Finance Division, Government of Pakistan: *Pakistan Fiscal Operations* reports and *Pakistan Economic Survey* (finance.gov.pk)
- State Bank of Pakistan: *Monthly Statistical Bulletin*, *Annual Report* and statistical supplements (sbp.org.pk), used as second sources
- PRSP Secretariat, Finance Division: PRSP progress and annual reports
- Pakistan Institute of Education, Ministry of Federal Education and Professional Training: *Public Financing in Education 2025-26*

The full list with addresses is in `docs/sources.md`. Rights in those publications stay with their publishers. Please cite them as well as this dataset.

## Licence

- **Data, codebook, flags, notes and documentation:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may share and adapt them, including commercially, as long as you credit this dataset.
- **Scripts in `scripts/`:** MIT licence.

The licence covers this compilation and the work added to it. It does not grant any right in the source publications themselves. See `LICENSE.md`.

If you are a publisher of one of the sources and want a figure changed or removed, open an issue or write to affenay999@gmail.com.

## How to cite

> Faizan Ali (2026). *Pakistan Fiscal Panel, FY2002-FY2026: federal interest payments, NFC transfers and education spending* (Version 1.1) [Data set]. Sahih Data. https://github.com/SahihData/pakistan-fiscal-panel. Compiled from Finance Division, Government of Pakistan, and State Bank of Pakistan publications.

A machine-readable citation is in `CITATION.cff`.

## Corrections

Found an error? Open an issue with the year, the series and the page of the source publication. Corrections are listed in `CHANGELOG.md`.
