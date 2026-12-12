# Testing Sales, Inventory, and Expenses

## Automated regression tests

From the repository root, run the whole automated suite (the print-based
`test_pipeline.py` is excluded because it is a smoke script, not a test):

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -p "test_[a-oq-z]*.py"
```

Add `-v` for one line per test. Run a single file with, for example,
`.\.venv\Scripts\python.exe -m unittest discover -s tests -p "test_forecasting.py"`. Tests must
be run from the repository root because fixtures use relative paths.

| Test file | What it covers |
|---|---|
| `test_sales_trend.py` | Loader and delimiter/header handling, date parsing, trend granularity and chart labels, insight wording, and every CSV in `data/sales/`. |
| `test_validation_cleaning.py` | Each validation check and cleaning step on small inputs: missing columns, blocking vs. fixable amounts, supported date formats, duplicates, category normalization. |
| `test_recommendations.py` | Recommendation cards (counts, previews, examples), category spelling suggestions, and accept/reject behavior in `clean_with_choices`. |
| `test_column_mapping.py` | Suggested and applied column mappings for custom headers. |
| `test_upload_diagnosis.py` | Friendly loader errors, upload-setting diagnosis, and conservative dataset-type detection. |
| `test_cleaning_report.py` | Contents of the downloadable cleaning report. |
| `test_transformation.py` | KPIs, category and date aggregation, zero-revenue handling, and generated insights. |
| `test_forecasting.py` | Daily totals and the 30-day horizon across clean, messy, returns, yearly, single-category, and zero-revenue Sales fixtures; forecast directions, chart window and date labels, projected total, daily values, and both Sales dashboards. |
| `test_all_fixture_workflows.py` | Actual upload and guided workflow for all 41 bundled CSVs, expected invalid-file blocks, header and delimiter options, column mappings, downloads, and non-finite numeric edge cases. |
| `test_dataset_mismatch.py` | Warnings for all mismatched standard dataset types, switching and re-uploading, headerless guidance, and custom mapping despite a warning. |
| `test_app_flow.py` | Headless workflow from a seeded Sales check page through fixes, dashboard, report, reset, blocked files, and eligible fixtures reaching Insights. |
| `test_inventory.py` | Inventory validation, recommendation cards, accept/reject cleaning, KPIs, charts data, insights, low-stock logic, report, loader, mapping, the 100-row fixtures, and each issue-specific fixture in `data/inventory/`. |
| `test_inventory_app_flow.py` | Headless Inventory workflow: actual CSV upload, custom-header mapping, cards, accept/reject, negative-row removal, dashboard, insights, blocked files, and the dataset type switch resetting state. |
| `test_expenses.py` | Expenses CSV loading, custom-header mapping, validation, cleaning choices, reports, KPIs, category/vendor/date analysis, insights, date-only preview formatting, and all fixture scenarios. |
| `test_expenses_app_flow.py` | Headless Expenses upload, custom-header mapping, cleaning, dashboard, insights, blocked inputs, and dataset switching. |

`test_sales_trend.py` in detail: it verifies date parsing, trend interval
boundaries, explicit

chronological labels for daily, weekly, and monthly charts, and analysis
behavior across every standard CSV in `data/sales/`. It tests headerless
loading with comma- and semicolon-delimited fixtures, including a messy file,
and checks that a headerless file with the wrong column count is rejected with
an explicit explanation that the missing named field cannot be identified
without headers. It also checks the generic CSV parser, tab delimiters with
and without headers, mismatched header settings, and the intentionally
invalid headered fixture for the missing required `amount` column. Validation
mask tests verify which amount/date values are invalid. The suite also checks
that single-category and zero-revenue cases produce sensible insights, dates
in insights use full month names, and amounts with dollar signs and thousands
separators are counted for cleaning.

## Pipeline smoke check

Run the separate print-based sample pipeline check:

```powershell
.\.venv\Scripts\python.exe tests\test_pipeline.py
```

It loads `data/sales/sales_sample_10.csv`, applies the cleaning functions,
calculates metrics and aggregations, and prints generated insights. This is a
small smoke check; the automated regression suite covers a broader set of
cases.

## Fixture inventory

| File | Scenario |
| --- | --- |
| `sales_sample_10.csv` | Small, ordinary sales dataset; used by the smoke script. |
| `sales_clean_100.csv` | Clean dataset with 100 rows. |
| `sales_clean_1000.csv` | Clean dataset with 1,000 rows. |
| `sales_messy_11.csv` | Small dataset with mixed data-quality issues. |
| `sales_messy_1000.csv` | Larger messy dataset with missing values, duplicate rows, inconsistent category capitalization/spelling, malformed dates, and formatted amounts. |
| `sales_custom_headers_8.csv` | Valid data under non-standard headers (`Transaction Date`, `Revenue`, `Department`, `Product`) plus an unused `Region` column; exercises column matching. Excluded from the exact-schema fixture test. |
| `sales_misspelled_categories_20.csv` | Twenty rows with typo categories (`Electonics`, `Clothng`, `Fodd`) and a legitimate rare category (`Toys`) that must not be flagged. |
| `sales_returns_100.csv` | Sales data including return/negative-amount cases. |
| `sales_single_category_50.csv` | Dataset with a single category. |
| `sales_validation_issues_5.csv` | Small dataset for validation and cleaning scenarios. |
| `sales_yearly_trend_365.csv` | Daily records spanning a year for date-oriented analysis. |
| `sales_zero_revenue_12.csv` | Zero-revenue edge case for safe KPI, chart, and insight behavior. |
| `sales_missing_amount_2.csv` | Intentionally invalid schema: required `amount` column is omitted. |
| `sales_no_headers_clean_8.csv` | Clean eight-row sales file with no header row. |
| `sales_no_headers_messy_6.csv` | Headerless six-row file with currency values, inconsistent category case, a missing amount, an invalid date, a negative amount, and a duplicate. |
| `sales_no_headers_semicolon_4.csv` | Headerless four-row sales file using semicolons. |
| `sales_no_headers_missing_column_2.csv` | Intentionally invalid headerless file with only three columns. |

### Inventory fixtures (`data/inventory/`)

| File | Scenario |
| --- | --- |
| `inventory_clean_100.csv` | One hundred clean rows with required and optional columns. |
| `inventory_messy_100.csv` | One hundred rows with duplicates, missing and negative numbers, category typos, a blank category, and formatted cost. |
| `inventory_negative_quantity.csv` | One negative quantity with otherwise valid rows. |
| `inventory_missing_cost.csv` | One missing unit cost with otherwise valid rows. |
| `inventory_missing_quantity.csv` | One missing quantity with otherwise valid rows. |
| `inventory_duplicates.csv` | Two repeated rows for duplicate detection and removal. |
| `inventory_low_stock.csv` | Items below, at, and above reorder levels. |
| `inventory_clean_20.csv` | Clean file with all six columns and one low-stock item. |
| `inventory_messy_20.csv` | 2 duplicate rows, a missing quantity and unit cost, a negative quantity and unit cost, misspelled categories (`Electonics`, `Clothng`, `Fodd`), a blank category, and `$`/comma unit costs. |
| `inventory_minimal_8.csv` | Only the four required columns (no low-stock check). |
| `inventory_custom_headers_6.csv` | Non-standard headers (`SKU`, `Department`, `Qty on Hand`, `Cost per Unit`, `Reorder Point`); exercises column matching. |
| `inventory_no_headers_5.csv` | Headerless, four columns. |
| `inventory_non_numeric_5.csv` | Text in quantity and unit cost; cleaning is blocked until the file is fixed. |
| `inventory_missing_column_5.csv` | No `unit_cost` column; blocked. |
| `inventory_zero_value_6.csv` | Every item has zero value; dashboard and insights must not crash or compare shares. |

### Expenses fixtures (`data/expenses/`)

| File | Scenario |
| --- | --- |
| `expenses_clean_100.csv` | One hundred clean rows for KPI, dashboard, and analysis coverage. |
| `expenses_messy_100.csv` | One hundred rows with duplicates, missing amounts, category typos, unreadable dates, and formatted amounts. |
| `expenses_custom_headers.csv` | Non-standard transaction, amount, category, and supplier headers for column mapping. |
| `expenses_duplicates.csv` | Repeated expense row for duplicate detection and removal. |
| `expenses_invalid_amount.csv` | Non-numeric amount that blocks cleaning. |
| `expenses_missing_amount.csv` | Missing amount for accept/reject fill behavior. |
| `expenses_missing_column.csv` | Missing required `vendor` column. |
| `expenses_no_headers.csv` | Headerless four-column expenses file. |
| `expenses_zero_total.csv` | Zero-amount rows for safe KPI and category-share handling. |

## Test execution record: December 11, 2026

The full regression command below passed **188 test methods in 49.513
seconds** on Windows. The new method checks that the workflow scroll
component receives each step with a stable identity.

```powershell
.\venv\Scripts\python.exe -m unittest discover -s tests -p "test_[a-oq-z]*.py" -v
```

In a separate browser check using the bundled messy Sales, Inventory, and
Expenses fixtures, navigating from the bottom of the check screen to the
dashboard returned the main content to the top for each dataset type. A
same-step cleaning-choice change retained the scroll position. This browser
check supplements the automated suite; the component's JavaScript and
actual scrolling are not exercised by the Python test.

## Test execution record: December 7, 2026

The full regression suite and the separate pipeline smoke script were rerun
on Windows with Python 3.13.3, pandas 3.0.6, Streamlit 1.67.0, Altair 6.3.0,
NumPy 2.5.3, and scikit-learn 1.9.1:

```powershell
.\venv\Scripts\python.exe -m unittest discover -s tests -p "test_[a-oq-z]*.py" -v
.\venv\Scripts\python.exe tests\test_pipeline.py
```

The regression suite ran **187 test methods in 46.419 seconds: OK**. The
fixture workflow covered the 41 bundled CSVs (17 Sales, 15 Inventory, and
9 Expenses): 35 expected to proceed and 6 expected to be blocked. Methods
can contain multiple subtests, so this is not a count of individual
assertions.

The existing messy-Sales AppTest was strengthened to assert the report's
990 final rows, 8 duplicates removed, 2 missing amounts filled, and 5
unreadable dates retained; dashboard totals of $28,306.96, $28.59 average,
990 records, and Food as the top category; and the top, bottom, and forecast
direction insights. These assertions are part of an existing test method, not
additional test methods. The separate smoke script completed and printed
$217.94 total sales, $21.79 average, and 10 records; it does not assert them.

The passing run logged bare-mode context and `use_container_width` deprecation
warnings, as well as an Arrow mixed-type preview conversion warning for which
Streamlit applied an automatic type fix. No new browser, usability,
forecast-accuracy, accessibility, performance, or security study was
performed in this rerun. Automated checks and fixture examples do not prove
that all possible inputs or user workflows work.

## Test execution record: November 28, 2026

The current checkout was tested on Windows with Python 3.13.3, pandas 3.0.6,
Streamlit 1.67.0, Altair 6.3.0, NumPy 2.5.3, and scikit-learn 1.9.1. From
the repository root:

```powershell
.\venv\Scripts\python.exe -m unittest discover -s tests -p "test_[a-oq-z]*.py" -v
.\venv\Scripts\python.exe tests\test_pipeline.py
```

The regression suite ran **187 test methods in 46.512 seconds: OK**. The
fixture workflow test exercised all 41 bundled CSVs: 35 expected to reach
results and six expected to be blocked. Methods may include multiple
subtests, so 187 is not the number of individual scenarios or assertions.
The print-based smoke script completed and displayed 10 records, $217.94
total sales, and a $21.79 average; it does not assert these results.

The first attempt used Streamlit 1.64.0, below the `>=1.66.0` requirement,
and produced 19 failures and 12 errors: Sales forecast rendering called
`altair_chart` with an unsupported `alt` argument. After installing the
existing requirements, the complete suite was rerun successfully. The
passing run still logged Streamlit `use_container_width` deprecation notices,
bare-mode context messages, and an Arrow mixed-type preview conversion warning
with an automatic type fix. No browser, usability, forecast-accuracy,
accessibility, performance, or security study was conducted in this run.

## Recorded development verification: November 19, 2026

On November 19, 2026, the full automated regression suite passed all 187 tests
using Python 3.14.7, pandas 3.0.6, Streamlit 1.66.0, Altair 6.3.0, and
scikit-learn 1.9.1.
Coverage includes the Sales, Inventory, and Expenses workflow screens,
dataset-specific loaders and mappings, cleaning choices and reports,
dashboards, insights, date-only cleaned previews, and the bundled fixture
scenarios. The fixture workflow matrix uploads all 41 supplied CSVs and checks
the expected blocked or completed workflow, while additional cases cover
infinite values and the optional inventory reorder level. The separate Sales
pipeline smoke check also completed successfully. These checks are automated development verification; they are
not a browser-based usability study or evidence of business impact.

## Test execution record: November 22, 2026

The following results describe this particular run, not a guarantee about later
versions. This run used the earlier code at commit `c45b9a9`, before the
forecasting and additional fixture tests were incorporated. Tests were run on
Windows from the repository root using the
project virtual environment: Python 3.13.3, pandas 3.0.6, Streamlit 1.64.0,
Altair 6.3.0, and NumPy 2.5.3. The working tree contained existing changes to
the README and report draft; neither was used as a test input.

| Check | Command or procedure | Observed result |
| --- | --- | --- |
| Automated regression | `.\venv\Scripts\python.exe -m unittest discover -s tests -p "test_[a-oq-z]*.py" -v` | **Pass:** 170 test methods, 18.452 seconds, `OK`; no failures or skipped tests reported. Some methods execute multiple fixture subtests. |
| Sales pipeline smoke | `.\venv\Scripts\python.exe tests\test_pipeline.py` | **Completed:** 10 sales records, total $217.94, average $21.79; category totals Electronics $125.00, Clothing $63.98, Food $28.96. This script prints results rather than asserting them. |
| Application server | `.\venv\Scripts\python.exe -m streamlit run frontend\streamlit_app_v2.py --server.headless true --server.port 18651 --browser.gatherUsageStats false` | **Pass:** `http://localhost:18651/_stcore/health` returned HTTP 200 and `ok`. The server was stopped after testing. |
| Browser workflow | Upload a clean CSV for each dataset type, proceed through checks and dashboard to Insights. | **Pass for the three specific cases below**, with chart warnings noted under limitations. This was an interactive browser smoke check, not an exhaustive manual evaluation. |

