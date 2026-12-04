##### SUM, AVERAGE, COUNT, COUNTA, MIN, MAX

**What does each function do?**

| Function | Returns | Example |
|---|---|---|
| SUM | Total of all numbers | `=SUM(B2:B100)` |
| AVERAGE | Arithmetic mean (sum ÷ count of numbers) | `=AVERAGE(B2:B100)` |
| COUNT | Number of cells containing numbers (including dates and times) | `=COUNT(B2:B100)` |
| COUNTA | Number of non-empty cells of any type | `=COUNTA(A2:A100)` |
| MIN | Smallest number | `=MIN(B2:B100)` |
| MAX | Largest number | `=MAX(B2:B100)` |

**COUNT vs COUNTA**

- **COUNT:** Counts only numeric values.
- **COUNTA:** Counts anything that isn't empty, including:
  - Text
  - Numbers
  - TRUE/FALSE
  - Errors
  - Formulas that return `""`

**When to Use Them**

| Function | Use Case |
|---|---|
| COUNT | Count numeric entries, such as recorded sales amounts. |
| COUNTA | Count records, such as listed customer names. |
| COUNTBLANK | Count empty cells, including cells containing formulas that return `""`. |

**Example**

Suppose you have the following data:

| Employee ID | Name | Salary |
|---|---|---:|
| 101 | Arun | 25000 |
| 102 | Bala | 30000 |
| 103 | Karthik | 35000 |
| 104 | Priya | 40000 |
| 105 | Divya | 45000 |

**Formulas:**

- `=SUM(C2:C6)` → Total salary
- `=AVERAGE(C2:C6)` → Average salary
- `=COUNT(C2:C6)` → Number of numeric salary entries
- `=COUNTA(B2:B6)` → Number of employee names
- `=MIN(C2:C6)` → Lowest salary
- `=MAX(C2:C6)` → Highest salary
- `=COUNTBLANK(C2:C6)` → Number of empty salary cells

**2. Behavior with empty cells, text, and errors**

