# Day 4 — Batch and Real-Time Processing

## Learning Objectives

By the end of the day, you should be able to:

- Explain batch processing, real-time processing, and data latency.
- Match a processing approach to the business need and acceptable delay.
- Compare basic trade-offs in cost, complexity, timeliness, and operations.
- Sketch an appropriate workflow for several business scenarios.

## Conceptual Understanding (2 hours)

Answer each main question and follow-up for the scenario being discussed.

### 1. Processing modes and latency

- **Question:** What is batch processing?
  - **Follow-up:** Why might a daily payroll or weekly sales report be processed in a batch?
- **Question:** What is real-time or streaming processing?
  - **Follow-up:** What does “real time” mean to the user, and does it always mean zero delay?
- **Question:** What is data latency?
  - **Follow-up:** How much delay can the business tolerate before the data is no longer useful?

### 2. Business fit and trade-offs

- **Question:** Which business decisions need immediate updates, and which can wait?
  - **Follow-up:** What would be the consequence of a one-hour delay in each case?
- **Question:** Why can real-time processing be more complex than batch?
  - **Follow-up:** What additional monitoring or failure handling might be needed?
- **Question:** Why is batch processing still widely used?
  - **Follow-up:** How can predictable schedules make batch processing easier to operate?
- **Question:** How do cost, volume, reliability, and latency influence the design?
  - **Follow-up:** Which requirement would make you reject the simplest design?

### 3. Designing for a stated requirement

- **Question:** What information is needed before choosing a processing mode?
  - **Follow-up:** Who needs the result, how often, and what is the maximum acceptable delay?
- **Question:** Can a system use both batch and real-time processing?
  - **Follow-up:** What separate business needs could justify each path?

## Hands-On Practice (2 hours)

### Exercise: Choose and diagram a processing mode

1. Review four scenarios: daily payroll, weekly sales reporting, online order confirmation, and suspicious payment alerts.
2. For each, record the user, decision, required freshness, acceptable delay, and consequence of late or incorrect data.
3. Select batch or real-time processing and justify the choice using the stated requirement.
4. Draw a simple data flow for each scenario, labelling source, processing cadence, output, and consumer.
5. Identify one operational risk for each design and one check that would reveal a failure.
6. Review whether any scenario has insufficient information; list clarifying questions rather than guessing.

### Expected Output

A batch-versus-real-time comparison matrix and four small architecture sketches with justified choices.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] Which scenario most clearly required fresh data, and why?
- [ ] Which scenario was suitable for batch processing?
- [ ] What costs or risks increase when latency requirements become stricter?
- [ ] What extra requirement would change one of your choices?

### Documentation Task

Write a short recommendation for one scenario, stating the acceptable latency, processing mode, trade-off, and a failure check.

## Daily Checklist

**Conceptual Understanding**

- [ ] Defined batch, real-time, and latency.
- [ ] Explained why real-time processing is not automatically better.
- [ ] Identified the requirements needed to choose a processing mode.

**Hands-On Practice**

- [ ] Completed the scenario comparison matrix.
- [ ] Drew and labelled four processing workflows.
- [ ] Included a risk and failure check in each design.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Wrote a requirement-based recommendation.

## Reference Resources

- [Month 3 course outline](../../../course_plan.md)
- [Week 9 expanded reference](<../../../local/Week 9 - All.md>)
- Review the batch and real-time scenarios in the Week 9 learning reference and document the expected data freshness for each.
- For unfamiliar terminology, use a trusted provider's introductory documentation and record the source.

## Next Steps

Tomorrow, compare warehouses, lakes, and marts and place them in a simple retail analytics architecture.
