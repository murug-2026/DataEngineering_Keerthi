# Day 2 — Append Queries and Combining Tables

## Learning Objectives

By the end of the day, you should be able to:

- Explain how Append Queries stacks rows from two or more tables.
- Distinguish Append from Merge using the intended shape of the result.
- Recognize how column names and schema differences affect an append.
- Validate source and output row counts and investigate missing values.

## Conceptual Understanding (2 hours)

Use two or three monthly sales tables with similar fields.

### 1. Append purpose

- **Question:** What does Append Queries do?
  - **Follow-up:** How is stacking January and February sales rows different from adding customer attributes to each order?
- **Question:** What is the difference between Append and Merge?
  - **Follow-up:** Which operation adds rows and which matches columns from related tables?
- **Question:** When should tables be appended?
  - **Follow-up:** What business meaning and row grain should be consistent across the sources?

### 2. Schema alignment

- **Question:** How does Power Query match columns during an append?
  - **Follow-up:** Why should field names and types be consistent across months?
- **Question:** What happens if one table has a missing or extra column?
  - **Follow-up:** Why might nulls appear or a new column be introduced?
- **Question:** How can inconsistent field names create misleading output?
  - **Follow-up:** How would you identify that `OrderDate` and `Order Date` represent the same field?

### 3. Validation

- **Question:** What row-count check should follow an append?
  - **Follow-up:** How can the expected total be calculated from input counts?
- **Question:** Why should source-period labels be retained where needed?
  - **Follow-up:** How could a month/source column help trace an unexpected record?
- **Question:** What is evidence that the appended table is fit for use?
  - **Follow-up:** Which fields, types, dates, and totals should be sampled?

## Hands-On Practice (2 hours)

### Exercise: Combine monthly sales tables

1. Inspect two monthly practice tables and record their row counts, headers, data types, and date coverage.
2. Normalize only clearly equivalent column names and types, recording each change.
3. Use **Append Queries as New** to stack the monthly data.
4. If a third month has an intentionally different schema, note the effect before deciding whether it belongs in this append.
5. Verify the total row count equals the sum of input row counts, accounting for any explicitly filtered rows.
6. Check date coverage, unexpected nulls, category values, and representative records from each month.
7. Compare a basic total from the combined table with the sum of the monthly totals.

### Expected Output

A combined monthly table, a source/schema comparison, and row-count and total validation.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] What was the clearest difference between Append and Merge?
- [ ] Did schema differences cause nulls or extra columns?
- [ ] Did the expected row count match the output?
- [ ] What should be standardized before adding next month's file?

### Documentation Task

Record source tables, field-name changes, append method, row-count check, total check, and schema exceptions.

## Daily Checklist

**Conceptual Understanding**

- [ ] Explained when to append tables.
- [ ] Distinguished Append from Merge.
- [ ] Explained the effects of mismatched column names or types.

**Hands-On Practice**

- [ ] Appended monthly tables into a new query.
- [ ] Compared schemas and date coverage.
- [ ] Validated row counts and a relevant total.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Documented schema differences and checks.

## Reference Resources

- [Month 3 course outline](../../../course_plan.md)
- [Microsoft Learn: Power Query documentation](https://learn.microsoft.com/en-us/power-query/)
- In Microsoft's documentation, review Append Queries and the option for appending two or more tables.

## Next Steps

Tomorrow, use Group By to summarize records and conditional columns to classify them using explicit rules.
