# Day 5 — Query Dependencies and Refresh Management

## Learning Objectives

By the end of the day, you should be able to:

- Explain how source, staging, transformation, and output queries depend on one another.
- Read a query dependency view and draw a simple dependency diagram.
- Choose appropriate load settings for final and intermediate queries.
- Refresh the workflow and validate its outputs and failure assumptions.

## Conceptual Understanding (2 hours)

Review the queries built throughout Week 11.

### 1. Query dependencies

- **Question:** What does a query dependency represent?
  - **Follow-up:** Which queries provide inputs to a final output query?
- **Question:** Why separate source/staging work from a final output?
  - **Follow-up:** How can a clear sequence make troubleshooting easier?
- **Question:** What does a reference to another query provide?
  - **Follow-up:** How can reusing a cleaned query avoid repeating logic?
- **Question:** How can a source change affect downstream queries?
  - **Follow-up:** What happens if a required column is renamed or removed?

### 2. Loading and refresh

- **Question:** Why might an intermediate query use connection-only rather than load to a worksheet?
  - **Follow-up:** Which query results should be visible to the workbook user?
- **Question:** What does Refresh All do?
  - **Follow-up:** What source paths, access, and file schemas must be available?
- **Question:** How can a learner test the refresh without risking original data?
  - **Follow-up:** Which controlled copy or test file can reveal whether the workflow adapts as expected?
- **Question:** What checks establish that refresh succeeded correctly?
  - **Follow-up:** How can row counts, totals, dates, and errors reveal a problem?

### 3. Troubleshooting and communication

- **Question:** How can the dependency view help locate a failure?
  - **Follow-up:** Which upstream query should be checked first?
- **Question:** What should refresh instructions include?
  - **Follow-up:** Who owns the source, where is it, and what should the user do if a refresh fails?

## Hands-On Practice (2 hours)

### Exercise: Map and refresh a multi-query workflow

1. Open the Query Dependencies view and identify source, intermediate, and final output queries.
2. Draw the dependencies with arrows from input to dependent query; label the purpose of each query.
3. Set intermediate queries to connection-only where appropriate and keep the required final output available to the user.
4. Refresh all queries from the controlled practice sources.
5. Validate the final table's expected columns, row count, date range, and key totals; check query errors.
6. In a separate test copy, make one controlled source change and refresh to identify which dependency fails or adapts.
7. Restore the test copy and write a short troubleshooting sequence starting at the earliest failing query.

### Expected Output

A query dependency diagram, appropriately loaded final output, successful refresh evidence, and concise refresh instructions.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] Which query is the first source in the dependency chain?
- [ ] What downstream result depends on the changed test source?
- [ ] Which checks provide evidence beyond a “refresh completed” message?
- [ ] What should a user do first if the refresh fails?

### Documentation Task

Complete the multi-source project notes with the dependency diagram, load choices, refresh steps, validation, and known failure conditions.

## Daily Checklist

**Conceptual Understanding**

- [ ] Explained query dependencies and the role of intermediate queries.
- [ ] Explained connection-only versus loaded outputs.
- [ ] Identified source and schema assumptions behind refresh.

**Hands-On Practice**

- [ ] Created a dependency diagram.
- [ ] Refreshed the complete workflow and checked the final output.
- [ ] Tested a controlled source change in a separate copy.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Wrote refresh and troubleshooting instructions.

## Reference Resources

- [Month 3 course outline](../../../course_plan.md)
- [Microsoft Learn: Power Query documentation](https://learn.microsoft.com/en-us/power-query/)
- In Microsoft's documentation, review query dependencies, query load settings, and refreshing queries in Excel.

## Next Steps

Week 12 combines requirements, source ingestion, transformation, loading, validation, and documentation into one low-code ETL project.
