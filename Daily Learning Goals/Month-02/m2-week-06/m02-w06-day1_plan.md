# Day 1 — Aggregation and Summarisation

## Learning Objectives

By the end of the day, you should be able to:

- Explain the difference between transaction-level data and a summary.
- Choose a suitable measure for a simple business question.
- Use `SUM`, `AVERAGE`, `COUNT`, `COUNTA`, `MIN`, and `MAX` in Excel.
- Check that a formula uses the intended range and returns a plausible result.

## Conceptual Understanding (2 hours)

Use the questions below to guide your learning. For each main question, answer the follow-up in your own words and support it with a small example.

### 1. From transaction rows to useful summaries

- **Question:** What does one row in the sales table represent?
  - **Follow-up:** If each row is one order, what does the number of rows tell you? What would change if one order could occupy several rows?
- **Question:** What does it mean to aggregate data?
  - **Follow-up:** Why might a manager ask for total sales by region rather than every order?
- **Question:** What detail can be lost when data is summarized?
  - **Follow-up:** What should you retain in the workbook so another person can verify the summary?

### 2. Selecting the right measure

- **Question:** What business question is answered by total sales?
  - **Follow-up:** Could total sales alone tell you whether a typical order is large or small?
- **Question:** What does an average sales value describe?
  - **Follow-up:** How could one unusually large order change the average?
- **Question:** When are minimum and maximum useful?
  - **Follow-up:** Do they describe typical performance, or only the endpoints?
- **Question:** What is the difference between counting numeric cells and counting non-empty cells?
  - **Follow-up:** What would `COUNT` and `COUNTA` return if a range contains numbers, text, blanks, and zero?

### 3. Excel formula understanding

- **Question:** What are the arguments to `SUM` and `AVERAGE`?
  - **Follow-up:** How can you tell whether the selected range accidentally includes a heading or excludes the last row?
- **Question:** How does an Excel Table reference such as `SalesData[Sales]` differ from a fixed cell range?
  - **Follow-up:** What happens to a formula when rows are added to a Table?
- **Question:** How can the formula bar and Excel status bar help you check a result?
  - **Follow-up:** Why is a quick status-bar sum a useful check but not a substitute for documenting the formula?

## Hands-On Practice (2 hours)

Use the prepared, cleaned sales data selected for this week. Keep the source table unchanged. Confirm its grain before calling a row an order.

### Exercise 1: Create a summary sheet

1. Add a worksheet named `Summary`.
2. Create labels for total sales, average sales per row/order, count of records, highest sale, and lowest sale.
3. Calculate each measure with the appropriate function.
4. If the table is named `SalesData`, use formula patterns such as:

   ```excel
   =SUM(SalesData[Sales])
   =AVERAGE(SalesData[Sales])
   =COUNTA(SalesData[Order ID])
   =MAX(SalesData[Sales])
   =MIN(SalesData[Sales])
   ```

5. Add a note stating whether the count represents orders or sales rows, based on the table grain.

### Exercise 2: Validate and explain

1. Compare the count with the number of data rows.
2. Select the sales values and compare the status-bar sum with the formula result.
3. Check that the minimum is not greater than the maximum and that the average falls within the observed range.
4. Write one sentence explaining what the total tells a business reader and one limitation of that total.

### Expected Output

A `Summary` sheet with five labelled measures, a count definition, and two brief notes explaining the result and its limitation.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] Which measure best answered the business question you were given? Why?
- [ ] What would make the average misleading for this dataset?
- [ ] How did you verify that the formula range was correct?
- [ ] What is the difference between counting orders and counting rows?

### Documentation Task

Write 150–250 words explaining the dataset's row meaning, the measures you calculated, one validation check, and one limitation a manager should know.

## Daily Checklist

**Conceptual Understanding**

- [ ] Explained aggregation and the difference between detail and summary.
- [ ] Matched `SUM`, `AVERAGE`, `COUNT`/`COUNTA`, `MIN`, and `MAX` to suitable questions.
- [ ] Explained how the data's row meaning affects a count.

**Hands-On Practice**

- [ ] Created a separate summary sheet without changing the source table.
- [ ] Calculated and labelled all five measures.
- [ ] Checked the row count, formula range, and at least one result independently.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Wrote a short explanation and stated one limitation.

## Reference Resources

- [Microsoft Support: Excel functions by category](https://support.microsoft.com/en-us/office/excel-functions-by-category-5f91f4e9-7b42-46d2-9bd1-63f26a86c0eb)
- [Microsoft Support: Using structured references with Excel tables](https://support.microsoft.com/en-us/office/using-structured-references-with-excel-tables-f5ed2452-2337-4f71-bed3-c8ae6d2b276e)
- Excel Help: search for `SUM`, `AVERAGE`, `COUNT`, `COUNTA`, `MIN`, and `MAX`.

## Next Steps

Tomorrow, use criteria to answer questions such as “How much did each region sell?” and “Did the region meet its supplied target?”
