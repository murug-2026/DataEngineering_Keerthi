# Day 2 — Data Preparation Methodology

## Learning Objectives

By the end of the day, you should be able to:

- Explain why data preparation is needed before analysis.
- Check whether project data has the fields, grain, and formats required by the agreed KPIs.
- Apply previously learned Excel cleaning and lookup skills to project data.
- Preserve the source and document preparation decisions and limitations.

## Conceptual Understanding (2 hours)

Answer each main question and follow-up using the Week 8 project files.

### 1. From source data to analysis-ready data

- **Question:** What makes a dataset ready for a specific analysis?
  - **Follow-up:** Does every column need to be included, or only fields that support requirements?
- **Question:** What does one row represent in each project table?
  - **Follow-up:** How could mixing order-level and order-line-level rows distort order counts or sales?
- **Question:** Why should the original source be preserved?
  - **Follow-up:** How would you show what changed between the raw copy and the prepared version?

### 2. Project-specific quality checks

- **Question:** Which fields and formats are necessary for the agreed KPIs?
  - **Follow-up:** What happens if a sales value is stored as text or an order date is invalid?
- **Question:** How can missing values, duplicates, inconsistent category names, or incorrect types affect a PivotTable?
  - **Follow-up:** Which issues should be corrected, excluded, or raised for clarification rather than silently changed?
- **Question:** How do you decide whether a field is relevant to the project?
  - **Follow-up:** What risk comes from including unnecessary or sensitive data?

### 3. Excel preparation choices

- **Question:** When can Excel Tables, sort/filter, formulas, and previously learned lookup functions help prepare a dataset?
  - **Follow-up:** Which action changes the source values, and which only changes how rows are displayed?
- **Question:** Why should cleaning decisions be documented?
  - **Follow-up:** What should another analyst know to reproduce the prepared table?
- **Question:** How is this project preparation different from building an automated ETL process?
  - **Follow-up:** Which automation tool is intentionally outside this week's Excel scope?

## Hands-On Practice (2 hours)

### Exercise: Prepare the retail project dataset

1. Copy the project source files into a `Source` area and do not overwrite the originals.
2. Make a field inventory: field name, meaning, data type, source, and requirement/KPI that uses it.
3. Confirm the row grain and identify the key fields. Record any mismatch with the Day 1 requirements.
4. Check only the issues relevant to this project: required blanks, duplicate keys/records, inconsistent categories, dates stored as text, and numeric values stored as text.
5. Apply appropriate Excel techniques already learned: format as Tables, standardize agreed category values, correct known data-type issues, and use lookups when the source tables require them.
6. Keep a preparation log with issue, decision, reason, and effect. Do not delete unusual values without a documented business rule.
7. Save a separate prepared table for analysis and confirm it contains every field needed by the KPI catalogue.

### Expected Output

A preserved source copy, a prepared analysis table, a data dictionary, and a concise preparation log.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] Which preparation issue had the greatest effect on a project requirement?
- [ ] What did you change, and what did you leave unchanged pending clarification?
- [ ] Can another learner reproduce the preparation decisions from your log?
- [ ] Does the prepared table's grain support the KPIs defined on Day 1?

### Documentation Task

Write a short data preparation note listing the source, row grain, checks performed, changes made, unresolved issues, and limitations.

## Daily Checklist

**Conceptual Understanding**

- [ ] Explained what makes data ready for the defined analysis.
- [ ] Identified the grain and required fields.
- [ ] Explained why original data and preparation decisions should be preserved.

**Hands-On Practice**

- [ ] Preserved the raw project data.
- [ ] Created a data dictionary and prepared analysis table.
- [ ] Checked data issues relevant to the requirements and documented decisions.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Wrote a preparation note with unresolved issues and limitations.

## Reference Resources

- [Week 5 — Data Quality Management review checklist](../m2-week-05/m02-w05-review-checklist-git_issue.md)
- [Month 1 Week 3 — Data cleansing methodology](../../Month-01/m1-week-03/m01-w03-day5_plan.md)
- [Microsoft Support: Excel help and learning](https://support.microsoft.com/en-us/excel)

## Next Steps

Tomorrow, use the prepared dataset and PivotTable skills to answer the approved customer, product, regional, and time questions.
