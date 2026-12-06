# Day 1 — Power Query Editor and Importing Data

## Learning Objectives

By the end of the day, you should be able to:

- Explain what Power Query does in an Excel data workflow.
- Import a CSV or Excel table into the Power Query Editor.
- Recognize the query preview, Queries pane, formula bar, and Applied Steps pane.
- Distinguish the source file, query, and loaded result.

## Conceptual Understanding (2 hours)

Answer the main questions and follow-ups while viewing a practice workbook.

### 1. Purpose and workflow

- **Question:** What problem does Power Query solve?
  - **Follow-up:** How is a repeatable query different from manually cleaning a new copy of a file each week?
- **Question:** What are the broad stages of the Power Query workflow?
  - **Follow-up:** Where do Connect, Transform, and Load appear in the Excel experience?
- **Question:** Does Power Query alter the original source file?
  - **Follow-up:** Why should the source remain unchanged while you test transformations?

### 2. Editor and data preview

- **Question:** What does the Power Query Editor preview show?
  - **Follow-up:** Why should you confirm column names and sample values before transforming?
- **Question:** What are the Queries pane and Applied Steps pane for?
  - **Follow-up:** How can selecting an earlier step help you understand a result?
- **Question:** What is the difference between a query and a worksheet table?
  - **Follow-up:** Why might a query exist without being loaded as a worksheet table?

### 3. Import choices

- **Question:** How does importing a CSV compare with importing an Excel workbook?
  - **Follow-up:** What should you check when a workbook contains multiple sheets or tables?
- **Question:** What does Close & Load do at a basic level?
  - **Follow-up:** Where should a small practice result be loaded so it can be inspected?
- **Question:** Why should source location and file ownership be documented?
  - **Follow-up:** What might break if a file is moved or renamed?

## Hands-On Practice (2 hours)

### Exercise: Import a practice source

1. Make a working copy of a supplied CSV or Excel file; do not overwrite the source.
2. In Excel, use **Data > Get Data** (or the equivalent available in your Excel version) to open the source in Power Query Editor.
3. Identify the Queries pane, preview, formula bar, and Applied Steps pane.
4. Inspect the headers and several representative rows. Record the source file, sheet/table if applicable, and any issues you notice.
5. Rename the query with a clear business name, then use **Close & Load** to create a worksheet table.
6. Compare the loaded table with the source and verify that the expected columns and records are present.

### Expected Output

A working workbook containing one named query, its loaded result, and a brief source note.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] What is the difference between the source and the loaded output?
- [ ] Which Editor area helped you understand the sequence of work?
- [ ] What did you check before loading the result?
- [ ] What could prevent the query from finding its source next time?

### Documentation Task

Write a short import note with the source path, source type, query name, load destination, and any assumptions.

## Daily Checklist

**Conceptual Understanding**

- [ ] Explained Power Query's purpose in a repeatable workflow.
- [ ] Identified the Editor's key areas.
- [ ] Distinguished source file, query, and loaded result.

**Hands-On Practice**

- [ ] Imported a copy of a CSV or Excel source.
- [ ] Renamed the query and loaded its result.
- [ ] Checked columns and records against the source.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Recorded source and load details.

## Reference Resources

- [Month 3 course outline](../../../course_plan.md)
- [Microsoft Learn: Power Query documentation](https://learn.microsoft.com/en-us/power-query/)
- Use the supplied Week 10 example file and the Excel version available in your learning environment; menu names may vary slightly.

## Next Steps

Tomorrow, inspect column data types and make safe, explainable changes to columns and filters.
