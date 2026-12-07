# Day 3 — Slicers and Calculated Fields

## Learning Objectives

By the end of the day, you should be able to:

- Explain how slicers provide visible, interactive filtering.
- Use more than one slicer and test how selections interact.
- Connect a slicer to compatible PivotTables.
- Create and validate a simple PivotTable calculated field.

## Conceptual Understanding (2 hours)

Answer each main question and follow-up using the workbook you are building.

### 1. Slicers as report controls

- **Question:** What is a slicer, and how does it differ from a drop-down report filter?
  - **Follow-up:** Which control makes the active selection more visible to a casual report reader?
- **Question:** What happens when two slicers, such as Region and Product, are selected together?
  - **Follow-up:** How can you tell whether the result reflects both selections?
- **Question:** Why might one slicer not affect every PivotTable on a report?
  - **Follow-up:** What does the Report Connections dialog let you check?
- **Question:** When would too many slicers make a report harder to use?
  - **Follow-up:** Which two or three choices are most useful for the user decision?

### 2. Calculated fields

- **Question:** What is a PivotTable calculated field?
  - **Follow-up:** How is it different from adding a formula column to the source table?
- **Question:** Which business calculation can be expressed from fields already in the source?
  - **Follow-up:** If the source contains `Sales` and `Cost`, how could `Profit` be defined?
- **Question:** Why must a calculated field be checked against a simple independent calculation?
  - **Follow-up:** What can go wrong if the source fields or business definition are unclear?
- **Question:** Why should a percentage or ratio not be accepted just because Excel displays a result?
  - **Follow-up:** Is the result an average of row-level percentages or the overall ratio of totals? Which one does the business question require?

## Hands-On Practice (2 hours)

### Exercise 1: Add slicers

1. Select a PivotTable and choose **PivotTable Analyze > Insert Slicer** (or the equivalent command in your Excel version); add a slicer for `Region`.
2. Add a second slicer for `Product` to a product or sales PivotTable.
3. Select one region, one product, and then both; record how the totals change.
4. Open **Report Connections** / **PivotTable Connections** for each slicer and connect it to the intended PivotTables. PivotTables generally need to share a compatible source/cache to be controlled by the same slicer.
5. Clear the slicers and confirm that the grand totals return to the unfiltered values.

### Exercise 2: Add a simple calculated field

1. Use a practice copy of the source containing numeric `Sales` and `Cost` fields. If the project data has no cost, use a clearly labelled practice-only dataset.
2. Select the PivotTable and choose **PivotTable Analyze > Fields, Items, & Sets > Calculated Field** (command names can vary by Excel version).
3. Add a calculated field named `Profit` with the formula `=Sales-Cost`, using the field names from your source.
4. Summarize Profit by Sum and compare it with a total calculated from the source records.
5. Do not add a margin-percentage field unless its definition and aggregation have been agreed and independently verified.
6. Document which slicers control the report and how you checked the calculated field.

### Expected Output

An interactive PivotTable report with at least two tested slicers and one verified `Profit` calculated field.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] What does each slicer let the user explore?
- [ ] Did both slicers affect the intended PivotTables?
- [ ] How did you verify the calculated field?
- [ ] Why does a ratio need more care than a simple total?

### Documentation Task

Create a short user note explaining how to filter the report, clear selections, and interpret the Profit field.

## Daily Checklist

**Conceptual Understanding**

- [ ] Explained slicers and their interaction.
- [ ] Explained why a slicer may not control every PivotTable.
- [ ] Distinguished a calculated field from a source-table formula.
- [ ] Recognized that ratios require a defined aggregation.

**Hands-On Practice**

- [ ] Added and tested Region and Product slicers.
- [ ] Connected slicers to compatible PivotTables.
- [ ] Created and independently checked a simple Profit field.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Documented how to use the slicers and interpret the calculation.

## Reference Resources

- [Microsoft Support: Use slicers to filter data](https://support.microsoft.com/en-us/office/use-slicers-to-filter-data-249f966b-a9d5-4b0f-b31a-12651785d29d)
- [Microsoft Support: Excel help and learning](https://support.microsoft.com/en-us/excel)
- Search Microsoft Excel Help for `Add a calculated field to a PivotTable` and `Connect a slicer to multiple PivotTables`.

## Next Steps

Tomorrow, use PivotCharts to choose and communicate a comparison or trend, then test how charts respond to filters.
