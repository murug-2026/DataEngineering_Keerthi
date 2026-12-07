# Day 4 — Date-Based Monthly and Quarterly Analysis

## Learning Objectives

By the end of the day, you should be able to:

- Explain why time periods and their boundaries must be defined before comparing results.
- Summarize sales by month and calendar quarter with `SUMIFS`.
- Check whether Excel is treating the source values as dates.
- Describe a period change accurately without implying an unsupported cause.

## Conceptual Understanding (2 hours)

Answer each main question and follow-up in your own words. Use a month or quarter from your workbook as an example.

### 1. Business questions about time

- **Question:** Why do businesses review sales by month or quarter instead of only using an all-time total?
  - **Follow-up:** What changes or patterns might an all-time total hide?
- **Question:** What months belong to a calendar quarter?
  - **Follow-up:** Which quarter contains a date in February? Which contains a date in August?
- **Question:** What must be true before comparing two months?
  - **Follow-up:** Are both periods complete, measured the same way, and represented in the dataset?
- **Question:** Does a higher total prove that a business decision caused sales to increase?
  - **Follow-up:** What other factors or data would you need before explaining the reason?

### 2. Excel dates and period boundaries

- **Question:** How can you tell whether a cell contains a usable Excel date or text that only looks like a date?
  - **Follow-up:** What can happen when a date criterion is applied to text values?
- **Question:** Why use a period start and the next period's start as boundaries?
  - **Follow-up:** Why should the next period's start be excluded from the current period?
- **Question:** How does `SUMIFS` apply two date conditions to the same date range?
  - **Follow-up:** What does `">="&A2` mean when A2 contains the period start?
- **Question:** Why is a month-over-month percentage not meaningful when the previous period is zero or incomplete?
  - **Follow-up:** What should you report instead?

## Hands-On Practice (2 hours)

### Exercise 1: Build the monthly summary

1. Confirm that the `Order Date` column contains dates and that the selected dataset covers multiple months. If not, use a prepared dataset that does.
2. Create a `Time Analysis` sheet with one row per month.
3. Enter each month start date and the following month's start date in separate columns.
4. Calculate each month's sales with `SUMIFS`. If `A2` is the period start and `B2` is the next period start, use:

   ```excel
   =SUMIFS(SalesData[Sales],SalesData[Order Date],">="&A2,SalesData[Order Date],"<"&B2)
   ```

5. Check one month's total by filtering the source table to the same date range.

### Exercise 2: Build a quarterly summary

1. Add one row for each calendar quarter present in the dataset.
2. Enter each quarter's first date and the first date of the following quarter.
3. Reuse the same `SUMIFS` pattern with the quarter boundaries.
4. If two complete adjacent periods are available, calculate the absolute change and, when the earlier value is greater than zero, the percentage change.
5. Label the period and units clearly; add a note if the dataset contains partial periods.

For percentage change, use `(current period - previous period) / previous period`, then format the result as a percentage. Do not calculate it when the previous-period value is zero.

### Expected Output

A monthly and quarterly summary with clear start dates, next-period boundaries, one verified total, and any comparison labelled with its coverage.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] Why does the formula include the period start and exclude the next period's start?
- [ ] How did you check that the dates were usable Excel dates?
- [ ] Which periods are complete in your dataset?
- [ ] What does a period change show, and what does it not explain?

### Documentation Task

Document your period definitions, one checked formula, the comparison you made, and any limitation caused by partial or missing periods.

## Daily Checklist

**Conceptual Understanding**

- [ ] Defined calendar months and quarters correctly.
- [ ] Explained why complete periods should be compared.
- [ ] Explained the inclusive start and exclusive next-period boundary.

**Hands-On Practice**

- [ ] Created monthly and quarterly sales totals with `SUMIFS`.
- [ ] Checked at least one result against the source data.
- [ ] Labelled incomplete periods and handled zero comparison bases.

**Reflection and Documentation**

- [ ] Recorded what the comparison shows and what it cannot explain.
- [ ] Documented any limitation in the dataset.

## Reference Resources

- [Microsoft Support: SUMIFS function](https://support.microsoft.com/en-us/office/sumifs-function-c9e748f5-7ea7-455d-9406-611cebce642b)
- [Microsoft Support: Excel functions by category](https://support.microsoft.com/en-us/office/excel-functions-by-category-5f91f4e9-7b42-46d2-9bd1-63f26a86c0eb)
- Excel Help: search for `Format a date the way you want` and `SUMIFS date range criteria`.

## Next Steps

Tomorrow, combine the checked summaries into a compact KPI calculation sheet and a clear business performance report.
