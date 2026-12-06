# Day 2 — Conditional Functions and Regional Performance

## Learning Objectives

By the end of the day, you should be able to:

- Explain how a criterion selects records for an analysis.
- Apply `SUMIF`, `COUNTIF`, and `AVERAGEIF` to a regional question.
- Explain when a multiple-criteria formula such as `SUMIFS` is useful.
- Use familiar logical functions to compare results with a supplied business rule.

## Conceptual Understanding (2 hours)

Build on the logical functions from Week 3 and conditional aggregation from Week 4. The goal is to apply them to an analysis, not to memorize every variation.

Answer each main question and follow-up in your own words. Use the regional workbook exercise to test your explanation.

### 1. Criteria and conditional aggregation

- **Question:** What is a criterion in an Excel formula?
  - **Follow-up:** In “total sales for the North region,” which range contains the criterion and what is the criterion value?
- **Question:** What question does `SUMIF` answer?
  - **Follow-up:** How is it different from `SUM`?
- **Question:** When would `COUNTIF` or `AVERAGEIF` answer a different question from `SUMIF`?
  - **Follow-up:** Which one would you use for number of orders? Which for average sales per order?
- **Question:** When is a second criterion useful?
  - **Follow-up:** How would “sales in the North region for Product A” differ from “sales in the North region”?

### 2. Excel syntax and criteria behavior

- **Question:** What is the argument order for `SUMIF`?
  - **Follow-up:** How does the argument order in `SUMIFS` differ, and why is this an easy source of errors?
- **Question:** How do you express a criterion such as “greater than or equal to the target in cell D2”?
  - **Follow-up:** Why does Excel join the comparison operator to a cell reference?
- **Question:** What can cause a conditional formula to return zero unexpectedly?
  - **Follow-up:** Check spelling, spaces, data types, the criteria range, and whether the ranges cover the same rows.

### 3. Business logic: result versus decision

- **Question:** What is the difference between calculating regional sales and classifying the region as “Met target”?
  - **Follow-up:** Which result comes from the data, and which depends on a business rule?
- **Question:** How do `IF`, `AND`, and `OR` help express a rule?
  - **Follow-up:** When must all conditions be true (`AND`)? When is any one condition enough (`OR`)?
- **Question:** Why should a target and its reporting period be supplied or agreed before classification?
  - **Follow-up:** What could go wrong if an analyst invents a target or compares a monthly result with an annual target?

## Hands-On Practice (2 hours)

### Exercise 1: Build a regional summary

1. Create a `Regional Analysis` sheet and list each region once.
2. For every region, calculate total sales, number of records/orders (using the table grain), and average sales per record/order.
3. Begin with a one-criterion formula such as:

   ```excel
   =SUMIF(SalesData[Region],A2,SalesData[Sales])
   ```

4. Use `COUNTIF` and `AVERAGEIF` for the other questions. Record what each formula counts or averages.
5. If the first three calculations are correct, add one two-criterion question using `SUMIFS`, such as sales for a region and one product.

### Exercise 2: Apply and test a supplied rule

1. Use a regional target supplied with the exercise. If there is no real target, label the value as an instructor-provided practice assumption.
2. Add a status column using one `IF` formula to return “Met target” or “Below target”.
3. Test the formula with a value equal to the target and with values above and below it.
4. Filter the source table to one region and compare its visible sales with the formula result.

### Expected Output

A regional comparison table with conditional totals, counts, averages, and a clearly sourced target status.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] Explain the difference between `SUMIF` and `SUMIFS` in your own words.
- [ ] Which exact values or conditions caused your regional formula to include a row?
- [ ] What was one formula error you checked for, and how did you detect it?
- [ ] Why must the target and period be clear before using a status label?

### Documentation Task

Document one regional business question, the formula used to answer it, the criterion or criteria, a validation check, and the source of the target or practice assumption.

## Daily Checklist

**Conceptual Understanding**

- [ ] Explained criteria, conditional aggregation, and the difference between one and multiple criteria.
- [ ] Compared the syntax of `SUMIF` and `SUMIFS`.
- [ ] Distinguished a calculated result from a business classification.

**Hands-On Practice**

- [ ] Built regional sales, count, and average calculations.
- [ ] Tested a conditional formula against filtered source rows.
- [ ] Used only a supplied or clearly labelled practice target.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Documented the formula, criteria, and target source.

## Reference Resources

- [Microsoft Support: SUMIF function](https://support.microsoft.com/en-us/office/sumif-function-169b8c99-c05c-4483-a712-1697a653039b)
- [Microsoft Support: SUMIFS function](https://support.microsoft.com/en-us/office/sumifs-function-c9e748f5-7ea7-455d-9406-611cebce642b)
- [Microsoft Support: COUNTIF function](https://support.microsoft.com/en-us/office/countif-function-e0de10c6-f885-4e71-abb4-1f464816df34)
- [Microsoft Support: IF function](https://support.microsoft.com/en-us/office/if-function-69aed7c9-4e8a-4755-a9bc-aa8bbff73be2)
- Excel Help: review `AVERAGEIF`, `AND`, and `OR` if they are used in your exercise.

## Next Steps

Tomorrow, first total sales by customer and product, then rank those totals. Do not rank individual transaction rows.
