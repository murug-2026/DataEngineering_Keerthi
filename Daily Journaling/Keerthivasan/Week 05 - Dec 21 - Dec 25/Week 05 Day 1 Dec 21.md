

**MODULE 1 — INTRODUCTION TO DATA QUALITY**

**1.1 What is Data?**

Data refers to raw facts, figures, observations, and information collected from different sources.

Examples:

| Customer ID | Customer Name | Age | City | Purchase Amount |
|---|---|---:|---|---:|
| C101 | John | 25 | New York | 500 |
| C102 | David | 32 | California | 750 |
| C103 | Sarah | 28 | Texas | 900 |

The above information represents customer and transaction data.

**1.2 What is Data Quality?**

Data quality refers to the degree to which data is suitable for its intended business purpose.

In simple terms:

**Data Quality = How reliable, correct, complete, and useful the data is.**

For example:

A company maintains customer information.

| Customer ID | Customer Name | Age |
|---|---|---:|
| C101 | John | 25 |
| C102 | David | 250 |
| C103 | Sarah | 28 |

The second record contains an age of 250.

This value is suspicious because it does not reasonably represent a customer's age.

However, identifying a suspicious value does not automatically prove it is inaccurate. We need to compare it against reliable real-world information.

**1.3 Why Does Data Quality Matter?**

Consider an organization that maintains 100,000 sales transactions.

If a significant number of records contain incorrect prices, quantities, or revenue values, the organization may experience:

- Incorrect revenue reporting.
- Wrong profit calculations.
- Poor business decisions.
- Financial losses.
- Customer dissatisfaction.
- Compliance problems.

**Real Business Example:**

A product actually costs ₹1,000.

However, the database stores its price as ₹100.

If the company sells 500 units:

Actual Revenue:
₹1,000 × 500 = ₹5,00,000

Recorded Revenue:
₹100 × 500 = ₹50,000

Revenue difference:
₹4,50,000

This demonstrates how inaccurate data can affect business reporting.

**MODULE 2 — DIMENSIONS OF DATA QUALITY**

**Duration: 35 Minutes**

Organizations evaluate data quality using different dimensions.

The six commonly used dimensions are:

1. Accuracy
2. Completeness
3. Consistency
4. Validity
5. Timeliness
6. Uniqueness

**2.1 Accuracy**

Definition:

Data accurately represents the real-world value.

Example:

Actual customer age = 25

Recorded customer age = 35

Result: Inaccurate.

**2.2 Completeness**

Definition:

All required data values are available.

Example:

| Customer ID | Name | Email |
|---|---|---|
| C101 | John | john@email.com |
| C102 | David | |

The second customer's email is missing.

Result: Incomplete, assuming email is mandatory.

**2.3 Consistency**

Definition:

Data should not contradict itself across different records, systems, or representations.

Example:

Customer Master:

| Customer ID | City |
|---|---|
| C101 | Chennai |

Sales Database:

| Customer ID | City |
|---|---|
| C101 | Mumbai |

The same customer has different city values.

Result: Potential inconsistency.

**2.4 Validity**

Definition:

Data must follow predefined business rules, formats, and permitted values.

Example:

Allowed Gender Values:
- Male
- Female
- Other

Recorded Value:
- Unknown123

Result: Invalid according to the defined rule.

**2.5 Timeliness**

Definition:

Data must be available and updated when required.

Example:

A sales dashboard displays yesterday's inventory instead of the latest available inventory.

Result: Potential timeliness issue.

**2.6 Uniqueness**

Definition:

Each record that is supposed to represent a unique entity should not be duplicated.

Example:

| Customer ID | Customer Name |
|---|---|
| C101 | John |
| C102 | David |
| C101 | John |

Customer C101 appears twice.

Result: Potential duplicate.

**Comparison Table**

| Dimension | Main Question | Example |
|---|---|---|
| Accuracy | Is it correct? | Wrong customer age |
| Completeness | Is anything missing? | Missing email |
| Consistency | Does it agree everywhere? | Different customer cities |
| Validity | Does it follow rules? | Invalid date format |
| Timeliness | Is it up to date? | Outdated inventory |
| Uniqueness | Is it duplicated? | Duplicate customer ID |