### Automated suite breakdown

Counts are test methods, not individual assertions or fixture subtests. The
test files contain the full inputs, assertions, and fixture loops for
reproduction; the table below groups all 170 methods by source.

| Test file | Methods passed | Coverage |
| --- | ---: | --- |
| [`test_app_flow.py`](../tests/test_app_flow.py) | 9 | Sales check page, decisions, reports, dashboard, insights, blocking, reset, and fixture workflows. |
| [`test_cleaning_report.py`](../tests/test_cleaning_report.py) | 5 | Accepted and rejected fixes, date removal, clean input, and mapping in reports. |
| [`test_column_mapping.py`](../tests/test_column_mapping.py) | 7 | Header suggestions, precedence, matching and invalid mappings. |
| [`test_expenses.py`](../tests/test_expenses.py) | 17 | Expense loading, mapping, validation, cleaning, analysis, insights, and fixtures. |
| [`test_expenses_app_flow.py`](../tests/test_expenses_app_flow.py) | 6 | Expense uploads, mapping, dashboard, insights, blocking, and state reset. |
| [`test_inventory.py`](../tests/test_inventory.py) | 51 | Inventory validation, cleaning choices, reports, loading, mapping, metrics, insights, and fixtures. |
| [`test_inventory_app_flow.py`](../tests/test_inventory_app_flow.py) | 14 | Inventory upload and check-page flows, choices, dashboard, insights, blocking, and state reset. |
| [`test_recommendations.py`](../tests/test_recommendations.py) | 13 | Sales recommendations, previews, category suggestions, and cleaning choices. |
| [`test_sales_trend.py`](../tests/test_sales_trend.py) | 14 | Sales loading, fixtures, validation masks, trend intervals and labels, and insights. |
| [`test_transformation.py`](../tests/test_transformation.py) | 9 | Sales metrics, category and date aggregations, shares, and insights. |
| [`test_upload_diagnosis.py`](../tests/test_upload_diagnosis.py) | 10 | CSV loading errors and diagnoses of upload settings and empty data. |
| [`test_validation_cleaning.py`](../tests/test_validation_cleaning.py) | 15 | Sales column, missing-value, amount and date validation and cleaning. |

