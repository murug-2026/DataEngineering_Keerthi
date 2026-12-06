# Day 5 — Pipeline Refresh, Testing, and Documentation

## Learning Objectives

- Run a complete refresh from approved sources to the final Excel output.
- Execute documented functional and data-quality tests.
- Explain the pipeline stages, dependencies, assumptions, and limitations.
- Present the project clearly and identify one appropriate next improvement.

## Conceptual Understanding (2 hours)

Review the requirements, source inventory, dependency diagram, and validation log.

### 1. End-to-end testing

- **Question:** What should an end-to-end test prove?
  - **Follow-up:** Which source-to-output path should be exercised?
- **Question:** How is a refresh test different from a one-time preview check?
  - **Follow-up:** What new valid record or file can confirm repeatability?
- **Question:** Which checks should be run after every refresh?
  - **Follow-up:** Which schema, row-count, key, date, and total checks are appropriate?
- **Question:** How should a controlled failure test be performed safely?
  - **Follow-up:** Why run missing-file or changed-header tests in a separate copy?

### 2. Documentation and handoff

- **Question:** What should pipeline documentation explain?
  - **Follow-up:** How can a reader find the input, transformations, output, and refresh steps?
- **Question:** Why record assumptions and limitations?
  - **Follow-up:** What could a stakeholder incorrectly conclude if a limitation is hidden?
- **Question:** What belongs in concise refresh instructions?
  - **Follow-up:** Which access, file placement, refresh action, expected result, and error response should be stated?

### 3. Review and improvement

- **Question:** How can you explain each pipeline stage to a non-technical user?
  - **Follow-up:** What business purpose does each stage serve?
- **Question:** Which improvement is justified by test evidence?
  - **Follow-up:** Is it within this course's scope, or should it be a future learning item?

## Hands-On Practice (2 hours)

### Exercise: Test and hand off the pipeline

1. Save a clean project copy and confirm that all approved source files are available at documented locations.
2. Run **Refresh All** and note completion status, duration if available, and errors.
3. Execute acceptance checks: schema, row count, critical nulls, duplicate keys, date range, and relevant totals.
4. In a separate test copy, add one valid practice record or file and test whether the output updates; remove the test copy after recording results.
5. If practical, test a missing or renamed input only in a separate disposable copy and record the error and recovery step.
6. Complete the source inventory, architecture/dependency diagram, transformation and validation logs, output description, refresh instructions, and known limitations.
7. Prepare a three-minute walkthrough explaining the user's need, pipeline stages, validation evidence, and one improvement.

### Expected Output

A tested Power Query workbook and a handoff pack containing requirements, source inventory, diagrams, logs, refresh instructions, and limitations.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] Did every acceptance check pass? If not, what remains unresolved?
- [ ] What evidence shows that refresh updated the intended output?
- [ ] Which pipeline stage was hardest to explain or troubleshoot?
- [ ] What improvement would you prioritize, and what evidence supports it?

### Documentation Task

Complete a project retrospective: what worked, what remains uncertain, and one next step that stays within the learner's progression.

## Daily Checklist

**Conceptual Understanding**

- [ ] Explained end-to-end testing and refresh repeatability.
- [ ] Explained why assumptions and limitations must be disclosed.
- [ ] Described each pipeline stage in business terms.

**Hands-On Practice**

- [ ] Refreshed the complete workflow from approved sources.
- [ ] Ran and recorded acceptance checks.
- [ ] Tested a controlled source change in a separate copy.
- [ ] Completed the project handoff materials.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Presented the project and completed the retrospective.

## Reference Resources

- [Month 3 course outline](../../../course_plan.md)
- [Microsoft Learn: Power Query documentation](https://learn.microsoft.com/en-us/power-query/)
- Revisit the project requirements and refresh guidance for the installed Excel version.

## Next Steps

Keep the Week 12 project, test evidence, and documentation in your learning portfolio as Month 4 builds on this foundation.
