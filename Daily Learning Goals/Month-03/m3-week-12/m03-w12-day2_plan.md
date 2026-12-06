# Day 2 — Data Extraction and Ingestion

## Learning Objectives

- Connect Power Query to approved Excel and CSV practice sources.
- Record the source, selected sheet/table, fields, and expected data grain.
- Inspect imported data before applying transformations.
- Explain the difference between a source connection and an ingested query preview.

## Conceptual Understanding (2 hours)

Use only files listed in the Day 1 source inventory.

### 1. Extraction and ingestion

- **Question:** What is extraction in this project?
  - **Follow-up:** Which files are approved inputs, and who owns them?
- **Question:** What does ingestion mean in a low-code Power Query workflow?
  - **Follow-up:** How does selecting a worksheet, Excel table, or CSV create a queryable input?
- **Question:** How does connecting to a source differ from transforming it?
  - **Follow-up:** Why inspect the input before cleanup?
- **Question:** What source details make ingestion repeatable?
  - **Follow-up:** What path, file name, table name, and access assumptions should be recorded?

### 2. Inspecting the input

- **Question:** What should be checked immediately after importing?
  - **Follow-up:** How can headers, sample values, data types, row counts, and date ranges reveal problems?
- **Question:** Why confirm the source grain before joining or appending it?
  - **Follow-up:** How could mistaking one row per order line for one row per order inflate results?
- **Question:** What should happen if a file is missing or has a different schema?
  - **Follow-up:** Why report the issue rather than silently substitute another file?

### 3. Source safety

- **Question:** Why preserve source files unchanged?
  - **Follow-up:** How does this support repeatability and troubleshooting?
- **Question:** What additional controls are needed for a database source?
  - **Follow-up:** Why use only a supplied, read-only training connection?

## Hands-On Practice (2 hours)

### Exercise: Ingest the project sources

1. Confirm each file is listed in the Day 1 inventory and is a non-sensitive training copy.
2. Import the approved Excel tables and CSV files using **Get Data**.
3. Rename each query with a clear source-oriented name; do not begin substantive cleaning yet.
4. Inspect the selected sheet/table and record headers, types, sample values, row count, and date range.
5. Compare the imported structure with requirements and identify missing or unexpected fields.
6. Use a database source only if a prepared, read-only training connection is explicitly supplied; otherwise document it as outside the project's inputs.
7. Keep original input files unchanged and store test copies separately.

### Expected Output

Named source queries, an updated source inventory, and an ingestion note listing discrepancies or access assumptions.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] Which source fields are essential for the final output?
- [ ] Did the imported grain match your Day 1 requirement?
- [ ] What discrepancy should be resolved before transformation?
- [ ] Why is a read-only training source preferable for practice?

### Documentation Task

Update the architecture with actual source/query names and record input row counts and schema observations.

## Daily Checklist

**Conceptual Understanding**

- [ ] Explained extraction and ingestion in the Power Query workflow.
- [ ] Distinguished importing from transforming.
- [ ] Explained source safety and database access boundaries.

**Hands-On Practice**

- [ ] Imported the approved source files.
- [ ] Named and inspected each source query.
- [ ] Recorded schemas, grain, row counts, and date range.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Updated the source inventory and architecture.

## Reference Resources

- [Month 3 course outline](../../../course_plan.md)
- [Microsoft Learn: Power Query documentation](https://learn.microsoft.com/en-us/power-query/)
- Use the source inventory and connector guidance relevant to the supplied Excel/CSV files.

## Next Steps

Tomorrow, apply only the required cleaning and transformations, then validate them against project rules.