### Report-ready test cases

The expected outcomes below come from the linked automated assertions. Each
listed test passed in this run. A row can summarize more than one test; the
suite breakdown and source files above provide the complete case inventory.

| ID | Input and action | Expected result | Observed |
| --- | --- | --- | --- |
| TC-01 | Load headered and headerless sales files, including comma, semicolon, and tab examples. | Required sales columns and records are read; valid headerless examples support analysis. | Pass ([sales tests](../tests/test_sales_trend.py)). |
| TC-02 | Load a headerless sales file with three instead of four columns. | Reject it and explain that the missing named field cannot be identified without headers. | Pass ([sales tests](../tests/test_sales_trend.py)). |
| TC-03 | Use empty, non-text, malformed, header-only, wrong-delimiter, and mismatched-header inputs. | Loader errors or upload diagnoses identify the problem instead of treating input as normal data. | Pass ([upload diagnosis tests](../tests/test_upload_diagnosis.py), [sales tests](../tests/test_sales_trend.py)). |
| TC-04 | Map custom headers and try missing or repeated assignments. | Appropriate aliases are suggested; a valid mapping renames and orders columns, while missing/reused assignments are rejected. | Pass ([mapping tests](../tests/test_column_mapping.py)). |
| TC-05 | Validate missing columns, empty cells, currency-formatted amounts, non-numeric values, and dates. | Missing fields are identified; empty amounts are distinguished from unreadable values; supported dates parse and impossible dates are invalid. | Pass ([validation tests](../tests/test_validation_cleaning.py)). |
| TC-06 | Review a five-row sales dataset with one duplicate, one missing amount, and one invalid date. | Recommendations show each issue and its affected row; accepting defaults removes one duplicate, fills the amount, and retains the invalid date for exclusion from trends. | Pass ([recommendation tests](../tests/test_recommendations.py)). |
| TC-07 | Reject duplicate removal and missing-amount fill; separately choose to remove invalid-date rows. | Rejected fixes leave values/rows in place; selecting date removal removes the affected row. | Pass ([recommendation tests](../tests/test_recommendations.py)). |
| TC-08 | Review misspelled sales categories and a legitimate rare category, then accept or reject a correction. | `Electonics`, `Clothng`, and `Fodd` are suggested for correction; `Toys` is not flagged; only accepted corrections are applied. | Pass ([recommendation tests](../tests/test_recommendations.py)). |
| TC-09 | Generate a sales cleaning report after accepting or rejecting fixes. | Report describes row counts, decisions, conversion counts, and any applied mapping; kept values are not described as removed. | Pass ([report tests](../tests/test_cleaning_report.py)). |
| TC-10 | Aggregate sales of $10, $30, and $60 across Food and Books. | Total $100, average $33.33, 3 records; Food $70 and Books $30; shares total 100%. | Pass ([transformation tests](../tests/test_transformation.py)). |
| TC-11 | Analyze sales across different date spans, including zero revenue and a single category. | Trend interval and labels follow the tested boundaries and chronological order; edge-case insights and zero shares do not fail. | Pass ([sales tests](../tests/test_sales_trend.py), [transformation tests](../tests/test_transformation.py)). |
| TC-12 | Run the Sales check page on `sales_messy_1000.csv` and accept defaults. | No cleaned data exists before applying fixes; dashboard and report appear, with 1,000 starting rows and 8 duplicates removed. | Pass ([Sales AppTest](../tests/test_app_flow.py)). |
| TC-13 | Put a missing required field or non-numeric amount into the Sales check page. | The problem is displayed, cleaning is disabled, and a route back to upload is offered. | Pass ([Sales AppTest](../tests/test_app_flow.py)). |
| TC-14 | Load `inventory_messy_20.csv` and accept default cleaning choices. | Remove 2 duplicates and 1 blank-category row, fill 1 missing quantity and 1 missing cost, keep negative numbers; 20 rows become 17. | Pass ([inventory tests](../tests/test_inventory.py)). |
| TC-15 | Reject inventory duplicate/missing-value fixes or explicitly choose negative-row removal. | Rejected fixes keep values; choosing removal removes the 2 rows with negative quantity or cost. | Pass ([inventory tests](../tests/test_inventory.py)). |
| TC-16 | Analyze stock at, below, and above its reorder level, and input without the optional reorder column. | Low stock includes the threshold; the check is not performed when the optional column is absent. | Pass ([inventory tests](../tests/test_inventory.py), [Inventory AppTest](../tests/test_inventory_app_flow.py)). |
| TC-17 | Upload an Inventory CSV and map `SKU` and `Qty on Hand`; separately check non-numeric and missing required fields. | Upload and mapping proceed; invalid numeric values and missing fields block cleaning. | Pass ([Inventory AppTest](../tests/test_inventory_app_flow.py)). |
| TC-18 | Load headered/headerless expense files and map custom expense headers. | Required expense schema is assigned; `Transaction Date`, `Expense`, `Department`, and `Supplier` map to date, amount, category, and vendor. | Pass ([expense tests](../tests/test_expenses.py)). |
| TC-19 | Review `expenses_messy_100.csv`. | Detect 2 duplicates, 1 missing amount, 1 invalid date, and 2 currency-formatted values; clean a copy and retain the expense schema. | Pass ([expense tests](../tests/test_expenses.py)). |
| TC-20 | Keep or fill a missing expense amount; retain or remove an invalid-date row. | Choices are respected; when the invalid date is retained its amount still contributes to the total. | Pass ([expense tests](../tests/test_expenses.py)). |
| TC-21 | Analyze a four-record expense sample. | Total $200, average $50, Office Supplies 75% of spending, Acme $150, with a monthly peak in March. | Pass ([expense tests](../tests/test_expenses.py)). |
| TC-22 | Upload `expenses_clean_100.csv` through AppTest. | Dashboard shows $26,762.50 total, $267.62 average, 100 records, and Utilities as the largest category; Insights opens. | Pass ([Expenses AppTest](../tests/test_expenses_app_flow.py)). |
| TC-23 | Analyze zero-value inventory and zero-total expenses. | Analysis does not crash or manufacture meaningful share comparisons. | Pass ([inventory tests](../tests/test_inventory.py), [expense tests](../tests/test_expenses.py)). |
| TC-24 | Switch dataset type or start a new analysis after upload. | Relevant session state is cleared and the workflow returns to upload. | Pass ([Sales](../tests/test_app_flow.py), [Inventory](../tests/test_inventory_app_flow.py), and [Expenses](../tests/test_expenses_app_flow.py) AppTests). |

