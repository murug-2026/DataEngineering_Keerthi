# Day 4 — PivotCharts and Reporting Principles

## Learning Objectives

By the end of the day, you should be able to:

- Explain how a PivotChart relates to its PivotTable.
- Select a chart type that fits a comparison or time-trend question.
- Build and format PivotCharts with clear titles, labels, and units.
- Test that chart values and interactions agree with the underlying PivotTable.

## Conceptual Understanding (2 hours)

Answer each main question and follow-up using the charts in the exercise.

### 1. Choosing a visual for the question

- **Question:** What is the question a chart should help the reader answer?
  - **Follow-up:** What measure, category, and period must be visible to answer it?
- **Question:** When is a bar or column chart useful for comparing regions or products?
  - **Follow-up:** How many categories can a reader compare comfortably?
- **Question:** When is a line chart more appropriate?
  - **Follow-up:** Why is connecting time periods with a line useful for trends but potentially confusing for unrelated categories?
- **Question:** When can a pie chart make comparison difficult?
  - **Follow-up:** What would you use instead when there are many categories or similar values?

### 2. PivotCharts and accuracy

- **Question:** What makes a PivotChart different from a regular chart?
  - **Follow-up:** Which parts of the PivotTable can control the chart?
- **Question:** How should a PivotChart respond when its PivotTable is filtered or a slicer is selected?
  - **Follow-up:** What should you test if the visual does not change as expected?
- **Question:** How can a title, axis, label, or missing unit mislead a reader?
  - **Follow-up:** What minimum context should appear with a sales chart?
- **Question:** How can a chart look persuasive but still be inaccurate?
  - **Follow-up:** How would you verify its values and filter state?

## Hands-On Practice (2 hours)

### Exercise 1: Build a small chart portfolio

1. Select the regional PivotTable and choose **Insert > PivotChart** (or the PivotTable Analyze PivotChart command) to create a bar or column chart.
2. Create a second comparison PivotChart for product sales.
3. Create a line PivotChart for monthly sales, using the grouped date PivotTable.
4. Give each chart a question-focused title and label units where needed.
5. Sort category summaries where it makes comparisons easier; avoid adding every category if the chart becomes crowded.

### Exercise 2: Test and improve

1. Use the Region and Product slicers from Day 3 and confirm each linked chart responds as expected.
2. Compare the chart's displayed values with its PivotTable.
3. Check that the time axis is in chronological order and that totals and labels are correct.
4. Remove unnecessary decoration or repeated labels; retain the context needed to interpret the visual.
5. Write one sentence explaining what each chart shows and one sentence describing what it does not establish.

### Expected Output

Three readable PivotCharts for regional comparison, product comparison, and monthly trend, checked against their PivotTables.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] Which chart best answered its assigned question, and why?
- [ ] Which chart was hardest to interpret?
- [ ] What changed when a slicer was applied?
- [ ] What did you check to make sure the chart was accurate?

### Documentation Task

Record the question, chart type, measure, period, and validation check for each chart.

## Daily Checklist

**Conceptual Understanding**

- [ ] Matched comparison questions to bar/column charts and time trends to line charts.
- [ ] Explained how a PivotChart relates to its PivotTable.
- [ ] Identified chart choices or labels that could mislead.

**Hands-On Practice**

- [ ] Created regional, product, and monthly PivotCharts.
- [ ] Added clear titles and units.
- [ ] Tested chart changes using slicers and verified values against PivotTables.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Documented the purpose and validation of each chart.

## Reference Resources

- [Microsoft Support: Create a PivotTable to analyze worksheet data](https://support.microsoft.com/en-us/office/create-a-pivottable-to-analyze-worksheet-data-a9a84538-bfe9-40a9-a8e9-f99134456576)
- [Microsoft Support: Excel help and learning](https://support.microsoft.com/en-us/excel)
- Search Microsoft Excel Help for `Create a PivotChart`, `Choose the best chart type`, and `Change chart titles or data labels`.

## Next Steps

Tomorrow, bring the checked PivotTables, charts, and slicers together into one focused sales dashboard.
