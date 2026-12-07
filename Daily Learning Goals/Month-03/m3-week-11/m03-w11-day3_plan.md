# Day 3 — Group By and Conditional Columns

## Learning Objectives

By the end of the day, you should be able to:

- Explain how Group By changes the grain of a table.
- Create basic grouped aggregations such as sum, count, average, minimum, or maximum.
- Add a conditional column from a clear if/then business rule.
- Validate grouped totals and check category boundaries.

## Conceptual Understanding (2 hours)

Use the combined sales table from Day 2.

### 1. Grouping and grain

- **Question:** What does Group By do to rows?
  - **Follow-up:** How would grouping order lines by region change the table's grain?
- **Question:** What is the difference between grouping by one field and several fields?
  - **Follow-up:** How would adding product category change the number of output groups?
- **Question:** Which aggregations can summarize numeric or categorical data?
  - **Follow-up:** When is sum, average, count rows, or distinct count appropriate?
- **Question:** Why must the requested output grain be clear before grouping?
  - **Follow-up:** What detail is lost when many detail rows become one summary row?

### 2. Conditional columns

- **Question:** What is a conditional column?
  - **Follow-up:** How can an if/then/else rule classify sales as Low, Medium, or High?
- **Question:** Why should rule boundaries be explicit and mutually understandable?
  - **Follow-up:** What result should exactly-at-threshold values receive?
- **Question:** What happens when no condition matches?
  - **Follow-up:** Why should the default result be deliberate rather than an unexplained blank?

### 3. Validation and business meaning

- **Question:** How can a grouped result be checked against its detail table?
  - **Follow-up:** What should the sum of regional sales equal?
- **Question:** Why should the aggregation match the question being answered?
  - **Follow-up:** Would average order value be calculated correctly by averaging line-item sales?
- **Question:** How should derived categories be documented?
  - **Follow-up:** Which rule version and business assumption should a user know?

## Hands-On Practice (2 hours)

### Exercise: Summarize and classify sales

1. State the detail-table grain and the summary question, such as total sales by region and month.
2. Use **Group By** to create the requested summary; select the appropriate grouping fields and aggregation.
3. Create a second small summary using a different aggregation, such as row count by category.
4. Add a conditional column using a supplied threshold or clearly labelled practice rule. Include an explicit default category.
5. Check boundary values and inspect records with null, zero, or negative amounts before classifying them.
6. Compare the grouped sales sum with the total from the detail table and investigate any difference.

### Expected Output

One validated grouped summary and one conditional classification, with the grain, rule, and checks documented.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] How did the table grain change after Group By?
- [ ] Which aggregation best answered your stated question?
- [ ] What happens at the conditional-rule boundary?
- [ ] Did the grouped total reconcile to the detail total?

### Documentation Task

Write the grouping fields, aggregation, output grain, conditional rule, default result, and validation evidence.

## Daily Checklist

**Conceptual Understanding**

- [ ] Explained Group By and output grain.
- [ ] Distinguished appropriate aggregation choices.
- [ ] Explained conditional rules and boundary/default behavior.

**Hands-On Practice**

- [ ] Created grouped summaries and a conditional column.
- [ ] Inspected thresholds and special values.
- [ ] Reconciled a summary total to the detail table.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Documented the aggregation and classification rules.

## Reference Resources

- [Month 3 course outline](../../../course_plan.md)
- [Microsoft Learn: Power Query documentation](https://learn.microsoft.com/en-us/power-query/)
- In Microsoft's documentation, review Group By and Add a Conditional Column.

## Next Steps

Tomorrow, use a controlled folder import and parameter to make a source location or rule easier to reuse.