### Browser smoke cases

The browser check used the same local server and clean fixtures, starting a
new analysis and selecting the corresponding dataset type between cases.
Uploads were made through the browser file input. Dashboard values and
Insights text were observed in the rendered page.

| ID | Input and steps | Expected result | Observed |
| --- | --- | --- | --- |
| BR-01 | Upload `sales_sample_10.csv`; continue through checks and dashboard to Insights. | Clean file proceeds; sales dashboard and insights agree with sample totals. | Pass: checks showed 10 rows and 4 columns; dashboard showed $217.94 total and $21.79 average; Insights showed Electronics $125.00 and 10 records. |
| BR-02 | Upload `inventory_clean_20.csv`; continue through checks and dashboard to Insights. | Inventory dashboard and insights load. | Pass: dashboard showed $37,230.79 inventory value; Insights reported one item at or below reorder level. |
| BR-03 | Upload `expenses_clean_100.csv`; continue through checks and dashboard to Insights. | Expenses dashboard and insights load with the expected metrics. | Pass: dashboard showed $26,762.50 total, $267.62 average, 100 records, and Utilities as the largest category; Insights opened. |

### Warnings and limits

- The headless suite emitted Streamlit bare-mode `missing ScriptRunContext`
  warnings and notices to replace `use_container_width` with `width`. The
  Sales non-numeric-amount AppTest also logged an Arrow serialization
  `ArrowTypeError` for a mixed-type preview; Streamlit reported applying
  automatic type fixes and the blocking-validation test passed. The log is
  not evidence that every mixed-type preview renders correctly.
