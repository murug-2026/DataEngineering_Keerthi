# 📒 Day 5 — Introduction to Business Reporting
## Complete Detailed Explanation & Practical Breakdown

Today's lesson is important because it brings together everything you learned during Week 4.

So far, you have learned:

| Day | Topic | What You Learned |
|---|---|---|
| Day 1 | Data Relationships | Understanding relationships between tables and unique identifiers |
| Day 2 | VLOOKUP & XLOOKUP | Retrieving information from different tables |
| Day 3 | INDEX & MATCH | Advanced and flexible lookup operations |
| Day 4 | SUMIFS, COUNTIFS, AVERAGEIFS | Conditional business calculations |
| **Day 5** | **Business Reporting** | Combining everything into professional business reports |

**The main objective of Day 5:**

Learn how to convert raw Excel data into meaningful business information that helps managers make decisions.

This lesson follows your uploaded Day 5 learning material. Pasted text(2).txt

---

# PART 1 — CONCEPTUAL UNDERSTANDING

# 1. What Is Business Reporting?

## 1.1 Understanding the Concept

Imagine that you work as a Data Analyst for a retail company.

The company sells:
- Electronics
- Furniture
- Accessories
- Office supplies

You receive a dataset containing 1,000 transactions.

Your dataset looks something like this:

### Raw Sales Data

| Order ID | Date | Region | Product | Quantity | Sales |
|---|---|---|---|---:|---:|
| ORD001 | 01-Jan-24 | North | Laptop | 2 | 100000 |
| ORD002 | 02-Jan-24 | South | Mouse | 5 | 2500 |
| ORD003 | 03-Jan-24 | East | Keyboard | 3 | 4500 |
| ORD004 | 04-Jan-24 | West | Monitor | 2 | 30000 |
| ORD005 | 05-Jan-24 | North | Laptop | 1 | 50000 |

This is called **Raw Data**.

It contains individual transactions, but it doesn't immediately tell management:

- Which region generates the highest revenue?
- Which product generates the highest sales?
- How many orders were completed?
- Which products are underperforming?
- Which region needs improvement?

A manager doesn't necessarily want to examine 1,000 individual transactions.

They want answers.

This is where Business Reporting comes into the picture.

### Definition

**Business Reporting is the process of converting raw data into structured, meaningful information that supports business decision-making.**

The process looks like this:

```text
                RAW DATA
                    |
                    |
                    v
             DATA CLEANING
                    |
                    |
                    v
              DATA ANALYSIS
                    |
                    |
                    v
             DATA AGGREGATION
                    |
                    |
                    v
              BUSINESS REPORT
                    |
                    |
                    v
           BUSINESS DECISIONS
```

### Example

Instead of showing 1,000 transactions:

You create this summary:

| Region | Total Sales | Orders |
|---|---:|---:|
| North | ₹4,50,000 | 120 |
| South | ₹3,80,000 | 105 |
| East | ₹2,90,000 | 90 |
| West | ₹5,20,000 | 140 |

Now management can immediately understand regional performance.

**Important distinction:**

- Raw data tells us what happened in individual transactions.
- Analysis tells us what patterns exist in the data.
- Reporting communicates those patterns to decision-makers.

---

# 2. Purpose of Business Reports

Your learning material identifies five major purposes.

Let's understand each one.

## 2.1 Communicate Performance to Stakeholders

### Who are stakeholders?

Stakeholders are individuals or groups interested in the performance of a business.

Examples:

| Stakeholder | Information They Need |
|---|---|
| CEO | Overall business performance |
| Sales Manager | Regional and product sales |
| Marketing Manager | Customer acquisition and sales trends |
| Finance Manager | Revenue and financial performance |
| Operations Manager | Order volume and operational efficiency |

### Example

Suppose your company generates the following revenue:

| Region | Revenue |
|---|---:|
| North | ₹5,00,000 |
| South | ₹3,00,000 |
| East | ₹4,00,000 |
| West | ₹6,00,000 |

The CEO wants to understand overall performance.

The regional sales manager wants to understand individual regional performance.

**The same dataset can produce different reports depending on the audience.**

This is an important principle in business reporting.

## 2.2 Enable Business Decisions Based on Data

Business reports help management make decisions using evidence instead of assumptions.

### Example

Suppose:

| Product | Revenue | Quantity Sold |
|---|---:|---:|
| Laptop | ₹5,00,000 | 10 |
| Mouse | ₹1,00,000 | 200 |
| Keyboard | ₹2,00,000 | 100 |

Management may decide:

- Increase laptop inventory because it generates substantial revenue.
- Introduce mouse bundle offers to increase revenue.
- Review keyboard pricing and marketing strategies.

These decisions are supported by data.

## 2.3 Highlight Problems and Opportunities

Reports help identify:

**Problems:**
- Decreasing revenue.
- Low-performing regions.
- High product returns.
- Declining customer purchases.

**Opportunities:**
- Products with increasing demand.
- Regions with growth potential.
- Customers with high purchasing frequency.
- Opportunities for cross-selling.

### Example

| Region | Sales |
|---|---:|
| North | ₹5,00,000 |
| South | ₹2,00,000 |
| East | ₹4,50,000 |
| West | ₹5,50,000 |

Observation:

South has the lowest revenue.

However, we shouldn't immediately conclude that South is performing poorly.

We need additional information:

- How many customers are in South?
- How many stores operate there?
- What was its previous revenue?
- What was its sales target?

This introduces an important analytical principle:

**Numbers need context before they can support meaningful conclusions.**

## 2.4 Track Progress Toward Goals

Businesses establish targets.

Reports help compare actual performance against those targets.

Example:

