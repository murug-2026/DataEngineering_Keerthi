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


