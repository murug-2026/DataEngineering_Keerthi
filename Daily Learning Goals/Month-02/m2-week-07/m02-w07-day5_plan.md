# Day 5 — Dashboard Design Principles

## Learning Objectives

By the end of the day, you should be able to:

- Distinguish a dashboard from a detailed report.
- Design a layout around a specific audience and decision.
- Combine KPI summaries, PivotCharts, and slicers without overcrowding the page.
- Test dashboard values, filters, labels, and refresh behavior.

## Conceptual Understanding (2 hours)

Answer each main question and follow-up as if explaining the dashboard to its intended user.

### 1. Audience, purpose, and hierarchy

- **Question:** Who will use the dashboard, and what decision should it support?
  - **Follow-up:** What does a sales manager need that an executive may not?
- **Question:** What is the difference between a dashboard and a detailed report?
  - **Follow-up:** Which details belong on the main dashboard, and which belong in supporting PivotTables?
- **Question:** Which information deserves the most prominent position?
  - **Follow-up:** Should a KPI appear before the detail that explains it?

### 2. Layout and visual choices

- **Question:** How do alignment, consistent sizing, spacing, and restrained color help a reader?
  - **Follow-up:** What problems occur when every chart or KPI uses a different style?
- **Question:** How many visuals can a reader usefully interpret on one page?
  - **Follow-up:** Which visual would you remove if the dashboard feels crowded?
- **Question:** Which slicers are useful for the intended decision?
  - **Follow-up:** How can slicers take up space or create confusing filter combinations?
- **Question:** What does it mean for a dashboard to tell a story?
  - **Follow-up:** Can a reader identify the overall result, the main breakdown, and the time trend quickly?

### 3. Quality and usability

- **Question:** How can you test whether the dashboard is understandable without your explanation?
  - **Follow-up:** What should a first-time user be able to find quickly?
- **Question:** What should a user know about the reporting period, units, data source, and refresh date?
  - **Follow-up:** Where can you show this without distracting from the main message?

## Hands-On Practice (2 hours)

### Exercise: Assemble the interactive sales dashboard

1. Create a `Dashboard` worksheet with a clear title, audience, and reporting period.
2. Place a small KPI section at the top: total sales, order count, and average sales per order (assuming one row per order).
3. Add a regional or product comparison PivotChart and a monthly trend PivotChart.
4. Add the Region and Product slicers and connect them to the intended PivotTables and charts.
5. Place supporting PivotTables on an adjacent worksheet or below the dashboard rather than crowding the main view.
6. Use consistent labels, number formats, alignment, and a restrained color palette.
7. Test a single slicer, combined slicers, clearing selections, and refreshing the PivotTables.
8. Ask another learner to identify the period, highest-level result, and one supporting detail without coaching.

### Expected Output

An interactive Excel sales dashboard supported by checked PivotTables and PivotCharts, plus a brief note describing its audience and purpose.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] Can the intended reader understand the key result quickly?
- [ ] Which element supports the main decision most directly?
- [ ] Did every slicer affect the intended visuals?
- [ ] What did you remove or simplify to reduce clutter?
- [ ] What limitation or refresh detail should a user know?

### Documentation Task

Write a short dashboard handover note naming the audience, decision supported, KPI definitions, slicer behavior, refresh steps, and one limitation.

## Daily Checklist

**Conceptual Understanding**

- [ ] Defined the dashboard audience and decision.
- [ ] Distinguished dashboard-level information from supporting detail.
- [ ] Applied hierarchy, consistency, and restraint in the layout.

**Hands-On Practice**

- [ ] Created a KPI section, comparison chart, time-trend chart, and slicers.
- [ ] Connected slicers and tested individual and combined selections.
- [ ] Checked values, labels, period, and refresh behavior.
- [ ] Asked another learner to interpret the dashboard without coaching.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Prepared a handover note with refresh and limitation information.

## Reference Resources

- [Microsoft Support: Use slicers to filter data](https://support.microsoft.com/en-us/office/use-slicers-to-filter-data-249f966b-a9d5-4b0f-b31a-12651785d29d)
- [Microsoft Support: Excel help and learning](https://support.microsoft.com/en-us/excel)
- Search Microsoft Excel Help for `Create a PivotChart`, `Refresh PivotTable data`, and `Format a chart`.

## Next Steps

Week 8 uses the Excel skills from Weeks 1–7 in a requirements-led retail BI project. Bring this dashboard as a technical starting point, not as a substitute for gathering requirements.