| Region | Target | Actual Sales | Achievement |
|---|---:|---:|---:|
| North | ₹5,00,000 | ₹5,50,000 | 110% |
| South | ₹4,00,000 | ₹3,20,000 | 80% |
| East | ₹3,00,000 | ₹3,30,000 | 110% |
| West | ₹6,00,000 | ₹5,40,000 | 90% |

### Formula: Target Achievement %

```excel
=Actual_Sales/Target_Sales
```

For example:

```excel
=550000/500000
```

Result:

```text
110%
```

Interpretation:

North achieved 110% of its sales target.

This means it exceeded its target by 10%.

## 2.5 Provide Accountability and Transparency

Reports help determine whether departments and teams are meeting their responsibilities.

For example:

- Sales teams can track revenue targets.
- Regional managers can monitor regional performance.
- Product managers can monitor product performance.

Reports provide a common source of information for evaluating performance.

---

# 3. Types of Business Reports

Your learning material identifies four major types.

## 3.1 Summary Reports

A summary report provides a high-level overview of business performance.

It contains:
- Important KPIs.
- Aggregated information.
- Major findings.
- Performance highlights.

### Example

| KPI | Value |
|---|---:|
| Total Revenue | ₹25,00,000 |
| Total Orders | 1,000 |
| Total Quantity Sold | 2,500 |
| Average Order Value | ₹2,500 |
| Top Region | West |
| Top Product | Laptop |

### Why use summary reports?

Imagine the CEO has only five minutes to understand business performance.

They don't need 1,000 transactions.

They need the important numbers.

**Use case:** Management meetings and executive presentations.

## 3.2 Detailed Reports

Detailed reports provide deeper information.

Unlike summary reports, they contain more granular data.

Example:

| Order ID | Customer | Product | Region | Quantity | Sales |
|---|---|---|---|---:|---:|
| ORD001 | Customer A | Laptop | North | 2 | 100000 |
| ORD002 | Customer B | Mouse | South | 5 | 2500 |
| ORD003 | Customer C | Keyboard | East | 3 | 4500 |
| ORD004 | Customer D | Monitor | West | 2 | 30000 |

Detailed reports help investigate:

- Individual transactions.
- Customer purchasing behaviour.
- Product-level performance.
- Regional sales patterns.

**Use case:** Operational analysis and transaction investigation.

## 3.3 Dashboards

A dashboard presents important business information visually.

It may contain:

- KPI cards.
- Bar charts.
- Line charts.
- Pie charts.
- Interactive filters.
- Performance indicators.

Example structure:

```text
------------------------------------------------
              RETAIL SALES DASHBOARD
------------------------------------------------

  TOTAL SALES      TOTAL ORDERS      AVERAGE ORDER
  ₹25,00,000       1,000             ₹2,500

------------------------------------------------

  SALES BY REGION

  North     █████████
  South     ██████
  East      ████████
  West      ███████████

------------------------------------------------

  SALES BY PRODUCT

  Laptop       ₹8,00,000
  Monitor      ₹6,00,000
  Keyboard     ₹5,00,000
  Mouse        ₹3,00,000

------------------------------------------------

              MONTHLY SALES TREND
------------------------------------------------
```

**Use case:** Continuous performance monitoring.

## 3.4 Ad-Hoc Reports

Ad-hoc means a report created to answer a specific question or requirement.

It is generally prepared when someone needs information for a particular situation.

### Example

Your manager asks:

"What was the revenue generated by laptops in the North region during January?"

You don't necessarily need to create a complete business report.

You can calculate the answer directly.

```excel
=SUMIFS(
    Sales_Table[Sales],
    Sales_Table[Region],"North",
    Sales_Table[Product],"Laptop",
    Sales_Table[Date],">="&DATE(2024,1,1),
    Sales_Table[Date],"<"&DATE(2024,2,1)
)
```

This produces a specific answer.

### Comparison of Report Types

| Report Type | Purpose | Level of Detail |
|---|---|---|
| Summary Report | Overall performance | Low |
| Detailed Report | Investigate transactions | High |
| Dashboard | Visual monitoring | Medium |
| Ad-Hoc Report | Answer specific questions | Depends on requirement |

---

# 4. What Makes a Good Business Report?

This is one of the most important conceptual sections.

A good business report should have five characteristics:

1. Accuracy
2. Clarity
3. Structure
4. Completeness
5. Usability

Let's break them down.

## 4.1 Accuracy

Accuracy means that the information presented in the report must be correct.

Imagine your actual sales are ₹5,00,000.

But your report displays ₹50,00,000.

This is a serious reporting problem.

### Common causes of inaccurate reports

**1. Incorrect formulas**

```excel
=SUM(B2:B10)
```

But the actual data extends to B1000.

Your formula excludes most transactions.

Correct:

```excel
=SUM(B2:B1000)
```

Better when using Excel Tables:

```excel
=SUM(Sales_Table[Sales_Amount])
```

**2. Duplicate transactions**

Suppose the same order appears twice.

| Order ID | Sales |
|---|---:|
| ORD001 | 5000 |
| ORD001 | 5000 |
| ORD002 | 3000 |

A simple SUM calculates:

```text
₹13,000
```

But actual revenue may be:

```text
₹8,000
```

Duplicate records must be investigated before reporting.

**3. Incorrect data types**

Example:

| Sales |
|---|
| 5000 |
| 3000 |
| "4000" |

If 4000 is stored as text, some calculations may not treat it as a number.

**4. Missing values**

Example:

| Order ID | Sales |
|---|---:|
| ORD001 | 5000 |
| ORD002 | |
| ORD003 | 3000 |

The report should account for missing data appropriately.

