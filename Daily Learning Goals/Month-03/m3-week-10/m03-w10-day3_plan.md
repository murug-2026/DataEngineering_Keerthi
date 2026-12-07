# Day 3 — Duplicates, Nulls, and Replacements

## Learning Objectives

By the end of the day, you should be able to:

- Distinguish null, blank text, and a genuine zero or “Unknown” value.
- Identify exact duplicate rows and repeated business keys.
- Choose a safe response to missing or duplicate values based on requirements.
- Use replacement and duplicate-removal operations and validate their effects.

## Conceptual Understanding (2 hours)

Use a copy of the practice data that contains known quality issues.

### 1. Missing and placeholder values

- **Question:** What does a null represent?
  - **Follow-up:** Why is a null different from zero, an empty string, or the text “Unknown”?
- **Question:** What are possible causes of missing values?
  - **Follow-up:** How would you distinguish “not applicable” from “not provided”?
- **Question:** When might replacing a null be misleading?
  - **Follow-up:** What business knowledge would be needed before filling a missing price or date?
- **Question:** What is the risk of replacing every blank with the same value?
  - **Follow-up:** How can the replacement change a later average, total, or category count?

### 2. Duplicates and identity

- **Question:** What is an exact duplicate row?
  - **Follow-up:** How is it different from two rows that share an order ID but contain different line items?
- **Question:** What key or combination of fields identifies a unique record?
  - **Follow-up:** What could be lost if duplicates are removed using the wrong key?
- **Question:** Why should duplicate removal be based on the data's grain and requirements?
  - **Follow-up:** How can you check the records before and after the operation?

### 3. Responsible cleaning

- **Question:** How should a data cleaner decide whether to remove, retain, or replace a value?
  - **Follow-up:** What rule, data owner, or report requirement should support the decision?
- **Question:** Why preserve the source while experimenting?
  - **Follow-up:** How can a documented step make a cleaning decision reviewable?

## Hands-On Practice (2 hours)

### Exercise: Clean known quality issues

1. Record the original row count and identify the fields with missing, blank, placeholder, or repeated values.
2. Inspect sample records for each issue; do not make a blanket change before determining what the values mean.
3. In a copy of the query, replace a placeholder only where the exercise states a clear rule. Otherwise retain and document it.
4. Check for exact duplicate rows and, separately, repeated identifiers. Remove records only when the intended unique key and business rule justify it.
5. After each change, compare row counts and inspect the affected values.
6. Note unresolved records and the question that should be asked of a data owner.

### Expected Output

A cleaned query plus a decision log documenting each null, replacement, and duplicate decision and the before/after checks.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] Which missing value could not be safely inferred?
- [ ] Did a repeated identifier represent a duplicate or multiple valid records?
- [ ] What did your before/after row counts reveal?
- [ ] Which decision requires confirmation from a data owner?

### Documentation Task

Write a short quality note listing the issue, decision, rationale, validation, and any unresolved question.

## Daily Checklist

**Conceptual Understanding**

- [ ] Distinguished null, blank, zero, and placeholder text.
- [ ] Distinguished exact duplicate rows from repeated identifiers.
- [ ] Explained why cleaning rules require context.

**Hands-On Practice**

- [ ] Inspected the known data-quality issues before editing.
- [ ] Applied only justified replacements or duplicate removals.
- [ ] Checked before/after row counts and affected values.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Recorded decisions and unresolved questions.

## Reference Resources

- [Month 3 course outline](../../../course_plan.md)
- [Microsoft Learn: Power Query documentation](https://learn.microsoft.com/en-us/power-query/)
- In the Power Query documentation, review the guidance for replacing values and removing rows; treat business rules as part of the exercise requirements.

## Next Steps

Tomorrow, reshape text fields with split, merge-column, and extract operations while keeping query merging for Week 11.
