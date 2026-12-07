# Business Intelligence Assistant: 10-minute supervisor demo

## Preparation and startup

1. Install Python 3.11 or newer. From the project root, double-click
   `run_app.bat` or run:

   ```powershell
   .\run_app.bat
   ```

   The launcher creates `.venv` and installs the requirements if packages
   are missing. Run it before the meeting in case setup takes time.
   Alternatively, follow the manual setup in the
   [README](../README.md#quick-start-windows).
2. Open the local Streamlit URL printed in the terminal, usually
   `http://localhost:8501`. Leave the terminal running. To stop the app later,
   press `Ctrl+C` in that terminal.
3. Keep the [Demo Files](../Demo%20Files/) folder open in File Explorer. It
   contains only the four CSVs used below. These are copies of the repository's
   sample data.
4. Practice at least once with a timer and enlarge the browser as needed. For
   all four files, keep the first-row-contains-headers option checked and the
   delimiter set to **Comma**.
5. To start over, use **Start New Analysis**. When switching dataset type,
   select the new type **before** choosing its file: switching clears the
   current upload.

## 0:00-0:45 | Introduction

> The Business Intelligence Assistant helps small businesses analyze
> CSV-based data through a guided workflow. It supports Sales, Inventory, and
> Expenses, and focuses on data quality before analytics.

## 0:45-3:30 | Sales upload, validation, and recommendations

Select **Sales**, upload `sales_messy_1000.csv`, and click **Continue to data
checks**. Point out 1,000 rows, 8 empty cells, 5 unreadable dates, 8 repeated
rows, and 3 currency-formatted amounts. Eight empty cells are across all
columns; the recommendation identifies 2 missing amounts specifically.

> The system identifies data-quality issues before analysis. If headers do
> not match, users can map columns; this particular file uses the required
> headers, so the mapping form is not needed.

Find the duplicate recommendation. It shows 8 duplicates and the impact
preview **1,000 → 992** for duplicate removal alone. Point out the checked
**Remove duplicates** and **Apply fix** choices and the invalid-date choice.

> Cleaning actions are reviewable and user-controlled. By default,
> unreadable dates are retained for totals but excluded from date-based
> analysis.

Leave the default choices in place and click **Apply selected fixes and view
dashboard**.

## 3:30-4:30 | Cleaning report

On the dashboard, open **View cleaning report**. With the default choices the
report shows:

- 1,000 rows before and 990 after.
- 8 duplicates removed; 2 blank-category rows also removed.
- 2 missing amounts replaced with zero; 3 formatted amounts converted.
- 5 unreadable-date rows kept in totals but excluded from date-based analysis.

> The report records what was found, which actions were taken, and the
> resulting row counts. The original uploaded file is not modified.

The 992 preview is for duplicate removal only; 990 is the final row count
after the additional blank-category cleanup.

## 4:30-6:00 | Sales dashboard and forecast

Show total sales ($28,306.96), average ($28.59), 990 records, the Food
category, the category chart, and the monthly trend. Scroll down to
**Forecast** and optionally open **View daily forecast**.

> The trend uses daily, weekly, or monthly aggregation depending on the
> available date span. The Sales forecast extrapolates daily net sales for
> 30 days after the latest usable date. It is a simple linear trend, not a
> guarantee; it does not account for seasonality.

## 6:00-7:00 | Sales insights

Click **Continue to Insights**. Point out Food as the highest category,
Clothing as the lowest, the monthly observations, and the declining forecast
summary.

> The insights are generated from the cleaned data and its calculated
> metrics, rather than directly from the raw upload.

## 7:00-8:00 | Required-column failure

Click **Start New Analysis**; keep Sales selected; upload
`sales_missing_amount_2.csv` and click **Continue to data checks**. Show the
message that the required `amount` column is missing and the disabled
**Apply selected fixes and view dashboard** button.

> Validation blocks cleaning and analysis when a required field is absent.
> The user can correct the file and return to upload. A missing column is
> different from an empty cell.

## 8:00-9:00 | Inventory

Click **Back to Upload Data**. Select **Inventory**, then upload
`inventory_low_stock.csv`. Continue to data checks and then dashboard. Point
out $92.00 total inventory value and the low-stock section. Continue to
Insights and show 3 items at or below reorder level.

> The same workflow also supports inventory. Inventory value is quantity
> times unit cost; the optional reorder level enables low-stock checks.

## 9:00-10:00 | Expenses and conclusion

Click **Start New Analysis**, select **Expenses**, then upload
`expenses_clean_100.csv`. Continue through checks to the dashboard. Briefly
show $26,762.50 total expenses, category spending, and **Expenses by Vendor**.
If time permits, continue to Insights and point out Utilities and City Power.

> The same guided workflow supports Sales, Inventory, and Expenses. It is a
> focused CSV prototype, not a general-purpose BI platform.

## Backup and recording

- If short on time, spend less time on the cleaning report and charts; keep
  the missing-column failure and one non-Sales workflow.
- If an upload looks wrong after switching types, reselect the dataset type
  and upload the file again. Do not select the file before switching.
- If making a recording, capture the app window and microphone with a screen
  recorder available on your computer. Rehearse once, then record in short
  segments or one take; check audio and legibility before sharing.
- Do not claim forecasting accuracy or a completed usability study. Forecasts
  are exploratory extrapolations, and a formal usability study is future work.

## Verification

The four input files and workflows above were exercised with Streamlit AppTest
on December 6, 2026 using the default cleaning choices. This was an automated
headless rehearsal, not a timed live recording or usability study.
