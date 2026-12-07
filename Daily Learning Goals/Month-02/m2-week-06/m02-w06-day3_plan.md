# Day 3 — Ranking and Classification

## Learning Objectives

By the end of the day, you should be able to:

- Explain why ranking is performed on a defined measure.
- Aggregate repeated customer and product records before ranking them.
- Use `RANK.EQ` or Excel sorting to identify top and low performers.
- Interpret ties and describe the limits of a ranking.

## Conceptual Understanding (2 hours)

Answer each main question and follow-up in your own words. Use a customer or product total from the exercise as evidence.

### 1. What a ranking tells you

- **Question:** What does it mean to rank customers or products?
  - **Follow-up:** What must you decide before ranking: the measure, the period, or both?
- **Question:** Why can ranking by sales total give a different result from ranking by order count?
  - **Follow-up:** Which measure answers the business question you were given?
- **Question:** Does the top-ranked item necessarily perform well against a target?
  - **Follow-up:** How could every item rank highly relative to its peers while still missing its target?
- **Question:** Does rank explain why an item performed as it did?
  - **Follow-up:** What extra information would be needed to make a causal claim?

### 2. Aggregate before ranking

- **Question:** Why is it incorrect to rank the raw order rows when the task is to rank customers?
  - **Follow-up:** How many times might one customer appear in the transaction table?
- **Question:** How can `SUMIF` create one total for each customer or product?
  - **Follow-up:** What happens if the same customer is accidentally listed twice in the summary list?
- **Question:** How is sorting a list different from calculating a rank number?
  - **Follow-up:** Which approach makes the top five easiest to read, and which keeps the original list order?

### 3. Excel ranking behavior

- **Question:** What does `RANK.EQ` return?
  - **Follow-up:** What does the optional order argument mean for highest-to-lowest versus lowest-to-highest?
- **Question:** What happens when two totals are equal?
  - **Follow-up:** Why might the next rank number be skipped?
- **Question:** How can a sorted totals list check a `RANK.EQ` result?
  - **Follow-up:** What would you inspect if rank 1 does not match the largest total?

## Hands-On Practice (2 hours)

### Exercise 1: Rank customer sales

1. Create a list of unique customers from the prepared customer list or the supplied workbook.
2. Calculate total sales for each customer with `SUMIF`.
3. Add a rank from highest sales to lowest with `RANK.EQ`. Use the same totals range for every formula.
4. Sort a copy of the totals in descending order and compare the first five entries with the rank results.

### Exercise 2: Rank product sales

1. Repeat the process for products.
2. Identify the top five and lowest-performing products for the selected period.
3. Note any tied totals and confirm how Excel assigned the ranks.
4. Write two observations that state what the data shows without guessing at the cause.

Formula pattern for a customer total:

```excel
=SUMIF(SalesData[Customer],A2,SalesData[Sales])
```

Formula pattern for descending rank:

```excel
=RANK.EQ(B2,$B$2:$B$10,0)
```

Adjust the example range to match the totals list in your workbook.

### Expected Output

Customer and product summary tables showing total sales and rank, plus two evidence-based observations.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] Why did you aggregate customer/product sales before ranking?
- [ ] What measure and period does each ranking represent?
- [ ] How does `RANK.EQ` handle ties in your results?
- [ ] What can a ranking show, and what can it not explain?

### Documentation Task

Write a short note describing how you built one ranking, how you checked it, and one conclusion you can safely draw from it.

## Daily Checklist

**Conceptual Understanding**

- [ ] Explained the measure and period required for a useful ranking.
- [ ] Distinguished a ranking from a target-based classification.
- [ ] Explained how ties affect `RANK.EQ`.

**Hands-On Practice**

- [ ] Aggregated sales by customer before ranking.
- [ ] Aggregated sales by product before ranking.
- [ ] Cross-checked at least one ranking by sorting the totals.

**Reflection and Documentation**

- [ ] Recorded the scope and measure behind each ranking.
- [ ] Wrote observations without claiming unsupported causes.

## Reference Resources

- [Microsoft Support: RANK.EQ function](https://support.microsoft.com/en-us/office/rank-eq-function-284858ce-8ef6-450e-b662-26245be04a40)
- [Microsoft Support: SUMIF function](https://support.microsoft.com/en-us/office/sumif-function-169b8c99-c05c-4483-a712-1697a653039b)
- Excel Help: search for `Sort data in a range or table`.

## Next Steps

Tomorrow, keep the same sales measures but group them by calendar month and quarter.
