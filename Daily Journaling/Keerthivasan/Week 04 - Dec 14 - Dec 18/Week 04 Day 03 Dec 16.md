**Index and Match**

**Understanding the INDEX Function**

**1. What is INDEX?**

INDEX retrieves a value from a specified position within a selected range.

Imagine you have an employee database.

| Employee_ID | Employee_Name | Department | Salary |
|---|---|---|---:|
| EMP001 | Arun | Sales | 25000 |
| EMP002 | Bala | HR | 30000 |
| EMP003 | Charan | IT | 35000 |
| EMP004 | Deepak | Finance | 40000 |
| EMP005 | Elango | Marketing | 45000 |

Suppose someone asks:

**What is the salary of the third employee?**

You can retrieve it using INDEX.

**Syntax**

`=INDEX(array, row_num, [column_num])`

**Parameters**

| Argument | Meaning | Example |
|---|---|---|
| array | Range containing the data | D2:D6 |
| row_num | Position of the value | 3 |
| column_num | Column position in a 2D range | 1 |

**Example 1: Retrieving a Value**

```excel
=INDEX(D2:D6,3)
```

**Result:** 35000

**Logic:**
1. Excel looks at the range D2:D6.
2. It identifies the third position.
3. It retrieves the value at that position.

**Example 2: Retrieving an Employee Name**

```excel
=INDEX(B2:B6,4)
```

**Result:** Deepak

**Example 3: INDEX with Multiple Columns**

```excel
=INDEX(A2:D6,3,2)
```

**Result:** Charan

**Logic:**
- A2:D6 = Entire database.
- 3 = Third row.
- 2 = Second column.

INDEX retrieves the value at the intersection of the specified row and column.

There are two ways to use INDEX:

**Single-dimensional INDEX**

```excel
=INDEX(D2:D6,3)
```

Retrieves a value based on its position in a single column.

**Two-dimensional INDEX**

```excel
=INDEX(A2:D6,3,2)
```

Retrieves a value based on both row and column positions.

**2.INDEX**

**Q1.** What will this formula return?

```excel
=INDEX(C2:C6,2)
```

**Q2.** What will this formula return?

```excel
=INDEX(A2:D6,4,3)
```

**Q3.** If you want the salary of the fifth employee, which formula would you use?

**Q4.** Does INDEX search for a particular employee ID, or does it retrieve information using a specified position?

| Question | Answer | Explanation |
|---|---|---|
| Q1 | HR | Second position in the Department column |
| Q2 | Finance | Fourth row, third column |
| Q3 | `=INDEX(D2:D6,5)` | Retrieves the fifth salary |
| Q4 | Retrieves using position | INDEX does not independently search for a matching value |


**MATCH**

**3. What is MATCH?**

MATCH searches for a specified value within a range and returns its relative position.

For example:

You want to identify the position of EMP004 in the Employee_ID column.

**Syntax**

`=MATCH(lookup_value, lookup_array, [match_type])`

**Parameters**

| Argument | Meaning | Example |
|---|---|---|
| lookup_value | Value you want to find | EMP004 |
| lookup_array | Range where Excel searches | A2:A6 |
| match_type | Matching method | 0 |

**Example 1: Finding an Employee Position**

```excel
=MATCH("EMP004",A2:A6,0)
```

**Result:** 4

Because EMP004 occupies the fourth position in the selected range.

**Example 2: Using a Cell Reference**

Suppose F2 contains EMP003.

```excel
=MATCH(F2,A2:A6,0)
```

**Result:** 3

This is more useful because you can change F2 to another employee ID.

**4. MATCH Types**

MATCH supports three matching methods.

| Match Type | Meaning | Requirement |
|---|---|---|
| 0 | Exact match | No sorting required |
| 1 | Exact match or next smallest value | Ascending order |
| -1 | Exact match or next largest value | Descending order |

**Match Type 0 — Exact Match**

```excel
=MATCH("EMP003",A2:A6,0)
```

Excel searches for exactly EMP003.

This is the most commonly used MATCH type for:

- Employee IDs.
- Customer IDs.
- Product IDs.
- Transaction IDs.

**Match Type 1 — Approximate Match**

Imagine you have a commission structure.

| Sales Amount | Commission |
|---:|---:|
| 0 | 2% |
| 10000 | 5% |
| 20000 | 8% |
| 30000 | 10% |
| 40000 | 15% |

Suppose sales are ₹25,000.

