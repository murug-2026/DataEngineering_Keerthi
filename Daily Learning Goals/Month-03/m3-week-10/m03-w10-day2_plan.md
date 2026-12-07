# Day 2 — Data Types, Filters, and Column Operations

## Learning Objectives

By the end of the day, you should be able to:

- Explain why data types matter to sorting, filtering, and calculations.
- Inspect and correct common text, whole number, decimal, date, and logical types.
- Apply basic row filters and column operations.
- Verify that transformations preserve the records needed for the task.

## Conceptual Understanding (2 hours)

Use the imported practice query from Day 1.

### 1. Types and interpretation

- **Question:** What does a data type tell Power Query about a column?
  - **Follow-up:** Why might `00125` need to remain text rather than become the number `125`?
- **Question:** How can a date stored as text affect analysis?
  - **Follow-up:** What symptoms might appear when sorting or filtering it?
- **Question:** What is the difference between whole number, decimal number, text, date, and true/false?
  - **Follow-up:** Which type is appropriate for order quantity, sales amount, order date, and a yes/no flag?
- **Question:** What can go wrong when a type is inferred incorrectly?
  - **Follow-up:** How would you spot errors or unexpected nulls after a type change?

### 2. Filters and column operations

- **Question:** What is the difference between filtering rows and removing a column?
  - **Follow-up:** Which operation reduces records, and which removes a field from the result?
- **Question:** When would you keep only selected columns?
  - **Follow-up:** What should be confirmed before removing an apparently unused field?
- **Question:** Why might a filter use a business rule rather than a convenient sample value?
  - **Follow-up:** How would you document a filter such as excluding cancelled orders?
- **Question:** What do rename, reorder, and remove columns change?
  - **Follow-up:** How can consistent, descriptive names help downstream consumers?

## Hands-On Practice (2 hours)

### Exercise: Type and shape a dataset

1. Review the field names and values before changing the query.
2. Assign appropriate types to the date, quantity, amount, identifier, and category columns.
3. Filter to a stated business period or status; record the reason and rule.
4. Rename unclear columns and reorder them to make the output easier to inspect.
5. Remove one field only if the exercise requirements show that it is not needed.
6. Inspect errors, nulls, row counts, and representative values after each change.
7. Compare a filtered count or total with the source where a valid comparison is possible.

### Expected Output

A query with correctly typed, clearly named columns and a documented row filter.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] Which column's inferred type needed correction?
- [ ] What evidence supported your filter rule?
- [ ] Did any type conversion create errors or nulls?
- [ ] Which removed or renamed field could affect a later user?

### Documentation Task

Create a transformation log with the column, operation, reason, and validation performed.

## Daily Checklist

**Conceptual Understanding**

- [ ] Explained how data types affect interpretation and operations.
- [ ] Distinguished row filters from column operations.
- [ ] Explained why a business reason is needed for a filter or removal.

**Hands-On Practice**

- [ ] Set and checked appropriate types.
- [ ] Applied a justified filter and basic column operations.
- [ ] Inspected errors, nulls, values, and row counts.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Recorded operations and validation in a transformation log.

## Reference Resources

- [Month 3 course outline](../../../course_plan.md)
- [Microsoft Learn: Power Query documentation](https://learn.microsoft.com/en-us/power-query/)
- In Microsoft's Power Query documentation, review the introductory material on data types, filtering rows, and managing columns.

## Next Steps

Tomorrow, work carefully with duplicates, nulls, blanks, and replacement values.
