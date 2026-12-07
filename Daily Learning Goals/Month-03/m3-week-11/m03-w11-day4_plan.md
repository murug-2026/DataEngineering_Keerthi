# Day 4 — Folder Imports, Parameters, and Reusable Queries

## Learning Objectives

By the end of the day, you should be able to:

- Import a consistent set of files from a controlled folder.
- Explain the assumptions behind combining files from a folder.
- Describe what a Power Query parameter is and modify a simple parameter in the interface.
- Reuse a query or parameter without duplicating transformation logic unnecessarily.

## Conceptual Understanding (2 hours)

Use only a dedicated practice folder containing copies of the monthly files.

### 1. Folder imports

- **Question:** What does importing from a folder enable?
  - **Follow-up:** How can a new matching file be included without manually importing each file?
- **Question:** What assumptions does Combine Files make about files in a folder?
  - **Follow-up:** What can happen if a temporary file, unrelated workbook, or different schema is included?
- **Question:** Why should the practice folder contain only intended inputs?
  - **Follow-up:** How can a documented naming pattern and file inventory reduce mistakes?
- **Question:** What should be checked when a new file arrives?
  - **Follow-up:** Which header, type, and row-count checks could catch an incompatible file?

### 2. Parameters and reuse

- **Question:** What is a parameter in Power Query?
  - **Follow-up:** How can a named value such as a folder path or reporting threshold be changed without editing every query?
- **Question:** What is the difference between a parameter and a column value?
  - **Follow-up:** Which one represents a reusable setting and which one belongs to each data record?
- **Question:** How can a query be reused by another query?
  - **Follow-up:** Why might referencing a prepared query be clearer than repeating the same cleanup steps?
- **Question:** What needs to be tested after a parameter changes?
  - **Follow-up:** How can you confirm that the new source or rule produced the expected result?

## Hands-On Practice (2 hours)

### Exercise: Reusable folder-based import

1. Create a dedicated practice folder containing copies of the compatible monthly sales files only; keep outputs and unrelated files elsewhere.
2. Use **Get Data > From Folder** and inspect the file list before combining.
3. Combine the files and review the generated sample-file and transformation queries.
4. Compare the combined output's row count, headers, types, and date range with the expected inputs.
5. Create or inspect a simple parameter through **Manage Parameters** (for example, a practice folder path or threshold, depending on Excel version and exercise setup).
6. Change the parameter only to another valid practice value; refresh and compare results.
7. Add one compatible test file to a copy of the input folder and confirm that refresh includes it; remove it from the test copy when finished.

### Expected Output

A folder-based query with a documented input pattern, one reusable setting, and a successful controlled refresh test.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] Which file in your folder should not have been combined?
- [ ] What schema assumption does the folder workflow make?
- [ ] What did the parameter control, and how did you validate its change?
- [ ] Why might a referenced query be easier to maintain?

### Documentation Task

Document the folder path/pattern, expected schema, parameter name and purpose, refresh behavior, and known limitations.

## Daily Checklist

**Conceptual Understanding**

- [ ] Explained folder-based import and its schema assumptions.
- [ ] Defined a parameter and distinguished it from row data.
- [ ] Explained the value of reusing a prepared query.

**Hands-On Practice**

- [ ] Imported files from a controlled folder.
- [ ] Inspected the generated queries and combined output.
- [ ] Changed a valid parameter or source setting and validated the refresh.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Documented the input pattern and reuse assumptions.

## Reference Resources

- [Month 3 course outline](../../../course_plan.md)
- [Microsoft Learn: Power Query documentation](https://learn.microsoft.com/en-us/power-query/)
- In Microsoft's documentation, review folder data sources, Combine Files, and Manage Parameters.

## Next Steps

Tomorrow, map how the queries depend on each other and test the refresh of the complete workflow.