### Accuracy checklist

```text
[ ] Verify source data
[ ] Check duplicate records
[ ] Check missing values
[ ] Validate formulas
[ ] Check data types
[ ] Cross-check totals
[ ] Verify calculation logic
```

## 4.2 Clarity

Clarity means that a person should understand your report without requiring extensive explanations.

Consider these two tables.

### Poor Presentation

| A | B | C |
|---|---:|---:|
| N | 500000 | 120 |
| S | 300000 | 100 |
| E | 400000 | 110 |

Problems:

- No meaningful headings.
- Region abbreviations are unclear.
- No currency formatting.
- No explanation of the numbers.

### Professional Presentation

| Region | Total Revenue | Number of Orders |
|---|---:|---:|
| North | ₹5,00,000 | 120 |
| South | ₹3,00,000 | 100 |
| East | ₹4,00,000 | 110 |

Now the information is understandable.

**Rule:** Every column should communicate exactly what it represents.

## 4.3 Structure

Structure means organizing information in a logical sequence.

A report should not randomly display numbers, charts and tables.

A logical sequence is:

```text
1. REPORT TITLE
       |
       v
2. EXECUTIVE SUMMARY
       |
       v
3. KPI SUMMARY
       |
       v
4. REGIONAL ANALYSIS
       |
       v
5. PRODUCT ANALYSIS
       |
       v
6. CUSTOMER ANALYSIS
       |
       v
7. RECOMMENDATIONS
       |
       v
8. APPENDIX
```

Why this sequence?

First, readers understand the overall performance.

Then they explore the details.

Finally, they see the conclusions and recommendations.

## 4.4 Completeness

Completeness means including all information necessary to understand the report.

For example:

```text
Total Revenue: ₹25,00,000
```

This number alone is incomplete.

We should provide:

- Reporting period.
- Currency.
- Data source.
- Calculation methodology.
- Relevant assumptions.

Better presentation:

```text
Total Revenue: ₹25,00,000

Reporting Period: January–December 2024
Currency: Indian Rupees (INR)
Data Source: Retail Sales Transaction Dataset
Calculation: Sum of completed transaction sales
```

This provides context.

## 4.5 Usability

Usability means the report should be easy to navigate, understand and update.

For example:

- Separate sheets for different analyses.
- Clear sheet names.
- Consistent formatting.
- Structured Excel Tables.
- Automatic calculations.
- Appropriate filters.

A report should not require someone to manually rebuild every calculation whenever new data arrives.

---

# 5. Retail Sales Analysis — Understanding KPIs

KPI stands for **Key Performance Indicator**.

A KPI is a measurable value used to evaluate business performance.

Your learning material identifies several important retail KPIs.

Let's understand them individually.

## 5.1 Total Sales (Revenue)

Total sales represent the total monetary value of sales transactions included in the analysis.

Formula:

```excel
=SUM(Sales_Table[Sales_Amount])
```

Example:

| Order ID | Sales |
|---|---:|
| ORD001 | 5000 |
| ORD002 | 3000 |
| ORD003 | 7000 |

Calculation:

```text
5000 + 3000 + 7000 = 15000
```

Total Revenue:

```text
₹15,000
```

## 5.2 Sales by Region

This KPI identifies how much revenue each region generates.

Formula:

```excel
=SUMIFS(
    Sales_Table[Sales_Amount],
    Sales_Table[Region],
    A2
)
```

Explanation:

- `Sales_Table[Sales_Amount]`: Values to add.
- `Sales_Table[Region]`: Region column to evaluate.
- `A2`: Region name to match.

## 5.3 Sales by Product

This identifies the revenue generated by individual products.

```excel
=SUMIFS(
    Sales_Table[Sales_Amount],
    Sales_Table[Product],
    A2
)
```

## 5.4 Sales by Customer Segment

Suppose your customers are divided into:

- Regular
- Premium
- Corporate

Formula:

```excel
=SUMIFS(
    Sales_Table[Sales_Amount],
    Sales_Table[Customer_Segment],
    A2
)
```

This identifies which customer segment contributes the most revenue.

## 5.5 Repeat Customer Rate

Repeat customer rate measures the percentage of customers who purchase more than once during the selected reporting period.

Conceptual formula:

```text
Repeat Customer Rate =
(Number of Repeat Customers / Total Unique Customers) × 100
```

Example:

- Total unique customers = 200.
- Customers who purchased more than once = 80.

Calculation:

```text
(80 / 200) × 100 = 40%
```

Repeat Customer Rate:

```text
40%
```

Important: Count unique customers, not transaction rows.

## 5.6 Average Transaction Value

Average transaction value measures the average revenue generated per transaction.

Formula:

```text
Average Transaction Value =
Total Revenue / Number of Transactions
```

Example:

- Total revenue = ₹5,00,000.
- Total transactions = 200.

```text
500000 / 200 = 2500
```

Average Transaction Value:

```text
₹2,500
```

Excel:

```excel
=SUM(Sales_Table[Sales_Amount])/COUNTA(Sales_Table[Order_ID])
```

This assumes each row represents one transaction.

## 5.7 Growth Trends

Growth trends help businesses understand how performance changes over time.

Formula:

```text
Growth Rate =
((Current Period - Previous Period) / Previous Period) × 100
```

Example:

| Month | Revenue |
|---|---:|
| January | ₹1,00,000 |
| February | ₹1,20,000 |

Calculation:

```text
((120000 - 100000) / 100000) × 100
```

Result:

```text
20%
```

Revenue increased by 20%.

Excel:

```excel
=(B3-B2)/B2
```

Format the result as a percentage.

## 5.8 Top-Performing Products

This identifies products that generate the highest revenue or sales volume.