| Input type (in a range reference)         | SUM / AVERAGE / MIN / MAX           | COUNT   | COUNTA  |
| ----------------------------------------- | ----------------------------------- | ------- | ------- |
| **Empty cell**                            | Ignored (not treated as 0)          | Ignored | Ignored |
| **Text** (including "123" stored as text) | Ignored                             | Ignored | Counted |
| **TRUE/FALSE**                            | Ignored                             | Ignored | Counted |
| **Error** (`#N/A`, `#DIV/0!`)             | Whole result becomes that error     | Ignored | Counted |
| **Zero**                                  | Used (it's a number)                | Counted | Counted |


- **Empty vs zero matters for AVERAGE.** Blanks are skipped, but a 0 pulls the average down.
- **Numbers stored as text** (often from imports, shown left-aligned with a green triangle) are silently ignored, so totals come out too low. Convert them with Text to Columns, `VALUE()`, or multiplying by 1.
- **Typed directly as arguments**, `=SUM(5,"3",TRUE)` returns 9, because text numbers and TRUE are converted. This only applies to direct arguments, not cell references.
- **MIN/MAX on a range with no numbers** return 0. **AVERAGE with no numbers** returns `#DIV/0!`.
- **Ignoring errors:** use `=AGGREGATE(9,6,B2:B100)` for SUM, or `AGGREGATE(1,6,…)` for AVERAGE, `4` for MAX, `5` for MIN (option 6 skips errors). Alternatively, fix the source with `IFERROR`.

**3. Business analysis uses**

| Business question                          | Formula                                                                  |
| ------------------------------------------ | ------------------------------------------------------------------------ |
| **Total sales**                            | `=SUM(Sales[Amount])`                                                    |
| **Average salary**                         | `=AVERAGE(Employees[Salary])`                                            |
| **Minimum stock level** (reorder trigger)  | `=MIN(Inventory[Qty])`, or `=MINIFS(Qty, Product, "Item A")` per product |
| **Maximum revenue** (best month or region) | `=MAX(Revenue[Month_Total])`                                             |
| **Orders recorded**                        | `=COUNT(Orders[Amount])`                                                 |
| **Customers listed**                       | `=COUNTA(Customers[Name])`                                               |
| **Missing data check**                     | `=COUNTBLANK(B2:B100)`                                                   |

These give you the headline numbers, the best and worst cases, and a data-quality check, which is the basis of most business reporting.

**4. AVERAGE vs MEDIAN vs MODE**

|                    | Definition                          | Best used when                                                              |
| ------------------ | ----------------------------------- | --------------------------------------------------------------------------- |
| **AVERAGE (mean)** | Sum ÷ count                         | Data is fairly symmetric, no extreme outliers                               |
| **MEDIAN**         | The middle value when sorted        | Data is skewed or has outliers (salaries, house prices)                     |
| **MODE**           | The most frequently occurring value | You need the "most common" item (popular shoe size, typical order quantity) |

**Example:** salaries of 30k, 32k, 35k, 36k, and 400k (a CEO).

- AVERAGE = 106.6k, which misrepresents a typical employee
- MEDIAN = 35k, which is a much fairer "typical" figure
- MODE = only meaningful if a value repeats

Notes: `MODE.SNGL` returns the first mode, and `MODE.MULT` returns all modes (as an array). If no value repeats, MODE returns `#N/A`. MEDIAN also ignores blanks and text, like AVERAGE.

**5. Combining with references**

- **Relative:** `=SUM(B2:B10)` shifts when copied.
- **Absolute / mixed:** `=B2/SUM($B$2:$B$10)` keeps the total range fixed, for example to compute each item's share of the total.
- **Other sheets:** `=SUM(Jan!B2:B10)`
- **Multiple sheets (3D):** `=SUM(Jan:Dec!B2)` totals the same cell across sheets.
- **Multiple ranges:** `=SUM(A2:A10, C2:C10)`
- **Named ranges:** `=SUM(TotalSales)` makes formulas readable.
- **Whole columns:** `=SUM(B:B)` is simple but heavier on large files, and it breaks if you put a total inside that column (circular reference).
- **Conditional versions:**
  - `=SUMIFS(Amount, Region, "South", Month, "Nov")`
  - `=AVERAGEIFS(Salary, Dept, "HR")`
  - `=COUNTIFS(Status, "Closed", Amount, ">1000")`
  - `=MINIFS(Qty, Warehouse, "A")` and `=MAXIFS(...)`
- **Nesting:** `=IF(MIN(B2:B10)<20, "Reorder", "OK")` or `=MAX(B2:B10)-MIN(B2:B10)` for range spread.

**6. Behavior inside Excel Tables**

- **Structured references:** `=SUM(Sales[Amount])` uses the column name instead of cell addresses, so it's readable.
- **Auto-expansion:** when you add rows, the table grows and formulas that reference table columns update automatically, with no need to edit ranges.
- **Total Row:** the built-in total row uses `SUBTOTAL(109, …)` for sum, `101` for average, `103` for count, `105` for min, and `104` for max.
- **Filtered rows:** a regular `SUM`, `AVERAGE`, etc. **still includes** rows hidden by a filter. `SUBTOTAL` (or the Total Row) **excludes** filtered-out rows. Use `AGGREGATE` or `SUBTOTAL` if you want results to change with filters.
- **Calculated columns:** `=[@Price]*[@Qty]` fills down automatically, and you can then aggregate that column.
- **Referencing within a table:** `[@Column]` refers to the current row, and `Table[Column]` refers to the whole column.

**7. Why they are essential for KPI calculations**

1. **They are the building blocks of KPIs.** Revenue = SUM, average order value = AVERAGE, number of transactions = COUNT, and best and worst performance = MAX and MIN.
2. **Ratios are built from them.** Conversion rate = `COUNTIFS(won)/COUNTA(leads)`, and margin = `SUM(profit)/SUM(revenue)`.
3. **They enable monitoring and thresholds.** `MIN` for stock alerts and `MAX` for peak load or capacity.
4. **They scale and update automatically.** With Tables, KPIs refresh as new data arrives, which suits dashboards and recurring reports.
5. **They combine with conditions.** The `-IFS` variants slice KPIs by region, product, period, or team.
6. **They support data quality.** COUNT vs COUNTA vs COUNTBLANK reveals missing or mis-typed data before it distorts a KPI.
7. **They are transparent and auditable.** Anyone can trace the formula, unlike hard-coded numbers.
