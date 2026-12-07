# Day 3 — ETL and ELT Concepts

## Learning Objectives

By the end of the day, you should be able to:

- Define extraction, transformation, and loading.
- Explain the order of steps in ETL and ELT.
- Compare the approaches using a business and platform context.
- Draw and explain a simple workflow without implementing a production system.

## Conceptual Understanding (2 hours)

Answer each main question and follow-up using the retail example from Day 1.

### 1. The stages

- **Question:** What happens during extraction?
  - **Follow-up:** What source details should be recorded so the extracted data can be traced?
- **Question:** What is transformation?
  - **Follow-up:** Which Week 5–8 Excel activities are examples of cleaning, standardizing, grouping, or reporting transformations?
- **Question:** What does loading mean?
  - **Follow-up:** What output would make prepared sales data useful to a report consumer?

### 2. ETL compared with ELT

- **Question:** In what order do ETL and ELT perform their named stages?
  - **Follow-up:** Where does transformation happen in each approach?
- **Question:** Why might a team transform data before loading it?
  - **Follow-up:** What benefits could this provide to a consumer of the destination?
- **Question:** Why might a team load raw data first and transform it later?
  - **Follow-up:** What platform capability or workload might make that approach practical?
- **Question:** Is ETL or ELT universally better?
  - **Follow-up:** How do platform, data volume, governance, skills, and business needs affect the decision?

### 3. Transformation risk and validation

- **Question:** Why transform data at all?
  - **Follow-up:** What risk is created by a wrong transformation?
- **Question:** Where should validation happen?
  - **Follow-up:** How could a team detect that row counts or totals changed unexpectedly?
- **Question:** What should a workflow diagram communicate?
  - **Follow-up:** How will a reader know where data comes from and where the result goes?

## Hands-On Practice (2 hours)

### Exercise: Draw ETL and ELT workflows

1. Choose one scenario: weekly retail sales reporting.
2. Draw an ETL workflow with source files, extraction, transformation, destination, and reporting.
3. Draw an ELT workflow for the same scenario, showing where raw data is loaded and where it is transformed.
4. Label the inputs, transformations, destinations, and consumers in both diagrams.
5. Add one validation point and one possible failure to each diagram.
6. Create a comparison table covering transformation location, advantages, trade-offs, and what assumptions your comparison depends on.
7. Recommend an approach for the stated scenario and explain what additional facts could change the recommendation.

### Expected Output

Two labelled workflow diagrams and a short ETL/ELT comparison with a justified, conditional recommendation.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] Which stage is responsible for making data suitable for its intended use?
- [ ] What is the defining sequence difference between ETL and ELT?
- [ ] What assumption most influenced your recommendation?
- [ ] How would you detect an incorrect transformation?

### Documentation Task

Write a concise ETL/ELT comparison that explains one advantage, one trade-off, and one validation point for each workflow.

## Daily Checklist

**Conceptual Understanding**

- [ ] Defined Extract, Transform, and Load.
- [ ] Explained where transformation occurs in ETL and ELT.
- [ ] Described why there is no universal best approach.

**Hands-On Practice**

- [ ] Created and labelled both workflow diagrams.
- [ ] Included a validation point and failure case in each.
- [ ] Connected the recommendation to stated requirements.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Documented assumptions and trade-offs.

## Reference Resources

- [Month 3 course outline](../../../course_plan.md)
- [Week 9 expanded reference](<../../../local/Week 9 - All.md>)
- Review the provided Week 9 architecture examples and note whether transformation occurs before or after loading.

## Next Steps

Tomorrow, decide when a business should process data in scheduled batches and when it needs near-real-time updates.