Example:

| Product | Revenue |
|---|---:|
| Laptop | ₹5,00,000 |
| Monitor | ₹3,00,000 |
| Keyboard | ₹2,00,000 |
| Mouse | ₹1,00,000 |

Laptop is the top-performing product by revenue.

However, remember:

**Top revenue does not always mean top sales volume.**

A product may generate high revenue because of its high price, even if it sells fewer units.

---

# 6. Analysis Dimensions

A dimension is a category or attribute used to organize and analyze data.

Your material identifies four important dimensions.

## 6.1 Geographic Dimension

Analyzes sales according to location.

Examples:

- Region
- State
- City
- Store
- Territory

Example:

| Region | Sales |
|---|---:|
| North | ₹5,00,000 |
| South | ₹3,00,000 |

Business question:

Which geographical area generates the highest revenue?

## 6.2 Product Dimension

Analyzes business performance based on products.

Examples:

- Product
- Category
- Brand
- Item

Example:

| Product | Category | Sales |
|---|---|---:|
| Laptop | Electronics | ₹5,00,000 |
| Mouse | Accessories | ₹1,00,000 |
| Chair | Furniture | ₹2,00,000 |

Business question:

Which product category contributes the highest revenue?

## 6.3 Customer Dimension

Analyzes customer-related information.

Examples:

- Customer ID
- Customer name
- Customer segment
- Loyalty status
- Acquisition date

Business question:

Which customer segment generates the most revenue?

## 6.4 Time Dimension

Analyzes business performance across time.

Examples:

- Daily
- Weekly
- Monthly
- Quarterly
- Yearly

Business question:

Is revenue increasing or decreasing over time?

### Understanding Dimensions Together

Suppose your manager asks:

"What is the total laptop revenue generated in the North region during January?"

This question combines three dimensions:

```text
Geographic Dimension = North

Product Dimension = Laptop

Time Dimension = January
```

Excel formula:

```excel
=SUMIFS(
    Sales_Table[Sales_Amount],
    Sales_Table[Region],"North",
    Sales_Table[Product],"Laptop",
    Sales_Table[Order_Date],">="&DATE(2024,1,1),
    Sales_Table[Order_Date],"<"&DATE(2024,2,1)
)
```

This is a practical example of multidimensional business analysis.

---

# 7. Report Layout Best Practices

Your learning material provides six sections for a professional business report.

Let's understand how to build each one.

## 7.1 Title Section

The title section introduces the report.

It should contain:

- Report name.
- Reporting period.
- Prepared by.
- Preparation date.

Example:

```text
========================================

         RETAIL SALES ANALYSIS

========================================

Reporting Period: January–December 2024

Prepared By: Data Analyst

Date Prepared: 18 December 2026

========================================
```

Why is this important?

Imagine someone receives your report three months later.

They should immediately understand what period the report covers.

## 7.2 Executive Summary

An executive summary provides the most important findings.

It should generally contain 3–5 important points.

Example:

```text
EXECUTIVE SUMMARY

1. Total revenue reached ₹25,00,000
   during the reporting period.

2. The West region generated the highest
   revenue among all regions.

3. Electronics contributed the largest
   share of total revenue.

4. Laptop was the top-performing product
   based on revenue.

5. The South region requires further
   performance investigation.
```

Notice something important.

An executive summary doesn't explain every calculation.

It communicates the findings.

## 7.3 Summary Tables

Summary tables present aggregated information.

Example:

| Region | Revenue | Orders | Average Order Value |
|---|---:|---:|---:|
| North | ₹5,00,000 | 120 | ₹4,167 |
| South | ₹3,00,000 | 100 | ₹3,000 |
| East | ₹4,00,000 | 110 | ₹3,636 |
| West | ₹6,00,000 | 140 | ₹4,286 |

These values can be calculated using:

```excel
=SUMIFS(Sales_Table[Sales_Amount],Sales_Table[Region],A2)
```

```excel
=COUNTIFS(Sales_Table[Region],A2)
```

```excel
=IFERROR(B2/C2,0)
```

Where:

- B2 = Regional Revenue.
- C2 = Regional Order Count.

## 7.4 Detailed Analysis

Detailed analysis explains the numbers shown in summary tables.

For example:

Summary:

```text
West Region Revenue = ₹6,00,000
```

Detailed analysis:

- Which products contributed to the revenue?
- Which customer segments generated the sales?
- Which months performed best?
- How many orders were completed?

This section helps investigate the reasons behind the results.

## 7.5 Visual Dashboards

Visual dashboards make numerical information easier to interpret.

Common charts:

| Chart | Purpose |
|---|---|
| Bar Chart | Compare regions or products |
| Column Chart | Compare categories |
| Line Chart | Analyze trends over time |
| Pie Chart | Show contribution to total |
| Stacked Column | Compare multiple categories |
| KPI Cards | Display important metrics |

Example:

```text
Revenue by Region

North  █████████
South  █████
East   ███████
West   ███████████
```

## 7.6 Appendix

An appendix contains additional supporting information.

Examples:

- Transaction-level data.
- Data dictionary.
- Formula documentation.
- Data source information.
- Calculation assumptions.

The appendix should provide additional information without overcrowding the main report.

---

# 8. Formatting for Clarity

Professional formatting is not just about making an Excel sheet attractive.

It helps readers understand information more quickly.

## 8.1 Clear Headers

Use descriptive column headings.

Bad:

| A | B | C |
|---|---|---|

Good:

| Region | Total Revenue | Order Count |
|---|---:|---:|

Recommended formatting:

- Bold headings.
- Larger font size.
- Consistent background.
- Clear alignment.

