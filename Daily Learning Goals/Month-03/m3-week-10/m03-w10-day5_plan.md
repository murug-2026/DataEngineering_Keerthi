# Day 5 — Applied Steps and a Reusable Workflow

## Learning Objectives

By the end of the day, you should be able to:

- Explain how Applied Steps record the transformation sequence.
- Rename, inspect, reorder where appropriate, and remove an unnecessary step.
- Explain at a high level that Power Query generates M expressions for steps.
- Refresh the query and verify the loaded result against the source.

## Conceptual Understanding (2 hours)

Review the query built over Days 1–4.

### 1. Applied Steps

- **Question:** What does an Applied Step represent?
  - **Follow-up:** How does selecting a step show the result at that point in the query?
- **Question:** Why does step order matter?
  - **Follow-up:** What could happen if a column is renamed before a later step that refers to its old name?
- **Question:** Why give steps clear names?
  - **Follow-up:** How could a teammate understand the purpose of “Filtered Rows” more quickly if it had a specific description?
- **Question:** When is it safe to remove or reorder a step?
  - **Follow-up:** What later steps or results must be checked after changing the sequence?

### 2. Repeatability and refresh

- **Question:** What does refreshing a query do?
  - **Follow-up:** What source and environment assumptions must still be true?
- **Question:** How can a refresh reveal a fragile transformation?
  - **Follow-up:** What if a new file contains an unexpected value or missing column?
- **Question:** What is M in Power Query?
  - **Follow-up:** How does the generated expression relate to the visible Applied Steps? This week, focus on recognition rather than writing M code.

### 3. Reviewable workflow

- **Question:** What makes a query maintainable for another learner?
  - **Follow-up:** Which source notes, step names, validation checks, and known limitations should be recorded?
- **Question:** How can you tell the final output still meets the task?
  - **Follow-up:** Which row counts, column names, data types, or totals can be checked?

## Hands-On Practice (2 hours)

### Exercise: Review and refresh the week's query

1. Inspect the Applied Steps from source selection through the final transformation.
2. Rename generic steps with concise, meaningful names where the interface permits.
3. Select earlier steps and explain how the data changes at each stage.
4. Remove one genuinely unnecessary step only if it is safe; inspect all later steps and the final output.
5. Refresh the query from the unchanged source and verify the expected columns, data types, row count, and a relevant total.
6. In a separate copy of the source, make one controlled, valid data addition and refresh to confirm that the query processes it as expected. Keep the original unchanged.
7. Document any assumption or failure condition discovered.

### Expected Output

A named, refreshable query with understandable steps, a validation record, and a short note describing its M-generated-step relationship.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] Which step depends most strongly on the source structure?
- [ ] What check gave you confidence in the refreshed result?
- [ ] What changed when you selected an earlier Applied Step?
- [ ] What does M represent, and what are you not expected to code this week?

### Documentation Task

Finish the query documentation with source, output, step sequence, refresh test, validation results, and known limitations.

## Daily Checklist

**Conceptual Understanding**

- [ ] Explained Applied Steps and why order matters.
- [ ] Explained refresh and repeatability assumptions.
- [ ] Described M as the language behind Power Query steps without claiming to have programmed it.

**Hands-On Practice**

- [ ] Reviewed and named the query steps.
- [ ] Refreshed and validated the loaded result.
- [ ] Tested a controlled source addition in a copy.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Completed the query documentation.

## Reference Resources

- [Month 3 course outline](../../../course_plan.md)
- [Microsoft Learn: Power Query documentation](https://learn.microsoft.com/en-us/power-query/)
- In Microsoft's documentation, review the overview of Power Query and the Applied Steps / refresh experience for your Excel version.

## Next Steps

Week 11 builds on these fundamentals with Merge, Append, Group By, conditional columns, folder imports, parameters, and query dependencies.