- Browser dashboards emitted the console warning `Scale bindings are
  currently only supported for scales with unbinned, continuous domains.`
  The three workflows reached Insights, but chart interaction behavior was
  not investigated or verified. The Sales quality summary also displayed
  the wording `0 amount with dollar signs or commass`; this was observed,
  not corrected in this testing pass.
- The Sales AppTests seed loaded data at the check page; the Inventory suite
  combines seeded check-page tests with upload tests, and Expenses AppTests
  exercise actual uploads. Fixture loops have exclusions and expected
  blocking cases: a passing suite does not mean every fixture was uploaded
  through the browser or checked in every UI state.
- The browser smoke covered only the three clean cases above. Downloads,
  chart interactions, all edge cases, accessibility, different browsers,
  performance, security, and user acceptance were not comprehensively
  tested. No code coverage percentage or user-study results were measured.
  The procedures below remain **suggested**, not completed test results.

Rerun the regression suite and smoke check after changes to loading, cleaning,
transformations, charting, or insight generation. Add a dated record when
verification is repeated.

## Suggested manual evaluation procedure

Upload-setting problems should be caught on the upload page with an
instruction to change a specific setting and choose the file again. Try: a
semicolon file with **Comma** selected (names **Semicolon**), a headerless file
with the header checkbox on (says the first row looks like data), a header-only
file (no data rows), an empty file, and a non-CSV file such as an image
renamed to `.csv`. None should show a Python error, and **Continue to data
checks** should not appear for the first three.

