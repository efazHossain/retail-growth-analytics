# Retail analytics in Power BI

[Download the four-page project](https://github.com/efazHossain/retail-growth-analytics/raw/refs/heads/main/powerbi/Retail_Analytics_4_Pages.zip) · [Browse the source](four-page/) · [Read the metric definitions](four-page/Start_Here.txt)

Extract the ZIP into a new folder, open **Retail.pbip** in Power BI Desktop and select **Home → Refresh**. Keep the report and semantic model folders beside the project file. The model contains an offline snapshot of simulated orders from January 2024 through June 2025. Refresh reads the embedded data without credentials.

The first three pages have independent filters. The fourth shows company-wide forecasts and alerts. The images below come from Power BI Desktop’s PDF export. Open the project for interactive filtering and the full scrollable alert table.

### 1. Executive overview

Compare $4.99M in sales and 32.42% gross margin across 13,526 simulated orders. The strips show the latest month against the previous month.

![Power BI Executive overview](screenshots/executive-overview.png)

### 2. Customer analytics

Of 9,261 customer-months with follow-up data, 4,432 included a purchase the following month (47.86%). June 2025 is excluded from the denominator.

![Power BI Customer analytics](screenshots/customer-analytics.png)

### 3. Product and regional performance

Compare category margins, discounts and fulfillment times. The regional chart puts sales and gross profit side by side.

![Power BI Product and regional performance](screenshots/product-regional-performance.png)

### 4. Forecasting and anomalies

The rolling forecast had 10.65% mean absolute percentage error over 12 backtest months. The alert table flags 11 deviations from six-month baselines.

![Power BI Forecasting and anomalies](screenshots/forecasting-anomalies.png)

## Original single-page project

The files directly in this folder are the earlier web-connected version. Use the four-page download above for the offline report.

Open Retail.pbip in a current Power BI Desktop with project files and enhanced report format enabled. Keep both sibling directories beside the project file. Select Refresh. When prompted for raw.githubusercontent.com, use Anonymous for these public CSV files. No database or local path setting is needed. Save a copy as PBIX after refresh if preferred.

The model reads an immutable snapshot of the repository's simulated data from January 2024 through June 2025. Orders is the fact table. Customers and Categories filter it through single-direction relationships. Order month uses YYYY-MM labels. Select channel and customer segment to filter the cards and charts. The regional table reports each region's weighted margin minus the all-region margin in percentage points, retaining other filters.

## Reconciliation

Clear filters. Expect 13,526 orders, $4,992,744.96 in sales, $1,618,850.89 gross profit and 32.42% margin. Midwest has 3,548 orders and 32.21% margin. Run reconcile.sql against the three CSV tables for regional checks. Customer segment is from the customer dimension, not a historical segment at order time.

Source project only. Report definitions and source totals are checked separately. A Power BI Desktop refresh and visual inspection are still needed.
