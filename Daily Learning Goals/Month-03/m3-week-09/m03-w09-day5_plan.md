# Day 5 — Data Warehouses, Data Lakes, and Data Marts

## Learning Objectives

By the end of the day, you should be able to:

- Explain the purpose of a data warehouse, data lake, and data mart.
- Compare their users, data, structure, and governance needs.
- Explain why an operational database may not meet every analytics need.
- Design and label a basic retail data architecture using the right concepts.

## Conceptual Understanding (2 hours)

Answer each main question and follow-up in the context of a growing retail business.

### 1. Analytical storage

- **Question:** Why might a business store analytical data separately from its operational systems?
  - **Follow-up:** What would happen if reporting workloads compete with order processing?
- **Question:** What is a data warehouse designed to support?
  - **Follow-up:** Why are consistency and curated data useful for recurring reports?
- **Question:** What is a data lake designed to hold?
  - **Follow-up:** What risks appear if raw data is stored without clear ownership or description?
- **Question:** What is a data mart?
  - **Follow-up:** How might it serve a particular department or business topic?

### 2. Compare the options

- **Question:** How do warehouse, lake, and mart differ in purpose and typical users?
  - **Follow-up:** Which may store curated data, raw data, or a focused subset?
- **Question:** Does a data lake automatically make data easy to analyze?
  - **Follow-up:** What organization, quality, and access practices are still needed?
- **Question:** Can an organization use more than one of these storage types?
  - **Follow-up:** How could raw, curated, and department-specific data support different needs?

### 3. Architecture and governance

- **Question:** Where do ingestion and transformation fit between sources and analytical storage?
  - **Follow-up:** What output would a reporting team consume?
- **Question:** What metadata should accompany a dataset?
  - **Follow-up:** How do a clear owner, refresh frequency, and field description help a consumer?
- **Question:** What questions should be answered before selecting a storage approach?
  - **Follow-up:** Which users, data types, refresh needs, governance requirements, and costs matter?

## Hands-On Practice (2 hours)

### Exercise: Design a basic retail analytics architecture

1. Create a comparison matrix for warehouse, lake, and mart covering purpose, data structure, users, governance, and example use.
2. Draw a retail architecture with order, customer, and product sources; an ETL/ELT processing layer; analytical storage; and a reporting consumer.
3. Label which data is raw, prepared, or department-focused; do not assume that a lake, warehouse, and mart must all be present.
4. Add a short note explaining why the chosen storage components fit the stated business need.
5. Identify one data governance risk and one piece of metadata that would help address it.

### Expected Output

A warehouse/lake/mart comparison matrix and a labelled retail architecture diagram.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] Which storage type best fits the stated retail reporting need, and why?
- [ ] What is the difference between a warehouse and a mart?
- [ ] What risk exists when a lake has no ownership or discoverability?
- [ ] Which new requirement might change your architecture?

### Documentation Task

Complete a one-page fundamentals note that summarizes the data journey, ETL/ELT, processing modes, and analytical storage concepts.

## Daily Checklist

**Conceptual Understanding**

- [ ] Explained the purposes of warehouses, lakes, and marts.
- [ ] Compared their likely users, data, and governance needs.
- [ ] Explained why analytical workloads may need separate storage.

**Hands-On Practice**

- [ ] Created a comparison matrix.
- [ ] Drew a labelled retail analytics architecture.
- [ ] Justified each selected component and identified a governance risk.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Completed the Week 9 fundamentals note.

## Reference Resources

- [Month 3 course outline](../../../course_plan.md)
- [Week 9 expanded reference](<../../../local/Week 9 - All.md>)
- Review the warehouse, lake, and mart architecture examples supplied for Week 9.
- Use a trusted introductory architecture reference to verify definitions and record its title in your notes.

## Next Steps

Week 10 introduces Power Query as a repeatable way to import and transform data in Excel.