**Important Learning Point**

A value can be valid but inaccurate.

Example:

Actual customer age = 25

Recorded customer age = 35

The value 35 is:
- Valid because it falls within the permitted age range.
- Inaccurate because it does not represent the customer's actual age.

Remember this distinction.

**MODULE 3 — UNDERSTANDING ACCURACY**

**3.1 Definition of Accuracy**

Accuracy measures whether a recorded data value correctly represents the corresponding real-world value.

For example:

| Field | Actual Value | Recorded Value | Result |
|---|---:|---:|---|
| Age | 25 | 25 | Accurate |
| Age | 35 | 50 | Inaccurate |
| Price | 500 | 500 | Accurate |
| Price | 750 | 700 | Inaccurate |
| Quantity | 10 | 15 | Inaccurate |

**3.2 What Makes Data Inaccurate?**

Consider a sales transaction:

| Order ID | Unit Price | Quantity | Revenue |
|---|---:|---:|---:|
| O101 | 100 | 5 | 500 |
| O102 | 200 | 3 | 900 |
| O103 | 150 | 4 | 600 |

Let's investigate the records.

Order O101:

100 × 5 = 500

Recorded Revenue = 500

Result: Correct calculation.

Order O102:

200 × 3 = 600

Recorded Revenue = 900

Result: Incorrect calculation.

Order O103:

150 × 4 = 600

Recorded Revenue = 600

Result: Correct calculation.

We identified one suspicious revenue value.

**3.3 Accuracy vs Validity**

This is one of the most important concepts in data quality.

| Accuracy | Validity |
|---|---|
| Measures correctness against reality. | Measures compliance with defined rules. |
| Requires reliable reference information. | Requires predefined validation rules. |
| A value can be valid but inaccurate. | A value can be invalid even if it happens to be correct in reality. |

Example:

Actual unit price = ₹500.

Recorded unit price = ₹450.

Business rule: Unit price must be greater than zero.

The recorded price is:
- Valid: Yes.
- Accurate: No.

Another example:

Actual customer age = 25.

Recorded customer age = -25.

The recorded value is:
- Valid: No, under the age rule.
- Accurate: No.

**Important:**

Validation rules can identify suspicious or non-compliant records, but they cannot independently prove every value is accurate.

To confirm accuracy, compare against trusted sources such as invoices, customer master records, approved price lists, or original transaction documents.

**MODULE 4 — SOURCES OF INACCURACY**

There are six common sources of inaccurate data.

**4.1 Data Entry Errors**

Errors introduced when users manually enter information.

Example:

Actual Price = 1500

Entered Price = 15000

Possible reasons:
- Typographical mistakes.
- Incorrect decimal placement.
- Selecting the wrong customer.
- Manual copy-paste mistakes.

**4.2 System Errors**

Errors generated by applications, software, or automated calculations.

Example:

Unit Price = 100

Quantity = 5

Expected Revenue = 500

System Revenue = 450

Possible reasons:
- Incorrect calculation logic.
- Software bugs.
- Rounding errors.
- Incorrect formulas.

**4.3 Measurement Errors**

Errors caused by inaccurate measurements.

Example:

Actual machine temperature = 80°C

Recorded temperature = 95°C

Possible reasons:
- Faulty sensors.
- Incorrect calibration.
- Equipment malfunction.

**4.4 Mapping and Translation Errors**

Errors caused when converting data from one system or format into another.

Example:

Source System:

| Region Code | Region |
|---|---|
| 01 | North |
| 02 | South |

Target System:

| Region Code | Region |
|---|---|
| 01 | South |
| 02 | North |

The mapping is incorrect.

**4.5 Legacy Data Issues**

Errors inherited from old systems or outdated records.

Example:

A customer changed their address in 2025.

However, the old system still stores their previous address.

**4.6 Integration Errors**

Errors introduced when data moves between systems.

Example:

An order contains:

| Source System | Target System |
|---|---|
| Order ID | Order ID |
| O101 | O101 |
| Quantity: 10 | Quantity: 1 |

The quantity was incorrectly transferred.

