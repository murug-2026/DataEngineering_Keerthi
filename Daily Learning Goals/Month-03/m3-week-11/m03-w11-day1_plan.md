# Day 1 — Merge Queries and Dataset Relationships

## Learning Objectives

By the end of the day, you should be able to:

- Explain how Merge Queries matches rows from two tables using key columns.
- Select an appropriate join kind for a stated question.
- Recognize risks caused by unmatched, duplicate, or incompatible keys.
- Validate the result and explain how Merge Queries differs from Merge Columns.

## Conceptual Understanding (2 hours)

Use a small customer table and an order or transaction table.

### 1. Keys and matching

- **Question:** What is a join key?
  - **Follow-up:** Which field could connect an order to a customer, and what makes it suitable?
- **Question:** Why must key columns have compatible types and values?
  - **Follow-up:** How can extra spaces, different capitalization, or text-versus-number types prevent matches?
- **Question:** What does one-to-many mean in a customer-to-orders relationship?
  - **Follow-up:** How might the number of rows change when a customer has several orders?
- **Question:** What happens if a key is duplicated in the lookup table?
  - **Follow-up:** Why can the merged result contain more rows than expected?

### 2. Join kinds

- **Question:** What rows does a Left Outer join retain?
  - **Follow-up:** When is it useful to keep every order even when a customer record is missing?
- **Question:** How does an Inner join differ from a Left Outer join?
  - **Follow-up:** Which records may be excluded by an Inner join?
- **Question:** At a high level, what do Right Outer and Full Outer joins retain?
  - **Follow-up:** When could unmatched records on either side need investigation?
- **Question:** How do you choose a join kind from a business question?
  - **Follow-up:** Which table's rows must remain in the output?

### 3. Expanding and validating

- **Question:** What does expanding a merged table column do?
  - **Follow-up:** Why should you choose only the needed fields and avoid duplicate or confusing names?
- **Question:** How can you check whether the merge worked?
  - **Follow-up:** Which row count, match count, nulls, and sample keys should be inspected?
- **Question:** How is Merge Queries different from Merge Columns?
  - **Follow-up:** Which combines related records, and which joins text values within one row?

## Hands-On Practice (2 hours)

### Exercise: Add customer attributes to transactions

1. Inspect both practice tables and note each table's row grain, key field, key type, and row count.
2. Check for blank or duplicate customer keys and sample the order/customer identifiers for consistent formatting.
3. Use **Merge Queries** to match the transaction table to the customer table using the agreed customer key.
4. Choose a join kind based on whether all transactions must remain; explain the choice.
5. Expand only the requested customer attributes.
6. Compare the output row count with the transaction input, inspect unmatched keys, and test several known customer/order pairs.
7. If the count unexpectedly increases, investigate duplicate lookup keys before accepting the result.

### Expected Output

A merged query with the intended transaction grain preserved, plus key checks and documented unmatched records.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] Which table's records did your join kind preserve?
- [ ] Were there unmatched keys, and what might explain them?
- [ ] Did the output row count change? Was that expected?
- [ ] What would make the merge unsafe to use?

### Documentation Task

Document both source tables, join key, join kind, expanded columns, expected grain, row-count check, and exceptions.

## Daily Checklist

**Conceptual Understanding**

- [ ] Explained keys and relationship cardinality.
- [ ] Distinguished common join kinds using the table to preserve.
- [ ] Distinguished Merge Queries from Merge Columns.

**Hands-On Practice**

- [ ] Inspected and matched the source key fields.
- [ ] Merged the tables and expanded only required fields.
- [ ] Checked output rows, unmatched keys, and duplicate-key risk.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Documented the join rule and validation.

## Reference Resources

- [Month 3 course outline](../../../course_plan.md)
- [Microsoft Learn: Power Query documentation](https://learn.microsoft.com/en-us/power-query/)
- In Microsoft's documentation, review the Merge Queries and join-kind guidance; verify the equivalent steps in your Excel version.

## Next Steps

Tomorrow, append rows from compatible tables and compare that operation with today's merge.
