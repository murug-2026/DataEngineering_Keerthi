# Day 3 — Transformation and Validation

## Learning Objectives

- Apply a documented sequence of cleaning and transformation steps.
- Choose appropriate Week 10 and Week 11 operations for the project.
- Define validation checks that test data quality and business meaning.
- Investigate differences rather than treating a successful preview as proof.

## Conceptual Understanding (2 hours)

Review the source queries and project requirements from Days 1–2.

### 1. Transformation choices

- **Question:** Which transformations are required to meet the output requirements?
  - **Follow-up:** Which are type corrections or cleanup, and which change the shape or grain?
- **Question:** When should the project use Merge versus Append?
  - **Follow-up:** Are you matching related records or stacking rows from similar sources?
- **Question:** How can Group By or a conditional column change business meaning?
  - **Follow-up:** What grain, aggregation, or boundary rule must be documented?
- **Question:** How should nulls, duplicates, and inconsistent categories be handled?
  - **Follow-up:** Which decisions require a business rule or confirmation from a data owner?

### 2. Validation rules

- **Question:** What is a validation check?
  - **Follow-up:** Which check can detect missing dates, invalid amounts, unmatched keys, or duplicate identifiers?
- **Question:** Why compare before and after row counts?
  - **Follow-up:** What expected change could a filter, join, or group operation make?
- **Question:** How can totals be reconciled?
  - **Follow-up:** Which inputs should sum to the output, and when would that comparison not be valid?
- **Question:** What is the difference between a technical check and a business check?
  - **Follow-up:** Does a correct data type guarantee that a record is a valid sale?

### 3. Errors and exceptions

- **Question:** What should happen when a required value is missing?
  - **Follow-up:** Should it be removed, retained, or flagged according to the stated rule?
- **Question:** What evidence would justify changing an outlier?
  - **Follow-up:** Why should an unusual but valid sale not be silently deleted?
- **Question:** How should unresolved issues be communicated?
  - **Follow-up:** What limitation should a report consumer know?

## Hands-On Practice (2 hours)

### Exercise: Transform and test the project data

1. Map each requirement to a query step and a validation check before applying changes.
2. Apply only required operations: type correction, filter, rename, null/duplicate handling, split/extract, Merge, Append, Group By, or conditional column.
3. Keep the sequence readable and name important steps or queries.
4. Record the row grain before and after any Merge, Append, or Group By.
5. Check required fields, types, critical nulls, duplicate keys, unmatched merge records, row counts, date range, and relevant totals.
6. Compare the output with a known input or expected value; investigate every unexplained difference.
7. Record exceptions and unresolved questions without inventing replacement data.

### Expected Output

A documented transformation query and validation log showing each rule, result, discrepancy, and disposition.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] Which transformation changed the grain of the data?
- [ ] Which check revealed or ruled out the most important risk?
- [ ] What difference remains unexplained?
- [ ] Which decision requires stakeholder confirmation?

### Documentation Task

Update the transformation log and mark each requirement as met, not met, or awaiting clarification, with evidence.

## Daily Checklist

**Conceptual Understanding**

- [ ] Matched each transformation to a requirement.
- [ ] Distinguished technical validation from business validation.
- [ ] Explained how operations can alter grain and totals.

**Hands-On Practice**

- [ ] Applied only the required transformations.
- [ ] Ran and recorded appropriate quality and reconciliation checks.
- [ ] Investigated discrepancies and captured exceptions.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Updated the transformation and validation log.

## Reference Resources

- [Month 3 course outline](../../../course_plan.md)
- [Microsoft Learn: Power Query documentation](https://learn.microsoft.com/en-us/power-query/)
- Revisit the Week 10 cleaning plans and Week 11 Merge, Append, and Group By plans.

## Next Steps

Tomorrow, load only the intended final output and make it easy for an Excel reporting user to find and interpret.