```excel
=MATCH(25000,A2:A6,1)
```

**Result:** 3

Because 20,000 is the largest value less than or equal to 25,000.

The lookup range must be sorted in ascending order.

**Match Type -1**

This works with descending order.

| Sales Amount |
|---:|
| 40000 |
| 30000 |
| 20000 |
| 10000 |
| 0 |

```excel
=MATCH(25000,A2:A6,-1)
```

**Result:** 3

It identifies the smallest value greater than or equal to 25,000.


**MATCH**

**Q1.** What does MATCH return?

A. Actual value  
B. Position of the matching value  
C. Sum of matching values  
D. Average of matching values

**Q2.** What does the third argument `0` represent?

**Q3.** If EMP005 is in the fifth position, what will this formula return?

```excel
=MATCH("EMP005",A2:A6,0)
```

**Q4.** Which MATCH type should you use when searching for an exact customer ID?

**Q5.** What happens if MATCH cannot find the requested value?

**Answers**

1. B — Position of the matching value.
2. Exact match.
3. 5.
4. 0.
5. Excel returns `#N/A`.

**Combining INDEX and MATCH**

**6. Why Do We Combine INDEX and MATCH?**

Let's consider the employee database again.

| Employee_ID | Employee_Name | Department | Salary |
|---|---|---|---:|
| EMP001 | Arun | Sales | 25000 |
| EMP002 | Bala | HR | 30000 |
| EMP003 | Charan | IT | 35000 |
| EMP004 | Deepak | Finance | 40000 |
| EMP005 | Elango | Marketing | 45000 |

Suppose you receive an employee ID in cell F2.

Your task is to retrieve the employee's salary automatically.

F2 = EMP004.

We need two operations:

1. Find the position of EMP004.
2. Retrieve the salary from that position.

Which function performs each operation?

- MATCH finds the position.
- INDEX retrieves the value.

**Combined Formula**

```excel
=INDEX(D2:D6,MATCH(F2,A2:A6,0))
```

**Step 1: Execute MATCH**

```excel
=MATCH(F2,A2:A6,0)
```

Suppose F2 contains EMP004.

Excel returns:

`4`

**Step 2: Execute INDEX**

The original formula becomes:

```excel
=INDEX(D2:D6,4)
```

Excel retrieves the fourth value from the salary column.

**Result: 40000**

```text
Employee ID
     |
     v
   MATCH
     |
     v
Finds Position 4
     |
     v
   INDEX
     |
     v
Retrieves Salary
     |
     v
   40000
```

| Function | Responsibility | Result |
|---|---|---|
| MATCH | Finds employee position | 4 |
| INDEX | Retrieves salary at position 4 | 40000 |

**INDEX + MATCH vs VLOOKUP**

**7. Why is INDEX + MATCH More Flexible?**

Consider this product database.

| Product_ID | Product_Name | Supplier | Price |
|---|---|---|---:|
| P001 | Laptop | Dell | 55000 |
| P002 | Mouse | Logitech | 800 |
| P003 | Keyboard | HP | 1500 |
| P004 | Monitor | Samsung | 12000 |

You want to retrieve the price of P003.

**Using VLOOKUP**

```excel
=VLOOKUP(F2,A2:D5,4,FALSE)
```

This works.

However, VLOOKUP has a limitation.

It normally searches in the first column of the selected table and returns data from columns to its right.

**Using INDEX + MATCH**

```excel
=INDEX(D2:D5,MATCH(F2,A2:A5,0))
```

The advantages:

- Can retrieve data from columns to the left or right.
- Lookup and return columns are independent.
- Does not depend on a fixed column index.
- More flexible when database structures change.

**Example: Rearranged Database**

| Product_Name | Supplier | Price | Product_ID |
|---|---|---:|---|
| Laptop | Dell | 55000 | P001 |
| Mouse | Logitech | 800 | P002 |
| Keyboard | HP | 1500 | P003 |
| Monitor | Samsung | 12000 | P004 |

You can still use:

```excel
=INDEX(C2:C5,MATCH(F2,D2:D5,0))
```

Even though Product_ID is located after Price.

**Returning Multiple Columns**

**8. How Can We Retrieve Multiple Pieces of Information?**

Consider the product database.

| Product_ID | Product_Name | Supplier | Price |
|---|---|---|---:|
| P001 | Laptop | Dell | 55000 |
| P002 | Mouse | Logitech | 800 |
| P003 | Keyboard | HP | 1500 |
| P004 | Monitor | Samsung | 12000 |