## 8.2 Consistent Number Formatting

Consider:

```text
5000000
5000000.00
5,000,000
₹50,00,000
```

All represent the same numerical value, but their presentation differs.

For Indian business reports, currency formatting can be:

```text
₹50,00,000
```

For percentages:

```text
0.25 → 25%
```

For averages:

```text
2500.4567 → ₹2,500.46
```

Use appropriate decimal places.

## 8.3 Colour Highlighting

Use colours to communicate performance.

Example:

| Region | Target Achievement | Status |
|---|---:|---|
| North | 110% | Green |
| South | 75% | Red |
| East | 95% | Yellow |
| West | 105% | Green |

Possible interpretation:

```text
Green  = Target achieved or exceeded

Yellow = Near target

Red    = Below target
```

These thresholds should be defined by the business.

## 8.4 Proper Alignment

Recommended alignment:

| Data Type | Alignment |
|---|---|
| Text | Left |
| Numbers | Right |
| Dates | Consistent |
| Headers | Consistent |
| Percentages | Right |

## 8.5 White Space

White space refers to empty space between sections.

Avoid placing all tables directly beside each other without separation.

Use:

- Blank rows between sections.
- Appropriate column widths.
- Clear headings.
- Consistent spacing.

**8.6 Consistent Fonts**

Use a consistent font throughout the workbook.

For example:

```text
Report Title: 18–22 pt

Section Heading: 13–15 pt

Table Header: 11–12 pt

Table Data: 10–11 pt
```

Avoid unnecessary font variations.

**9. Common Business Reporting Mistakes**

Your material identifies five common mistakes.

**Mistake 1 — Showing Raw Data Only**

**Problem**

A report contains hundreds or thousands of transaction records without summarization.

The reader has to manually analyze everything.

**Solution**

Create:

- KPI summaries.
- Regional summaries.
- Product summaries.
- Customer summaries.
- Charts.

**Mistake 2 — No Clear Title or Dates**

**Problem**

The reader cannot determine the reporting period.

**Solution**

Include:

```text
Report Name
Reporting Period
Prepared Date
Data Source
```

**Mistake 3 — Formulas Without Documentation**

**Problem**

Another analyst cannot understand how the reported numbers were calculated.

**Solution**

Document important formulas.

Example:

```text
METRIC: Total Revenue

FORMULA:

=SUM(Sales_Table[Sales_Amount])

EXPLANATION:

Calculates the sum of all sales amounts
included in the Sales_Table.
```

**Mistake 4 — Too Many Dimensions at Once**

**Problem**

Imagine creating a single table containing:

- Region
- Product
- Category
- Customer
- Segment
- Month
- Quarter
- Year
- Revenue
- Quantity
- Orders

This can become difficult to understand.

**Solution**

Separate the analysis.

```text
Regional Analysis
       |
       v
Product Analysis
       |
       v
Customer Analysis
       |
       v
Time Analysis
```

**Mistake 5 — Absolute Numbers Without Context**

**Problem**

Your report says:

```text
Revenue = ₹5,00,000
```

But is this good or bad?

We don't know.

**Solution**

Compare with:

- Previous month.
- Previous year.
- Sales target.
- Industry benchmark, if available.

Example:

| Metric | Previous Month | Current Month | Growth |
|---|---:|---:|---:|
| Revenue | ₹4,00,000 | ₹5,00,000 | 25% |

Now the number has context.

**10. How Lookup and Conditional Functions Support Reporting**

This is where your previous four days become important.

You are now going to combine the functions you learned.

**10.1 VLOOKUP and XLOOKUP in Reporting**

Imagine you have two tables.

**Table 1 — Sales Data**

| Order ID | Customer ID | Product ID | Sales |
|---|---|---|---:|
| ORD001 | C001 | P001 | 50000 |
| ORD002 | C002 | P002 | 25000 |
| ORD003 | C003 | P003 | 15000 |

**Table 2 — Customer Master**

| Customer ID | Customer Name |
|---|---|
| C001 | Arun |
| C002 | Kumar |
| C003 | Ravi |

The sales table contains Customer IDs, but management wants customer names.

You need to retrieve customer information.

**Using XLOOKUP**

```excel
=XLOOKUP(
    B2,
    Customer_Table[Customer ID],
    Customer_Table[Customer Name],
    "Not Found"
)
```

Breakdown:

```text
B2
 |
 v
Customer ID that needs to be searched

Customer_Table[Customer ID]
 |
 v
Column where Excel searches for the ID

Customer_Table[Customer Name]
 |
 v
Column from which Excel retrieves the name

"Not Found"
 |
 v
Message displayed if no matching ID exists
```

Result:

| Order ID | Customer ID | Customer Name |
|---|---|---|
| ORD001 | C001 | Arun |
| ORD002 | C002 | Kumar |
| ORD003 | C003 | Ravi |

**Business value:** Lookup functions enrich raw transaction data with meaningful information.

Other applications:

- Retrieve product descriptions.
- Retrieve regional information.
- Retrieve customer segments.
- Retrieve product categories.

**10.2 INDEX + MATCH in Reporting**

INDEX and MATCH are useful when you need flexible lookup operations.

Example:

```excel
=INDEX(
    Customer_Table[Customer Name],
    MATCH(
        B2,
        Customer_Table[Customer ID],
        0
    )
)
```

Understanding the calculation:

**Step 1 — MATCH**

```excel
=MATCH(B2,Customer_Table[Customer ID],0)
```

Suppose B2 contains:

```text
C002
```

MATCH returns:

```text
2
```

Because C002 is the second entry in the Customer ID column.

**Step 2 — INDEX**

```excel
=INDEX(Customer_Table[Customer Name],2)
```