With **Sales** selected, upload `expenses_clean_100.csv`. Confirm the app
suggests Expenses and explains that switching clears the upload. Switch to
**Expenses**, choose the file again, and continue. Repeat with other standard
dataset combinations. If the selected type is correct but the file uses
different headers, confirm column matching remains available. Headerless and
ambiguous files cannot be reliably classified from headers.

For each valid fixture:

1. Upload the file in the Streamlit app.
2. Confirm the required-column check passes and the preview/shape are shown.
3. Review validation counts and the recommended actions (each shows a
   **Preview** of the affected rows or values), then apply them.
   Repeat with each fix accepted and rejected: duplicates (**Remove
   duplicates**), missing amounts (**Apply fix**; rejecting leaves them empty
   and excluded from KPIs), and invalid dates (**Exclude from trends** or
   **Remove rows entirely**). For `sales_misspelled_categories_20.csv`, accept
   and reject each category correction (for example `Electonics → Electronics`)
   and confirm `Toys` is not flagged. Confirm the row counts shown under **Impact**.
4. Confirm the cleaning summary and cleaned preview appear.
5. Confirm the dashboard and insights load without an error.
6. On the dashboard, open **View cleaning report** and download it. Check that
   rows before/after match the cleaning summary, and that accepted fixes read
   "removed"/"replaced" while rejected fixes read "kept"/"left empty". For
   `sales_messy_1000.csv` with defaults: 1000 rows before, 990 after, 8 duplicates
   removed, 2 missing amounts replaced with 0, 5 invalid dates excluded from
   trends, 3 currency-formatted amounts converted, and 2 blank-category rows removed.
   If you matched columns, the report should list them.