Suppose you enter P003 in F2.

You need:

1. Product Name.
2. Supplier.
3. Price.

The position of P003 remains the same regardless of which column you want to retrieve.

**Product Name**

```excel
=INDEX(B2:B5,MATCH(F2,A2:A5,0))
```

Result: Keyboard.

**Supplier**

```excel
=INDEX(C2:C5,MATCH(F2,A2:A5,0))
```

Result: HP.

**Price**

```excel
=INDEX(D2:D5,MATCH(F2,A2:A5,0))
```

Result: 1500.

Only the INDEX return range changes.

The MATCH formula remains the same.

This is useful when preparing business reports because one lookup value can retrieve multiple attributes.


**Two-Way Lookup**

**9. What is a Two-Way Lookup?**

A Two-Way Lookup retrieves information using two dimensions:

- Row position.
- Column position.

Imagine you manage regional product pricing.

| Region | Laptop | Mouse | Keyboard | Monitor |
|---|---:|---:|---:|---:|
| North | 55000 | 800 | 1500 | 12000 |
| South | 53000 | 750 | 1400 | 11500 |
| East | 54000 | 780 | 1450 | 11800 |
| West | 56000 | 820 | 1550 | 12500 |

Suppose the manager asks:

**What is the price of a Keyboard in the South region?**

You need to identify:

1. The South row.
2. The Keyboard column.
3. The price at their intersection.

**Formula**

Assume:

- G2 contains South.
- H2 contains Keyboard.

```excel
=INDEX(B2:E5,MATCH(G2,A2:A5,0),MATCH(H2,B1:E1,0))
```

**Step 1: Find the Row**

```excel
=MATCH(G2,A2:A5,0)
```

Result: 2.

Because South is the second position in the region range.

**Step 2: Find the Column**

```excel
=MATCH(H2,B1:E1,0)
```

Result: 3.

Because Keyboard is the third position in the product headers.

**Step 3: Retrieve the Intersection**

The formula becomes:

```excel
=INDEX(B2:E5,2,3)
```

Result: 1400.

| Region | Laptop | Mouse | Keyboard | Monitor |
|---|---:|---:|---:|---:|
| North | 55000 | 800 | 1500 | 12000 |
| **South** | 53000 | 750 | **1400** | 11500 |
| East | 54000 | 780 | 1450 | 11800 |
| West | 56000 | 820 | 1550 | 12500 |

**Error Handling**

**10. What Happens if MATCH Cannot Find a Value?**

Suppose you enter P010 in the lookup cell.

But your database only contains P001 to P004.

Your formula:

```excel
=INDEX(D2:D5,MATCH(F2,A2:A5,0))
```

Returns:

`#N/A`

Why?

Because MATCH cannot find P010.

**Using IFERROR**

```excel
=IFERROR(INDEX(D2:D5,MATCH(F2,A2:A5,0)),"Not Found")
```

Now:

| Lookup Value | Result |
|---|---|
| P001 | 55000 |
| P002 | 800 |
| P003 | 1500 |
| P010 | Not Found |

This makes reports cleaner and easier to understand.

**Q1. What is the primary purpose of INDEX?**

INDEX retrieves a value from a specified position within a selected range.

It does not independently search for a particular value.

**Q2. What is the primary purpose of MATCH?**

MATCH searches for a specified value within a range and returns its relative position.

It does not retrieve the corresponding information from another column.

**Q3. Why do we combine INDEX and MATCH?**

MATCH identifies the position of a particular value, while INDEX retrieves information from that position.

Together, they allow us to search for a value and retrieve related information.

**Q4. Why is INDEX + MATCH more flexible than VLOOKUP?**

INDEX + MATCH allows the lookup column and return column to be independent of each other.

The return column can be located either to the left or right of the lookup column.

VLOOKUP traditionally requires the lookup column to be the first column of the selected table.

**Q5. What is a Two-Way Lookup?**

A Two-Way Lookup retrieves information using two dimensions:

- Row position.
- Column position.

For example, finding the price of a particular product in a particular region.

**Q6. When should we use approximate MATCH?**

When we need to identify the closest applicable value rather than an exact match.

Examples:

- Commission slabs.
- Tax brackets.
- Performance grades.
- Discount thresholds.

**Q7. What happens when MATCH cannot find a value?**

It returns `#N/A`.

We can use IFERROR to display a meaningful message instead.