| Source | Example |
|---|---|
| Data Entry | Extra zero in price |
| System | Incorrect revenue calculation |
| Measurement | Incorrect sensor reading |
| Mapping | Wrong region mapping |
| Legacy | Outdated customer information |
| Integration | Incorrect transferred quantity |

**MODULE 5 — TYPES OF ACCURACY PROBLEMS**

Accuracy problems can be classified into four categories.

**5.1 Semantic Accuracy**

Definition:

The data value exists, but its meaning or business interpretation is incorrect.

Example:

A sales transaction belongs to the California region.

However, the database records New York.

| Order ID | Actual Region | Recorded Region |
|---|---|---|
| O101 | California | New York |

Problem: Incorrect business meaning.

Possible validation methods:
- Compare against customer location.
- Compare against shipping address.
- Compare against approved business mappings.

Excel example:

```
=IF([@Region]=[@ExpectedRegion],"Accurate","Inaccurate")
````

**5.2 Numeric Accuracy**

Definition:

Numerical values or calculations do not correctly represent the actual quantities or amounts.

Example:

Unit Price = 100

Quantity = 5

Expected Revenue = 500

Recorded Revenue = 600

Problem: Incorrect numerical calculation.

Excel formula:

```=IF([@Revenue]=[@UnitPrice]*[@Quantity],"Accurate","Inaccurate")```

**5.3 Referential Accuracy**

Definition:

A reference points to the wrong entity or an entity that cannot be found in the trusted reference data.

Example:

Sales Transaction:

| Order ID | Customer ID |
| -------- | ----------- |
| O101     | C999        |

Customer Master:

| Customer ID | Customer Name |
| ----------- | ------------- |
| C101        | John          |
| C102        | David         |

Customer C999 does not exist in the master list.

Problem: Unmatched customer reference.

Excel formula:

```=IF(COUNTIF(CustomerMaster[CustomerID],[@CustomerID])>0,"Found","NOT FOUND")```

Important distinction:

A missing reference indicates a referential integrity issue. It does not always prove the transaction's actual customer identity is incorrect.

**5.4 Temporal Accuracy**

Definition:

A value is incorrect for the relevant point in time because it is outdated, future-dated, or associated with the wrong effective period.

Example:

A customer changed their address on 01-Dec-2026.

However, a report generated on 20-Dec-2026 still uses the old address.

Problem: Outdated information.

Another example:

An order date is recorded in the future when the business only permits completed historical orders.

Excel formula:

```=IF([@OrderDate]<=TODAY(),"Valid Date","Future Date")```

**Comparison**

| Category    | What to Investigate      | Example                   |
| ----------- | ------------------------ | ------------------------- |
| Semantic    | Meaning                  | Wrong sales region        |
| Numeric     | Amounts and calculations | Incorrect revenue         |
| Referential | Entity references        | Customer ID not found     |
| Temporal    | Time relevance           | Outdated customer address |

**MODULE 6 — ACCURACY VALIDATION STRATEGIES**

There are five important validation strategies.

**6.1 Range Checks**

Verify whether a value falls within an acceptable range.

Example:

Customer Age must be between 18 and 100.


```=IF(AND([@Age]>=18,[@Age]<=100),"Valid","Out of Range")```


**6.2 Comparison Checks**

Compare a value against a trusted reference.

Example:

Check whether a product price matches the approved price list.


```=IF([@UnitPrice]=[@ExpectedPrice],"Accurate","Mismatch")```


**6.3 Calculation Checks**

Verify whether calculated values match the expected mathematical result.

Example:

Revenue = Unit Price × Quantity.

```=IF([@Revenue]=[@UnitPrice]*[@Quantity],"Accurate","Mismatch")```


**6.4 Cross-Reference Checks**

Compare information across multiple tables or systems.

Example:

Verify customer details against the Customer Master table.

```=IF(COUNTIF(CustomerMaster[CustomerID],[@CustomerID])>0,"Found","Not Found")```

**6.5 Duplicate Checks**

Identify repeated entities that should be unique.

Example:

```=IF(COUNTIF(SalesData[OrderID],[@OrderID])>1,"Duplicate","Unique")```