7. For the zero-revenue fixture, confirm the UI explains unavailable revenue
   comparisons instead of failing.

For `sales_missing_amount_2.csv`, confirm that validation identifies
`amount` as missing, directs the user to correct and re-upload the CSV, offers
a **Back to Upload Data** action, and prevents cleaning and analysis. In the
**Match your columns** form, confirm that leaving `amount` as "(not in my
file)" is rejected with a message, and that no other column is suggested for it.

For `sales_custom_headers_8.csv`, confirm the form suggests `Transaction Date`,
`Revenue`, `Department`, and `Product`, that **Use these columns** removes the
missing-column error and ignores `Region`, and that cleaning then continues to
the dashboard. Also try choosing the same file column for two values and confirm
it is rejected.

For valid `sales_no_headers_*.csv` files, turn off the header-row checkbox,
select the fixture's delimiter, and confirm the app recognizes the columns in
the order `date`, `amount`, `category`, `item`. The clean, messy, and
semicolon-delimited files should proceed through cleaning and analysis. The
`sales_no_headers_missing_column_2.csv` fixture should report the three
columns read, show the required four-column order, explain that the missing
named field cannot be identified without headers, and not enable progression
to validation.

For files with headers, keep the header option on. In either header mode,
select the delimiter that matches the file. A mismatch should show a
parsing/schema message that names missing columns when they can be identified,
and should not allow cleaning with incorrectly named columns. For validation
examples, check that displayed row numbers refer to one-based CSV data rows
(not counting a header row), and that quoted values identify the problematic
cells.

