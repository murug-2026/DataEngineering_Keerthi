#### Excel Logical Functions – IF, IFS, AND, OR

**1. What is a logical condition in Excel?**

A logical condition is a test that Excel evaluates as either:
- TRUE – The condition is satisfied.
- FALSE – The condition is not satisfied.

For Example

| Product | Stock | Condition | Result |
|---|---:|---|---|
| Laptop | 15 | Stock > 10 | TRUE |
| Mouse | 5 | Stock > 10 | FALSE |
| Keyboard | 20 | Stock > 10 | TRUE |

Formula:

`=B2>10`

Excel checks whether the stock value is greater than 10 and returns TRUE or FALSE.

Comparison Operators

| Operator | Meaning | Example |
|---|---|---|
| `=` | Equal to | `=A2=100` |
| `<>` | Not equal to | `=A2<>100` |
| `>` | Greater than | `=A2>100` |
| `<` | Less than | `=A2<100` |
| `>=` | Greater than or equal to | `=A2>=100` |
| `<=` | Less than or equal to | `=A2<=100` |

**2. The IF Function**

**Purpose:** Perform a logical test and return different results depending on whether the condition is TRUE or FALSE.

**Syntax:**

`=IF(condition, value_if_true, value_if_false)`

Example: Product Stock Status

| Product | Stock | Status |
|---|---:|---|
| Laptop | 15 | Available |
| Mouse | 0 | Out of Stock |
| Keyboard | 8 | Available |

Formula:

`=IF(B2>0,"Available","Out of Stock")`

How it works:

1. Excel checks whether B2 is greater than 0.
2. If TRUE, it returns "Available".
3. If FALSE, it returns "Out of Stock".

**Business Applications**

| Application | Condition | Result |
|---|---|---|
| Sales performance | Sales >= 50000 | Target Achieved |
| Employee attendance | Attendance >= 90 | Eligible |
| Inventory | Stock = 0 | Out of Stock |
| Discount | Purchase >= 10000 | Discount Applied |

**3. The IFS Function**

**Purpose:** Evaluate multiple conditions without writing several nested IF functions.

**Syntax:**

`=IFS(condition1, value1, condition2, value2, ...)`

Example: Employee Performance Classification

| Employee | Sales | Performance |
|---|---:|---|
| A | 85000 | High |
| B | 55000 | Medium |
| C | 25000 | Low |

Business rules:
- Sales >= 70000 → High
- Sales >= 40000 → Medium
- Sales < 40000 → Low

Formula:

`=IFS(B2>=70000,"High",B2>=40000,"Medium",B2<40000,"Low")`

Important: IFS checks conditions from left to right and returns the result for the first TRUE condition.

You can also use:

`=IFS(B2>=70000,"High",B2>=40000,"Medium",TRUE,"Low")`

The final TRUE acts as a default result if none of the previous conditions is satisfied.

When to use:
- IF: Checking whether an employee is active or inactive.
- IFS: Classifying employees into High, Medium, and Low performance categories.

**4. The AND Function**

**Purpose:** Returns TRUE only when ALL specified conditions are TRUE.

**Syntax:**

`=AND(condition1, condition2, ...)`

Example: Employee Eligibility

Business rules:

- Attendance >= 90%
- Performance score >= 75
- Employee status = Active

| Employee | Attendance | Score | Status | Eligibility |
|---|---:|---:|---|---|
| A | 95 | 85 | Active | TRUE |
| B | 85 | 90 | Active | FALSE |
| C | 95 | 80 | Inactive | FALSE |

Formula:

`=AND(B2>=90,C2>=75,D2="Active")`

All three conditions must be TRUE.

**Combining IF with AND**

Suppose you want Excel to display "Eligible" or "Not Eligible" instead of TRUE or FALSE.

Formula:

`=IF(AND(B2>=90,C2>=75,D2="Active"),"Eligible","Not Eligible")`

Business applications:
- Loan eligibility checks.
- Employee bonus qualification.
- Customer membership eligibility.
- Product quality approval.

**5. The OR Function**

**Purpose:** Returns TRUE if AT LEAST ONE specified condition is TRUE.

**Syntax:**

`=OR(condition1, condition2, ...)`

Example: Customer Discount Eligibility

Business rules:
- Customer is a VIP member.
- OR purchase amount is greater than or equal to ₹10,000.

| Customer | VIP Status | Purchase | Discount Eligibility |
|---|---|---:|---|
| A | Yes | 5000 | TRUE |
| B | No | 12000 | TRUE |
| C | No | 5000 | FALSE |

Formula:

`=OR(B2="Yes",C2>=10000)`

Only one condition needs to be TRUE.

**Combining IF with OR**

`=IF(OR(B2="Yes",C2>=10000),"Discount Applied","No Discount")`

Business applications:
- Discount eligibility.
- Customer priority classification.
- Product replacement eligibility.
- Identifying employees eligible for additional benefits.

**6. Combining Logical Functions**

You can combine IF, IFS, AND, and OR to create more advanced business rules.

Example 1: IF + AND

An employee receives a bonus only if:
- Sales >= ₹50,000
- Attendance >= 90%

`=IF(AND(B2>=50000,C2>=90),"Bonus","No Bonus")`

Example 2: IF + OR

A customer receives priority support if:
- VIP status is Yes.
- OR total purchase is >= ₹50,000.

`=IF(OR(B2="Yes",C2>=50000),"Priority Support","Standard Support")`

Example 3: IF + AND + OR

A customer qualifies for a special discount if:
- They are a VIP customer AND purchase at least ₹5,000.
- OR their total purchase is at least ₹20,000.

`=IF(OR(AND(B2="Yes",C2>=5000),C2>=20000),"Special Discount","No Discount")`

**7. Text vs Number Comparisons**

Excel handles text and numbers differently when evaluating conditions.

*Number Comparison*

Numbers do not require quotation marks.

`=IF(B2>=1000,"High","Low")`

*Text Comparison*

Text values must be enclosed in quotation marks.

`=IF(B2="Active","Working","Inactive")`

| Incorrect Formula | Correct Formula | Reason |
|---|---|---|
| `=IF(B2=Active,1,0)` | `=IF(B2="Active",1,0)` | Text requires quotation marks |
| `=IF(B2=>"100",1,0)` | `=IF(B2>=100,1,0)` | Incorrect operator and unnecessary quotes |
| `=IF(B2<>0,"Yes","No")` | Same | Correct formula |
| `=AND(B2>10,C2=Active)` | `=AND(B2>10,C2="Active")` | Text requires quotation marks |

**1. When would you use IF vs IFS?**

- IF: When you need to evaluate a simple condition or a TRUE/FALSE decision.
- IFS: When you need to evaluate multiple conditions and return different results.

**2. How do AND and OR differ in their logic?**

- AND: Every condition must be TRUE.
- OR: At least one condition must be TRUE.

**3. What business rule would require combining IF with AND?**

An employee receives a performance bonus only when sales exceed ₹50,000 AND attendance is at least 90%.

**4. Why is text comparison different from number comparison?**

Text values must be enclosed in double quotation marks, whereas numeric values are generally written without quotation marks.

