# Day 2 — Grouping, Aggregation, and Filtering

## Learning Objectives

By the end of the day, you should be able to:

- Choose a suitable PivotTable aggregation for a business question.
- Group date values into months and quarters.
- Sort and filter PivotTable labels and values.
- Explain how grouping and filtering affect what a report shows.

## Conceptual Understanding (2 hours)

Answer each main question and follow-up using a PivotTable example.

### 1. Aggregation choices

- **Question:** What question does Sum answer? What questions do Count and Average answer?
  - **Follow-up:** When could Count be more useful than Sum?
- **Question:** How can an average conceal differences between groups?
  - **Follow-up:** What source rows or additional summary would help you understand an unexpected average?
- **Question:** Why should you confirm the Value Field Setting rather than assume Excel chose the right calculation?
  - **Follow-up:** What might make Excel default to Count instead of Sum?

### 2. Grouping and roll-up

- **Question:** What does grouping dates by month or quarter change?
  - **Follow-up:** What detail is hidden when individual dates are rolled into a month?
- **Question:** How do grouping and filtering differ?
  - **Follow-up:** Does grouping combine categories, or does it remove categories from view?
- **Question:** What makes a date field eligible for date grouping?
  - **Follow-up:** What should you inspect if Excel will not group the dates?

### 3. Filtering and business interpretation

- **Question:** How is a report filter different from a label or value filter?
  - **Follow-up:** Which would you use to show one region? Which to show products above a sales threshold?
- **Question:** What can a filtered PivotTable reveal?
  - **Follow-up:** How could a filter hide an important comparison or create a misleading impression?
- **Question:** Why should the report make its active filters visible?
  - **Follow-up:** What should a reader check before comparing two filtered results?

## Hands-On Practice (2 hours)

### Exercise 1: Compare aggregations

1. On a copy of the regional PivotTable, summarize `Sales` by Sum and then Average.
2. Add a count of `Order ID`.
3. Use the Values field menu or right-click a value and open **Summarize Values By** / **Value Field Settings** to choose Sum, Count, or Average.
4. Read the resulting values aloud as complete statements, including the group and measure.

### Exercise 2: Group dates and filter results

1. Create a PivotTable with `Order Date` in Rows and `Sales` in Values.
2. Right-click a date label, choose **Group**, then select Months and (when applicable) Years so the same month in different years is not combined.
3. Create or extend a time summary by calendar quarter.
4. Use a report filter to show one region.
5. Sort products by total sales and apply a value filter for the business question supplied by the instructor.
6. Clear all filters and compare the unfiltered grand total with the source total.

### Expected Output

A PivotTable analysis sheet with regional, product, and monthly/quarterly views; clearly documented aggregation settings and filters.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] Which aggregation answered each question, and why?
- [ ] What detail was hidden when you grouped dates?
- [ ] How did sorting differ from filtering in your analysis?
- [ ] How did you make the active filter clear to a report reader?

### Documentation Task

Record one grouping choice, one aggregation choice, one filter, and the business question each supports.

## Daily Checklist

**Conceptual Understanding**

- [ ] Distinguished Sum, Count, and Average.
- [ ] Explained grouping versus filtering.
- [ ] Distinguished report, label, and value filters.

**Hands-On Practice**

- [ ] Changed and verified Value Field Settings.
- [ ] Grouped date values into months and quarters.
- [ ] Sorted and filtered a report, then cleared filters and rechecked the total.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Documented the effect of at least one grouping and filter.

## Reference Resources

- [Microsoft Support: Create a PivotTable to analyze worksheet data](https://support.microsoft.com/en-us/office/create-a-pivottable-to-analyze-worksheet-data-a9a84538-bfe9-40a9-a8e9-f99134456576)
- [Microsoft Support: Excel help and learning](https://support.microsoft.com/en-us/excel)
- Search Microsoft Excel Help for `Group or ungroup data in a PivotTable`, `Filter data in a PivotTable`, and `Summarize values in a PivotTable`.

## Next Steps

Tomorrow, add user-controlled slicers and one straightforward calculated field to a PivotTable report.