For a final project evaluation, record the Python and package versions, test
date, observed outcomes, and any user-study results. Fixture tests check
technical behavior; they do not, by themselves, establish usability for a
broad user population.

## Suggested manual Inventory evaluation

For Inventory, select **Inventory** in the **Dataset type** dropdown and try:

1. Upload `inventory_clean_100.csv`. Confirm it reaches the checks page without
   recommendations, then continue to the dashboard and insights.
2. Upload `inventory_messy_100.csv`. Review duplicate, missing-value, negative
   number, and category recommendations. Accept and reject choices, and check
   that the cleaning report reflects the decisions.
3. Upload each issue-specific fixture. Confirm negative quantities are kept
   unless removal is chosen, missing quantities and costs can be filled
   independently, duplicate rows are reported, and low-stock detection
   includes quantities at or below reorder levels.
4. Upload `inventory_custom_headers_6.csv`. Confirm the suggested header
   matches are correct and that applying the mapping allows cleaning.
5. Upload `inventory_non_numeric_5.csv` and `inventory_missing_column_5.csv`.
   Confirm each blocks cleaning and offers **Back to Upload Data**.
6. Upload `inventory_minimal_8.csv` and `inventory_zero_value_6.csv`. Confirm
   the missing optional reorder-level column disables low-stock checks and
   zero-value data renders without invalid comparisons.

The headless AppTest suite exercises the upload page, custom-header mapping,
recommended actions, cleaning, dashboard, insights, blocked-input cases, and
the dataset-type reset. This manual procedure is an additional visual check,
not a substitute for automated tests.

## Suggested manual Expenses evaluation

Select **Expenses** from the **Dataset type** dropdown and try:

1. Upload `expenses_clean_100.csv`, continue through checks, dashboard, and
   insights, and verify the four requested KPI cards.
2. Upload `expenses_messy_100.csv`. Review duplicate, missing amount, invalid
   date, and category-correction recommendations; accept and reject choices,
   then verify the cleaning report.
3. Upload `expenses_custom_headers.csv` and confirm that the transaction date,
   expense amount, department, and supplier headers are suggested and can be
   applied.
4. Upload `expenses_invalid_amount.csv` and `expenses_missing_column.csv`.
   Confirm non-numeric amounts and missing required fields block cleaning and
   provide a route back to upload.
5. Upload `expenses_zero_total.csv` and confirm no invalid share comparison is
   shown. Use `expenses_no_headers.csv` with the header option off and check
   that the required four-column order is assigned.
6. On the dashboard, check that cleaned preview dates display as calendar
   dates without `00:00:00`; downloaded CSV values remain suitable for data
   processing.
