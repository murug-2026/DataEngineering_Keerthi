# Day 1 — Introduction to Data Engineering and Its Role in IT

## Learning Objectives

By the end of the day, you should be able to:

- Explain what data engineering does and what business needs it serves.
- Distinguish the work of data engineers, analysts, BI developers, and database administrators.
- Trace a simple data journey from operational source to report.
- Read and label the main layers in a basic data architecture.

## Conceptual Understanding (2 hours)

Answer each main question and follow-up in your own words. Use a familiar retail or service-business example.

### 1. Why data engineering exists

- **Question:** What is data engineering?
  - **Follow-up:** What recurring data problem would a data engineer solve for a reporting team?
- **Question:** Why might a business not be able to report directly from each operational application?
  - **Follow-up:** What could happen if reporting queries affect a system used to process live orders?
- **Question:** What is a data pipeline?
  - **Follow-up:** What inputs, processing steps, and outputs would a simple sales pipeline have?

### 2. Roles and responsibilities

- **Question:** How does a data engineer's work differ from a data analyst's?
  - **Follow-up:** Who is more likely to build a repeatable data flow, and who is more likely to interpret the resulting report?
- **Question:** How do BI developers and database administrators contribute to the same data journey?
  - **Follow-up:** Where might responsibilities overlap, and why is communication necessary?
- **Question:** What are typical outputs of data engineering work?
  - **Follow-up:** Which outputs are technical (for example, prepared datasets) and which help other teams understand the system (for example, diagrams)?

### 3. Reading an architecture

- **Question:** What are source, ingestion, processing, storage, and consumption layers?
  - **Follow-up:** Which business activity or tool might appear in each layer?
- **Question:** Why should a diagram show the direction of data flow?
  - **Follow-up:** How could a missing or unclear stage make the design difficult to operate?
- **Question:** What should happen when a source changes or a pipeline fails?
  - **Follow-up:** Who needs to know, and what documentation would help them investigate?

## Hands-On Practice (2 hours)

### Exercise: Trace a retail data journey

1. Choose a simple scenario: orders are recorded in an online store and management wants a weekly sales report.
2. Draw the journey from order application and product/customer sources through ingestion, preparation, analytical storage, and reporting.
3. Label the input, main transformation, output, and likely owner or user for each stage.
4. Mark two possible failure points, such as a late source file or a changed field name.
5. Add a short note describing how the data engineer's work supports the analyst or BI developer.

### Expected Output

A labelled data journey diagram and a role comparison matrix for Data Engineer, Data Analyst, BI Developer, and Database Administrator.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] What business value does a repeatable data pipeline provide?
- [ ] Which stage in your diagram is most important to the report consumer, and why?
- [ ] What is one responsibility that belongs to a different role?
- [ ] Which failure point would you document first?

### Documentation Task

Write 150–250 words explaining the data journey and how two roles contribute to it.

## Daily Checklist

**Conceptual Understanding**

- [ ] Explained the purpose of data engineering and a pipeline.
- [ ] Distinguished data engineering from analysis and BI development.
- [ ] Explained the main layers in a basic data journey.

**Hands-On Practice**

- [ ] Created a labelled retail data journey diagram.
- [ ] Identified inputs, transformations, outputs, users, and failure points.
- [ ] Completed the role comparison matrix.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Wrote a short explanation of the data journey.

## Reference Resources

- [Month 3 course outline](../../../course_plan.md)
- [Week 9 expanded reference](<../../../local/Week 9 - All.md>)
- Search for a beginner-friendly data pipeline architecture diagram and identify the source, processing, storage, and consumption stages.

## Next Steps

Tomorrow, examine common data sources and compare the structure and limitations of their file formats.
