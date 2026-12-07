# Day 1 — ETL Pipeline Architecture and Requirements

## Learning Objectives

- Translate a reporting need into inputs, transformation needs, output, and success checks.
- Identify stakeholders, data owners, assumptions, and project boundaries.
- Draw a low-code pipeline using the Week 9–11 concepts.
- Define the output grain and acceptance checks before building.

## Conceptual Understanding (2 hours)

Use the supplied retail scenario and approved practice files. Answer each main question and follow-up.

### 1. Requirements and users

- **Question:** What business question should the pipeline help answer?
  - **Follow-up:** Who will use the output, and what decision or report depends on it?
- **Question:** What is a functional requirement for a pipeline?
  - **Follow-up:** What source, fields, transformations, and output does this project need?
- **Question:** What non-functional requirements matter at this scale?
  - **Follow-up:** How do repeatability, understandable steps, refresh time, and source reliability affect acceptance?
- **Question:** Who owns the source and who reviews the prepared output?
  - **Follow-up:** What should be clarified before using a field whose meaning is uncertain?

### 2. Scope and architecture

- **Question:** What stages belong in this project's pipeline?
  - **Follow-up:** Where will extraction, ingestion, transformation, validation, loading, and reporting occur?
- **Question:** What is the row grain of the planned output?
  - **Follow-up:** Is one row an order, an order line, a customer, or a monthly summary?
- **Question:** Which earlier skills are needed?
  - **Follow-up:** Where might Week 10 cleaning and Week 11 Merge/Append operations fit?
- **Question:** What is explicitly out of scope?
  - **Follow-up:** Why should a beginner project avoid adding services or tools not needed by its requirements?

### 3. Acceptance and risks

- **Question:** What does “complete” mean for this pipeline?
  - **Follow-up:** What output schema, row count, totals, and refresh test demonstrate success?
- **Question:** What source or transformation risks could affect the result?
  - **Follow-up:** How could a missing file, changed header, invalid date, or unmatched key be detected?
- **Question:** Which assumptions need confirmation from a data owner?
  - **Follow-up:** How will unresolved assumptions be recorded?

## Hands-On Practice (2 hours)

### Exercise: Define and diagram the project

1. Select the provided retail reporting scenario and list its intended user and decision.
2. Inventory approved source files: owner if known, file type, key fields, date coverage, and expected refresh pattern.
3. Write five to eight project requirements, separating required behavior from tool choices.
4. State the expected output grain, required columns, and at least three acceptance checks.
5. Draw the pipeline from source files through Power Query ingestion, transformation, validation, loaded output, and Excel reporting.
6. Mark planned query roles, one failure risk per key stage, and what is out of scope.

### Expected Output

A one-page requirements brief, source inventory, and labelled pipeline architecture diagram.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] What report need does your pipeline serve?
- [ ] What is the output's row grain?
- [ ] Which assumption could create the greatest risk?
- [ ] What is intentionally excluded from the project?

### Documentation Task

Ask another learner to review the requirements and diagram. Record one ambiguity and revise the brief.

## Daily Checklist

**Conceptual Understanding**

- [ ] Distinguished user need, requirement, assumption, and tool choice.
- [ ] Explained the pipeline stages and output grain.
- [ ] Defined scope and acceptance evidence.

**Hands-On Practice**

- [ ] Created a source inventory.
- [ ] Wrote requirements and acceptance checks.
- [ ] Drew and labelled the pipeline architecture.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Revised the brief after checking for ambiguity.

## Reference Resources

- [Month 3 course outline](../../../course_plan.md)
- [Microsoft Learn: Power Query documentation](https://learn.microsoft.com/en-us/power-query/)
- Revisit your Week 9 data journey and Week 11 dependency diagram as design references.

## Next Steps

Tomorrow, connect to the approved source files and record what was ingested before transforming it.
