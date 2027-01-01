# Codebook and notes

The same text as the `read_me` sheet of the workbook.

## What this is

Provincial budget vs actual spending for Punjab, Sindh, Khyber Pakhtunkhwa and Balochistan, FY2017-FY2026, with every published version of each figure kept (revision archive).

## fiscal_year

FY2017 = July 2016 to June 2017, and so on.

## item

current_total = all non-development spending (current revenue + current capital; for Punjab without Account-II wheat trading and commercial bank loan repayment); development = development spending as each province reports it (ADP, foreign project assistance, federal grants; Finance Division: PSDP); total = current_total + development, plus Account-II food operations for Punjab in its own documents.

## archive items

current_revenue, current_capital, current_capital_incl_food (Punjab White Papers: A/C-I plus A/C-II food), current_total, current_total_excl_food, food_wheat_trading, food_bank_loan_repayment, development, psdp_provincial, total, total_incl_discrepancy, statistical_discrepancy.

## version

budget_estimate (passed in June before the year), revised_estimate (published in June at the year's end), actual (provincial accounts, printed in later budget documents or audited financial statements), actual_provisional (part-year actual marked *), actual_finance_division (Finance Division Fiscal Operations July-June, provisional), utilization_chart (Balochistan PSDP chart).

## values

Rs million, nominal. value_as_published and unit_as_published keep the printed number; Rs billion figures are rounded to 0.1 or 0.001 billion in the source.

## published

Month the document was presented (budget documents: June of the budget year).

## read_method

pdf_text = PDF text layer; app_text = text extracted from the PDF by software; image_read = read by eye from a scanned page (no text layer), so check against the scan; chart_label = data label on a chart; derived = calculated from published parts (see note).

## panel rule

budget_estimate = first published table figure; revised_estimate = last published; actual_province = last published provincial actual; actual_finance_division total = current + development (statistical discrepancy left out).

## fd_actual_pct_of_budget

Finance Division actual as % of the first budget estimate. Definitions differ by province (see flags), so compare within a province over time first.

## Finance Division definition

Finance Division's provincial current expenditure looks like current revenue expenditure only: Punjab's own accounts print current revenue expenditure within 1% of Finance Division's current expenditure in FY2018-FY2025 (e.g. FY2025: Rs 2,568,369 vs 2,568,664 million); FY2017 is the exception (851,098 vs 716,090). So where a province's current capital spending is large, fd_actual_pct_of_budget for current_total understates execution; the archive keeps current_revenue separately for a like-for-like check.

## coverage.csv

B = budget estimate, R = revised estimate, P = provincial actual, F = Finance Division actual; '-' = not found.

## Known gaps

Balochistan White Papers before 2025-26 are no longer on the Finance Department site. The compiler holds copies of the 2016-17, 2017-18, 2018-19, 2020-21, 2023-24 and 2024-25 White Papers (the 2023-24 copy is from a document-sharing site; the 2018-19 copy's summary tables are images, so not read) and the Annual Budget Statements 2019-20, 2020-21, 2021-22, 2023-24, 2025-26 and 2026-27, which also give provincial accounts (actuals) for FY2018-FY2020, FY2022, FY2024 and FY2025. Revised FY2018 and FY2022, and audited actuals for FY2018, FY2019, FY2022 and FY2023, also come from the Accountant General's audited Financial Statements 2016-17, 2018-19 and 2022-23 (Statement of Comparison of Budget and Actual Expenditure by Departments; each gives the year and the year before), which the compiler holds; FY2021 actuals come from the Auditor-General's Audit Report on the Accounts of Government of Balochistan, audit year 2021-22 (total expenditure Rs 343,253 million from the 2020-21 Financial Statements, PSDP spending Rs 98.684 billion; its unspent Rs 43.763 billion plus spending gives the revised total 387,016, matching the 2021-22 budget statement); their revised FY2019 total (308,072) is lower than the 2019-20 budget statement's (313,116), and its current plus development parts match the statement's. Other Balochistan development budget figures before FY2025 come from charts in the 2026-27 paper (derived). Balochistan current_total includes state trading in food (Rs 10-18 billion a year to FY2025). Punjab White Paper 2023-24 not found; its figures come from the Annual Budget Statement 2023-24 instead. Punjab's own accounts for FY2017-FY2025 come from its Annual Budget Statements 2018-19 to 2026-27; the 2025-26 paper counts the estimated provincial surplus inside total expenditure, so its total is recalculated without it. Sindh Budget at a Glance prints no actuals. Sindh's actual total spending comes from the Accountant General's audited Financial Statements 2016-17, 2018-19, 2019-20, 2021-22, 2022-23, 2023-24 and 2024-25 (scanned copies held by the compiler, read by eye; each total checked as the sum of its revenue and capital payments where legible), covering FY2017-FY2025; where two statements print the same year they agree. These statements print no current/development split, and their total covers more than Budget at a Glance's (their own original budget runs 0.2% to 14% above Budget at a Glance's), so their budget columns are kept apart as budget_original_audited and budget_revised_audited, and the panel's flags give actual as a share of the same statement's revised budget. KP's FY2025 actuals and FY2026 revised come from its scanned Annual Budget Statement 2026-27, read by eye. KP White Papers 2022-23 and 2024-25 print 11-month actuals in place of revised estimates, so KP's revised FY2022 and FY2024 (and revised current spending for FY2020) come from its Annual Budget Statements (copies held by the compiler); KP's own figures count debt servicing in current expenditure, and from the 2021-22 White Paper on, KP's actual development spending is revised upward from the accounts its budget statements print (FY2019: 114,120 to 143,000; FY2021: 190,027 to 214,200 Rs million), likely because the later figures add foreign-funded project spending (not confirmed in the papers). The 2018-19 statement, presented late, prints 2017-18 accounts, not 2016-17. KP's own FY2017 actual total (Rs 458.2 billion, against a Rs 505.0 billion budget) comes from the Finance Department's Actual Revenue & Expenditure Report 2018-19 (June 2020, Introduction Table 1; excludes ex-FATA), which prints no FY2017 current/development split; the same report gives FY2018 and FY2019 actuals on the later, higher development basis (FY2018: 148.9 against 117.4 billion in the accounts), and the panel uses it for FY2018 so that KP's actual series follows one basis. KP's audited Financial Statements 2017-18 (scanned; held by the compiler, read by eye, not used) consolidate district governments' own payments and split spending into revenue and capital, not current and development: total payments Rs 606,543 million for FY2017 and 655,064 million for FY2018 (517,871 before district governments), against 472,701 million in KP's own FY2018 accounts. Its 2016-17 statement (also scanned and supplied) has the same consolidated layout, so it is not used either.

## Sources

Sindh Finance Department Budget at a Glance 2016-17 to 2026-27; Accountant General Sindh audited Financial Statements 2016-17, 2018-19, 2019-20 and 2021-22 to 2024-25; KP Finance Department White Papers 2016-17 to 2026-27 and Annual Budget Statements 2018-19, 2020-21, 2022-23, 2024-25 and 2026-27, and Actual Revenue & Expenditure Report 2018-19; Punjab Finance Department White Papers 2016-17 to 2022-23 and 2024-25 to 2026-27, and Annual Budget Statements 2018-19 to 2026-27; Balochistan Finance Department Budget White Papers 2016-17, 2017-18, 2020-21, 2023-24 to 2026-27 and Annual Budget Statements 2019-20 to 2021-22, 2023-24, 2025-26 and 2026-27; Accountant General Balochistan audited Financial Statements 2016-17, 2018-19 and 2022-23; Auditor-General of Pakistan Audit Report on the Accounts of Government of Balochistan, audit year 2021-22; Finance Division Fiscal Operations July-June 2016-17 to 2025-26, Tables 6-9.

## Licence

Data CC BY 4.0, scripts MIT, as in dataset 1. Source documents publish no reuse terms.
