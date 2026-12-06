# Day 4 — Loading and Output Management

## Learning Objectives

- Choose a clear destination for a final Power Query output in Excel.
- Distinguish loaded output tables from intermediate queries.
- Apply clear names and basic organization to the workbook.
- Verify that the output schema and content meet documented requirements.

## Conceptual Understanding (2 hours)

Use the validated query and output specification from Day 3.

### 1. Loading the result

- **Question:** What does loading mean in this Excel project?
  - **Follow-up:** Where should a user find the final prepared dataset?
- **Question:** Why might intermediate queries remain connection-only?
  - **Follow-up:** How can limiting visible tables make the workbook easier to use?
- **Question:** What factors affect the load destination?
  - **Follow-up:** Should the result appear in a new worksheet, an existing worksheet, or only as a connection?
- **Question:** What output naming makes a workbook understandable?
  - **Follow-up:** How should query, worksheet, and table names communicate purpose and grain?

### 2. Output contract

- **Question:** What is an output schema?
  - **Follow-up:** Which required columns, names, order, and types should be present?
- **Question:** What makes an output ready for Excel reporting?
  - **Follow-up:** Are headers unique, values typed correctly, and records at the intended grain?
- **Question:** Why should the output not contain unexplained helper fields?
  - **Follow-up:** What should happen if a technical field is useful for validation but not reporting?

### 3. Reporting handoff

- **Question:** What information does a report user need with the loaded table?
  - **Follow-up:** Which refresh instructions, field definitions, and limitations should be visible?
- **Question:** How is a clean output different from a finished dashboard?
  - **Follow-up:** Why is this project focused on pipeline output rather than a new visualization solution?

## Hands-On Practice (2 hours)

### Exercise: Load the prepared output

1. Review the output requirements and mark which queries are final versus intermediate.
2. Set appropriate load options: make the final prepared dataset an Excel table and avoid unnecessary worksheet loads for intermediates.
3. Use meaningful query, table, and worksheet names; add a short note describing output grain.
4. Check loaded column names, data types, row count, date range, and relevant totals against the validation log.
5. Confirm the workbook contains the source/transform queries needed for refresh but exposes only the intended reporting output.
6. Add a brief user note explaining where the output is and how its fields should be interpreted.

### Expected Output

An organized workbook with the final prepared table, appropriate intermediate load settings, and a user-facing output note.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] Can a new user identify the final output without help?
- [ ] Does the loaded table match the required schema and grain?
- [ ] Which queries are not loaded to a worksheet but remain necessary for refresh?
- [ ] What additional information does a report consumer need?

### Documentation Task

Update the output specification with destination, table name, fields, grain, and how the output supports Excel reporting.

## Daily Checklist

**Conceptual Understanding**

- [ ] Explained load destination and intermediate query choices.
- [ ] Defined the output schema and grain.
- [ ] Distinguished a prepared dataset from a finished dashboard.

**Hands-On Practice**

- [ ] Loaded the final output as an Excel table.
- [ ] Set suitable load behavior for intermediate queries.
- [ ] Verified the loaded schema and results against the validation log.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Wrote a clear user note and updated the output specification.

## Reference Resources

- [Month 3 course outline](../../../course_plan.md)
- [Microsoft Learn: Power Query documentation](https://learn.microsoft.com/en-us/power-query/)
- Review Close & Load and query load settings for the installed Excel version.

## Next Steps

Tomorrow, run the complete workflow from source to output, test refresh behavior, and finish the project documentation.