INDEX retrieves the second value:

```text
Kumar
```

**Final Result**

```text
Kumar
```

Why use INDEX + MATCH?

- Flexible lookup direction.
- Separate lookup and return columns.
- Useful for more complex reporting layouts.

**10.3 SUMIFS in Reporting**

SUMIFS calculates the total of values that satisfy multiple conditions.

Suppose you need:

**Total sales generated by the North region for laptops.**

Formula:

```excel
=SUMIFS(
    Sales_Table[Sales_Amount],
    Sales_Table[Region],"North",
    Sales_Table[Product],"Laptop"
)
```

Understanding the formula:

| Argument | Meaning |
|---|---|
| Sales_Table[Sales_Amount] | Values to sum |
| Sales_Table[Region] | First condition column |
| "North" | First condition |
| Sales_Table[Product] | Second condition column |
| "Laptop" | Second condition |

Excel evaluates both conditions.

Only rows satisfying both conditions contribute to the total.

**10.4 COUNTIFS in Reporting**

COUNTIFS counts the number of records satisfying multiple conditions.

Example:

How many laptop orders were generated in North?

```excel
=COUNTIFS(
    Sales_Table[Region],"North",
    Sales_Table[Product],"Laptop"
)
```

**10.5 AVERAGEIFS in Reporting**

AVERAGEIFS calculates the average of values satisfying specified conditions.

Example:

Average laptop sales in North:

```excel
=AVERAGEIFS(
    Sales_Table[Sales_Amount],
    Sales_Table[Region],"North",
    Sales_Table[Product],"Laptop"
)
```

If no records satisfy the conditions, Excel may return `#DIV/0!`.

To handle this:

```excel
=IFERROR(
    AVERAGEIFS(
        Sales_Table[Sales_Amount],
        Sales_Table[Region],"North",
        Sales_Table[Product],"Laptop"
    ),
    0
)
```

This displays zero instead of the error.

However, remember that zero and no available data are not necessarily the same thing. Depending on the report, `"No Data"` may be more appropriate.

**11. Building a Professional Retail Sales Analysis Workbook**

Now we move from theory to practical implementation.

Your learning material requires a workbook containing five analytical sheets, together with documentation.

We will build it step by step.

**Workbook Structure**

Create the following sheets:

```text
Retail_Sales_Analysis.xlsx
        |
        |
        |------ 1. Summary Dashboard
        |
        |------ 2. Regional Analysis
        |
        |------ 3. Product Analysis
        |
        |------ 4. Customer Analysis
        |
        |------ 5. Raw Data with Lookups
        |
        |------ 6. Methodology
        |
        |------ 7. Report Summary
```

The first five sheets are the analytical workbook.

The final two sheets document the work.

**12. Sheet 1 — Summary Dashboard**

This is the main page of your workbook.

It should provide an overview of the entire business.

According to your learning material:

1. KPI Summary.
2. Sales by Region.
3. Sales by Product.
4. Top Customers.
5. Key Insights.
6. Professional Formatting.

**12.1 KPI Summary**

Create the following table:

| KPI | Formula |
|---|---|
| Total Sales | SUM |
| Total Orders | COUNT/COUNTA |
| Average Order Value | Total Sales / Total Orders |

**Total Sales**

```excel
=SUM(Sales_Table[Sales_Amount])
```

Explanation:

Adds all sales amounts.

**Total Orders**

```excel
=COUNTA(Sales_Table[Order_ID])
```

Explanation:

Counts the non-empty Order IDs.

Important: This assumes each row represents one order. If the dataset has multiple rows per order, use a distinct order count instead.

**Average Order Value**

```excel
=IFERROR(
    B2/B3,
    0
)
```

Assuming:

```text
B2 = Total Sales

B3 = Total Orders
```

**12.2 Sales by Region**

Create:

| Region | Total Sales | Total Orders | Average Order Value |
|---|---:|---:|---:|
| North | Formula | Formula | Formula |
| South | Formula | Formula | Formula |
| East | Formula | Formula | Formula |
| West | Formula | Formula | Formula |

**Total Sales**

```excel
=SUMIFS(
    Sales_Table[Sales_Amount],
    Sales_Table[Region],
    A10
)
```

**Total Orders**

```excel
=COUNTIFS(
    Sales_Table[Region],
    A10
)
```

**Average Order Value**

```excel
=IFERROR(
    B10/C10,
    0
)
```

Drag the formulas down.

**12.3 Sales by Product**

Create:

| Product | Total Revenue | Quantity Sold | Order Count |
|---|---:|---:|---:|
| Laptop | Formula | Formula | Formula |
| Mouse | Formula | Formula | Formula |
| Keyboard | Formula | Formula | Formula |
| Monitor | Formula | Formula | Formula |

**Total Revenue**

```excel
=SUMIFS(
    Sales_Table[Sales_Amount],
    Sales_Table[Product],
    A20
)
```

**Quantity Sold**

```excel
=SUMIFS(
    Sales_Table[Quantity],
    Sales_Table[Product],
    A20
)
```

**Order Count**

```excel
=COUNTIFS(
    Sales_Table[Product],
    A20
)
```

**12.4 Top Customers**

Create a table:

| Customer ID | Customer Name | Total Purchases |
|---|---|---:|
| C001 | Arun | ₹50,000 |
| C002 | Kumar | ₹45,000 |
| C003 | Ravi | ₹40,000 |

Formula:

```excel
=SUMIFS(
    Sales_Table[Sales_Amount],
    Sales_Table[Customer_ID],
    A30
)
```

Retrieve customer names:

```excel
=XLOOKUP(
    A30,
    Customer_Table[Customer_ID],
    Customer_Table[Customer_Name],
    "Not Found"
)
```

Sort the total purchases from largest to smallest.

The customers with the highest purchase value appear at the top.

If you have Excel 365, you can also use:

```excel
=SORT(A30:C100,3,-1)
```

This sorts the table by its third column in descending order.

This section should contain meaningful observations.

Example:

```text
KEY BUSINESS INSIGHTS

1. West generated the highest regional revenue.

2. Electronics contributed the largest share
   of total revenue.

3. Laptop was the highest revenue-generating product.

4. The South region had the lowest revenue.

5. The top five customers contributed a
   significant portion of total sales.
```

Important:

Do not copy these observations without checking your actual dataset.

Insights must come from your calculations.

**13. Sheet 2 — Regional Analysis**

This sheet focuses entirely on geographical performance.


- Regional revenue.
- Order count.
- Average order value.
- Performance versus target, if available.
- Trend comparison, if available.
- Conditional formatting.

**13.1 Regional Performance Table**

| Region | Revenue | Orders | Average Order Value |
|---|---:|---:|---:|
| North | Formula | Formula | Formula |
| South | Formula | Formula | Formula |
| East | Formula | Formula | Formula |
| West | Formula | Formula | Formula |

Use the formulas from the previous section.

**13.2 Performance vs Target**

Suppose you have a target table:

| Region | Target |
|---|---:|
| North | 500000 |
| South | 400000 |
| East | 350000 |
| West | 600000 |

Create:

| Region | Target | Actual | Achievement |
|---|---:|---:|---:|
| North | 500000 | 550000 | 110% |
| South | 400000 | 300000 | 75% |

Formula:

```excel
=IFERROR(C2/B2,0)
```

Where:

```text
C2 = Actual Revenue

B2 = Target Revenue
```

**13.3 Conditional Formatting**

Conditional formatting automatically changes cell formatting depending on a specified condition.

Example:

```text
Achievement >= 100%  → Green

Achievement >= 90%   → Yellow

Achievement < 90%    → Red
```

In Excel:

1. Select the Achievement column.
2. Open Home.
3. Select Conditional Formatting.
4. Choose New Rule.
5. Select Format only cells that contain.
6. Set the required conditions.
7. Assign appropriate colours.

This makes regional performance easier to identify.

**13.4 Trend Comparison**

If your dataset contains multiple periods, compare revenue over time.

Example:

| Region | Previous Month | Current Month | Growth |
|---|---:|---:|---:|
| North | 100000 | 120000 | 20% |
| South | 90000 | 80000 | -11.11% |

Formula:

```excel
=IFERROR(
    (C2-B2)/B2,
    0
)
```

Interpretation:

- Positive percentage = Revenue increased.
- Negative percentage = Revenue decreased.
- Zero = No change.


**14. Sheet 3 — Product Analysis**

This sheet focuses on individual product performance.

- Revenue by product.
- Quantity sold.
- Customer count.
- Product descriptions.
- Top performers.
- Bottom performers.

**14.1 Product Performance Table**

| Product ID | Product Name | Revenue | Quantity Sold | Customer Count |
|---|---|---:|---:|---:|
| P001 | Laptop | Formula | Formula | Formula |
| P002 | Mouse | Formula | Formula | Formula |
| P003 | Keyboard | Formula | Formula | Formula |

**14.2 Retrieve Product Descriptions**

Suppose you have:

**Product Master**

| Product ID | Product Name | Description |
|---|---|---|
| P001 | Laptop | Portable computer |
| P002 | Mouse | Computer input device |
| P003 | Keyboard | Computer typing device |

Use XLOOKUP:

```excel
=XLOOKUP(
    A2,
    Product_Table[Product_ID],
    Product_Table[Description],
    "Not Found"
)
```

This retrieves product descriptions using Product ID.

**14.3 Revenue by Product**

```excel
=SUMIFS(
    Sales_Table[Sales_Amount],
    Sales_Table[Product_ID],
    A2
)
```

**14.4 Quantity Sold**

```excel
=SUMIFS(
    Sales_Table[Quantity],
    Sales_Table[Product_ID],
    A2
)
```

**14.5 Customer Count**

If you need the number of unique customers who purchased each product, use:

```excel
=IFERROR(
    ROWS(
        UNIQUE(
            FILTER(
                Sales_Table[Customer_ID],
                Sales_Table[Product_ID]=A2
            )
        )
    ),
    0
)
```

Explanation:

```text
FILTER
   |
   v
Retrieves customer IDs for the selected product.

UNIQUE
   |
   v
Removes duplicate customer IDs.

ROWS
   |
   v
Counts the remaining unique customers.
```

This requires a version of Excel supporting FILTER and UNIQUE.

**14.6 Identify Top and Bottom Products**

For top revenue:

```excel
=MAX(C2:C20)
```

For lowest revenue:

```excel
=MIN(C2:C20)
```

Retrieve the product name:

```excel
=XLOOKUP(
    MAX(C2:C20),
    C2:C20,
    B2:B20
)
```

For the lowest:

```excel
=XLOOKUP(
    MIN(C2:C20),
    C2:C20,
    B2:B20
)
```

Note: If multiple products share the same maximum or minimum revenue, XLOOKUP returns the first match.

**15. Sheet 4 — Customer Analysis**

This sheet focuses on customer behaviour and purchasing patterns.

For each customer:

- Customer name.
- Total purchases.
- Order count.
- Average transaction.
- Last purchase date.
- Spending segment.

**15.1 Customer Lookup**

Create:

| Customer ID | Customer Name |
|---|---|
| C001 | Arun |
| C002 | Kumar |
| C003 | Ravi |

