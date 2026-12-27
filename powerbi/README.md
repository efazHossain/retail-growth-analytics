# Retail sales and margins

Open Retail.pbip in a current Power BI Desktop with project files and enhanced report format enabled. Keep both sibling directories beside the project file. Select Refresh. When prompted for raw.githubusercontent.com, use Anonymous for these public CSV files. No database or local path setting is needed. Save a copy as PBIX after refresh if preferred.

The model reads an immutable snapshot of the repository's simulated data from January 2024 through June 2025. Orders is the fact table. Customers and Categories filter it through single-direction relationships. Order month uses YYYY-MM labels. Select channel and customer segment to filter the cards and charts. The regional table reports each region's weighted margin minus the all-region margin in percentage points, retaining other filters.

## Reconciliation

Clear filters. Expect 13,526 orders, $4,992,744.96 in sales, $1,618,850.89 gross profit and 32.42% margin. Midwest has 3,548 orders and 32.21% margin. Run reconcile.sql against the three CSV tables for regional checks. Customer segment is from the customer dimension, not a historical segment at order time.

Source project only. Report definitions and source totals are checked separately. A Power BI Desktop refresh and visual inspection are still needed.
