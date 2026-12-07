# Day 1 — PivotTable Fundamentals

## Learning Objectives

By the end of the day, you should be able to:

- Explain what a PivotTable is useful for and when it complements formulas.
- Identify the Rows, Columns, Values, and Filters areas.
- Prepare a source table that Excel can summarize reliably.
- Build and verify basic regional, product, and customer summaries.

## Conceptual Understanding (2 hours)

Answer each main question and follow-up in your own words. Use the Week 6 workbook as your example.

### 1. Why use a PivotTable?

- **Question:** What analysis problem does a PivotTable solve?
  - **Follow-up:** How is it different from manually writing a separate formula for each region or product?
- **Question:** When might a formula-based summary still be preferable?
  - **Follow-up:** Which approach would be easier to audit for a small, fixed KPI sheet? Which is easier to rearrange for exploration?
- **Question:** What does “pivot” mean in the context of a report?
  - **Follow-up:** How can moving a field change the question answered without changing the source records?

### 2. Source data requirements

- **Question:** What makes a source table PivotTable-ready?
  - **Follow-up:** Why should each column have one unique header and each row represent one record?
- **Question:** Why can blank rows, blank headers, merged cells, or subtotals inside the source cause problems?
  - **Follow-up:** Which issues should be fixed in the source before creating a PivotTable?
- **Question:** Why should the source be formatted as an Excel Table?
  - **Follow-up:** What should you do when new rows are added after a PivotTable has been created?

### 3. PivotTable field areas

- **Question:** What does each area do?
  - **Rows:** Which categories should appear down the report?
  - **Columns:** When would a second category across the report help?
  - **Values:** Which numeric measure should Excel calculate?
  - **Filters:** Which field should allow the whole report to be limited?
  - **Follow-up:** How would you arrange these fields to answer “Which region had the most sales by product?”
- **Question:** Is `Region` usually a dimension or a measure? Is `Sales` usually a dimension or a measure?
  - **Follow-up:** What happens if a text field is placed in Values or a numeric field is placed in Rows?

## Hands-On Practice (2 hours)

### Exercise 1: Prepare the source

1. Open the cleaned Week 6 workbook and confirm that the source is an Excel Table named `SalesData`.
2. Check for one header row, unique non-blank headings, no merged cells, no blank separator rows, and one row per order.
3. Keep the raw data unchanged; make a copy before making any necessary source corrections.

### Exercise 2: Create and arrange PivotTables

1. Select a cell in `SalesData`, choose **Insert > PivotTable**, confirm the table/range, and place the PivotTable on a new worksheet named `Pivot Analysis`.
2. Place `Region` in Rows and `Sales` in Values to show total sales by region.
3. Create separate PivotTables for sales by product and sales by customer.
4. Create an order-count summary by region using `Order ID` in Values. Confirm that Excel displays a count, not a sum.
5. Move a field between Rows and Columns and describe how the report changes. Use the PivotTable Fields pane to add, remove, and rearrange fields.

### Exercise 3: Verify

1. Compare the regional sales total with the Week 6 formula result.
2. Confirm that the grand total agrees with the source table's sales total.
3. Record the field placement and Value Field Settings used for each summary.

### Expected Output

A `Pivot Analysis` worksheet with basic regional, product, customer, and order-count summaries, plus a short comparison with Week 6.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] What question does each PivotTable answer?
- [ ] Which field placement most changed the report, and why?
- [ ] What source-data issue would prevent a reliable PivotTable?
- [ ] How did the Week 6 formula result help you verify the PivotTable?

### Documentation Task

Write a short note describing one PivotTable's question, field layout, value calculation, and validation check.

## Daily Checklist

**Conceptual Understanding**

- [ ] Explained what a PivotTable does and one case where formulas may be better.
- [ ] Explained Rows, Columns, Values, and Filters.
- [ ] Listed the source-table requirements and why they matter.

**Hands-On Practice**

- [ ] Created PivotTables for regional, product, and customer sales.
- [ ] Created a regional order-count summary.
- [ ] Checked a PivotTable result against Week 6 or the source data.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Documented one report's field layout and verification.

## Reference Resources

- [Microsoft Support: Create a PivotTable to analyze worksheet data](https://support.microsoft.com/en-us/office/create-a-pivottable-to-analyze-worksheet-data-a9a84538-bfe9-40a9-a8e9-f99134456576)
- [Microsoft Support: Excel help and learning](https://support.microsoft.com/en-us/excel)
- Search Microsoft Excel Help for `Change the source data for a PivotTable` and `Refresh PivotTable data`.

## Next Steps

Tomorrow, adjust value calculations and group, sort, and filter PivotTable results to answer more specific questions.