Formula:

```excel
=XLOOKUP(
    A2,
    Customer_Table[Customer_ID],
    Customer_Table[Customer_Name],
    "Not Found"
)
```

**15.2 Total Purchases**

```excel
=SUMIFS(
    Sales_Table[Sales_Amount],
    Sales_Table[Customer_ID],
    A2
)
```

**15.3 Order Count**

```excel
=COUNTIFS(
    Sales_Table[Customer_ID],
    A2
)
```

Again, this assumes one row per order.

**15.4 Average Transaction**

```excel
=IFERROR(
    C2/D2,
    0
)
```

Where:

```text
C2 = Total Purchases

D2 = Order Count
```

**15.5 Last Purchase Date## 

If your Excel version supports MAXIFS:

```excel
=MAXIFS(
    Sales_Table[Order_Date],
    Sales_Table[Customer_ID],
    A2
)
```

This retrieves the most recent purchase date for the selected customer.

**15.6 Segment Customers by Spending Level**

Suppose your company uses these spending categories:

| Total Purchases | Segment |
|---|---|
| Above ₹50,000 | High Value |
| ₹20,000–₹50,000 | Medium Value |
| Below ₹20,000 | Low Value |

Formula:

```excel
=IFS(
    C2>50000,"High Value",
    C2>=20000,"Medium Value",
    C2<20000,"Low Value"
)
```

If IFS is unavailable in your Excel version, use nested IF:

```excel
=IF(
    C2>50000,
    "High Value",
    IF(
        C2>=20000,
        "Medium Value",
        "Low Value"
    )
)
```

These spending thresholds are illustrative business rules, not universal standards.

**16. Sheet 5 — Raw Data with Lookups**

This sheet contains the original transaction data enriched with additional information.

The objective is to combine raw transaction records with master data.

**Original Sales Data**

| Order ID | Customer ID | Product ID | Region ID | Sales |
|---|---|---|---|---:|
| ORD001 | C001 | P001 | R001 | 50000 |
| ORD002 | C002 | P002 | R002 | 25000 |

**Customer Master**

| Customer ID | Customer Name |
|---|---|
| C001 | Arun |
| C002 | Kumar |

**Product Master**

| Product ID | Product Name |
|---|---|
| P001 | Laptop |
| P002 | Mouse |

**Region Master**

| Region ID | Region |
|---|---|
| R001 | North |
| R002 | South |

**Enriched Sales Data**

| Order ID | Customer ID | Customer Name | Product ID | Product Name | Region |
|---|---|---|---|---|---|
| ORD001 | C001 | Arun | P001 | Laptop | North |
| ORD002 | C002 | Kumar | P002 | Mouse | South |

Now you can use:

**Customer Name**

```excel
=XLOOKUP(
    [@[Customer ID]],
    Customer_Table[Customer_ID],
    Customer_Table[Customer_Name],
    "Not Found"
)
```

**Product Name**

```excel
=XLOOKUP(
    [@[Product ID]],
    Product_Table[Product_ID],
    Product_Table[Product_Name],
    "Not Found"
)
```

**Region**

```excel
=XLOOKUP(
    [@[Region ID]],
    Region_Table[Region_ID],
    Region_Table[Region],
    "Not Found"
)
```

This is called data enrichment.

**Why is it important?**

Raw transaction data often contains IDs rather than descriptive information.

Lookup functions help convert those IDs into meaningful business attributes.

**17. Create a Title Page / Overview**

Your workbook should have a professional overview.

Example:

```text
=============================================

             RETAIL SALES ANALYSIS

=============================================

REPORTING PERIOD:

January 2024 – December 2024

PREPARED BY:

Data Analyst

DATE PREPARED:

18 December 2026

---------------------------------------------

KEY FINDINGS

1. Total revenue generated during the period.

2. Highest revenue-generating region.

3. Highest revenue-generating product.

4. Customer purchasing patterns.

5. Important business opportunities.

---------------------------------------------

WORKBOOK NAVIGATION

1. Summary Dashboard
2. Regional Analysis
3. Product Analysis
4. Customer Analysis
5. Raw Data with Lookups
6. Methodology
7. Report Summary

=============================================
```

Replace the illustrative information with your actual findings.

**18. Create a Methodology Sheet**

This is an important part of professional reporting.

Methodology explains how you conducted your analysis.

It allows another analyst to understand and reproduce your calculations.

**18.1 Data Source Information**

Example:

| Attribute | Description |
|---|---|
| Dataset | Retail Sales Dataset |
| Source | Provided transaction workbook |
| Data Type | Transaction-level sales |
| Format | Excel |
| Reporting Period | January–December 2024 |

**18.2 Date Range Covered**

```text
Start Date: 01-Jan-2024

End Date: 31-Dec-2024
```

**18.3 Key Assumptions**

Example:

```text
1. Each transaction row represents one order.

2. Revenue is calculated using the
   Sales Amount column.

3. Cancelled transactions are excluded
   if the report measures completed sales.

4. Missing customer information is
   classified as unavailable.

5. All revenue values are reported
   in Indian Rupees.
```

These are example assumptions. Only document assumptions that actually apply to your dataset.

**18.4 Formulas Used**


| Metric | Formula | Purpose |
|---|---|---|
| Total Revenue | SUM | Calculates total revenue |
| Regional Revenue | SUMIFS | Calculates revenue by region |
| Order Count | COUNTIFS | Counts matching orders |
| Average Order Value | Revenue / Orders | Calculates average transaction value |
| Customer Name | XLOOKUP | Retrieves customer information |
| Product Description | INDEX + MATCH / XLOOKUP | Retrieves product information |

