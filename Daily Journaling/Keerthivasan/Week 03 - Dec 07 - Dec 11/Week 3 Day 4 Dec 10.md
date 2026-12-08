
**1. When is IFERROR appropriate vs when should you investigate the error?**

`IFERROR()` is used to handle errors in Excel formulas and display an alternative result instead of an error message.

**Syntax:**
```excel
=IFERROR(value, value_if_error)
```

**Example:**
```excel
=IFERROR(A2/B2,0)
```

If B2 contains zero, Excel normally returns `#DIV/0!`. IFERROR displays 0 instead.

**When to use IFERROR:**

- When dividing values that might contain zero.
- When looking up values that might not exist.
- When calculating dates with potentially missing inputs.
- When preparing reports for end users.

**When to investigate errors:**

- When the formula references an incorrect cell.
- When dates are stored as text.
- When the dataset contains unexpected values.
- When a calculation produces an unusual result.

IFERROR should not hide genuine data problems. First understand why the error occurred, then decide whether to handle it.

**2. How do you calculate age or tenure using date functions?**

Date functions help calculate the time difference between two dates.

**A. Calculate age**

Assume A2 contains a person's date of birth.

```excel
=DATEDIF(A2,TODAY(),"Y")
```

**Logic:**

- A2 = Date of birth.
- TODAY() = Current date.
- "Y" = Completed years.

**B. Calculate employee tenure**

Assume B2 contains the employee joining date.

```excel
=DATEDIF(B2,TODAY(),"Y")
```

This calculates the number of completed years an employee has worked.

**C. Calculate remaining days until a deadline**

```excel
=A2-TODAY()
```

This calculates the number of days remaining until the date in A2.

**3. What does conditional formatting reveal about data quality?**

Conditional formatting automatically changes cell appearance based on specified conditions.

It helps identify:

- Missing values.
- Duplicate records.
- Invalid dates.
- Negative values.
- Expired deadlines.
- Unusual or unexpected values.

**Example:**

Suppose you have an employee dataset.

| Employee | Joining Date |
| -------- | ------------ |
| Arun     | 10-01-2024   |
| Kumar    | 15-06-2023   |
| Ravi     | Blank        |
| Priya    | 20-12-2026   |

You can apply conditional formatting to:

- Highlight blank joining dates in red.
- Highlight future joining dates in yellow.
- Highlight duplicate employee records.

This makes data quality problems easier to identify.

**4. How do you combine IFERROR with date functions?**

You can combine IFERROR with date functions to prevent errors when dates are missing or invalid.

**Example 1: Calculate employee tenure**

```excel
=IFERROR(DATEDIF(A2,TODAY(),"Y"),"Check Date")
```

If A2 contains an invalid or future date, the formula displays an alternative message instead of an error.

**Example 2: Calculate remaining days**

```excel
=IF(A2="","Missing Date",IFERROR(A2-TODAY(),"Invalid Date"))
```

This formula:

1. Checks whether the date is blank.
2. Displays "Missing Date" if empty.
3. Calculates remaining days if a valid date exists.
4. Displays "Invalid Date" if the calculation produces an error.

##### Building an Error-Resilient Report Using Excel

**1. Building an Error-Resilient Report**

When building an Excel report, my first step would be to understand and clean the dataset before performing calculations. I would check for missing values, duplicate records, incorrect data types, and invalid dates.

I would use functions such as `IFERROR()` to handle expected calculation errors. For example, when calculating percentages, dividing a value by zero may produce a `#DIV/0!` error. `IFERROR()` can display a suitable alternative result instead.

However, I would not use `IFERROR()` to hide every error. If a formula produces an unexpected result because of incorrect references or invalid data, I would investigate and correct the underlying problem.

**2. Date Calculations in a Business Context**

Date calculations are important in business reporting because they help track time-related activities.

For example, in an employee management system, I can use `DATEDIF()` to calculate employee age or work experience using their date of birth or joining date.

I can use `TODAY()` to retrieve the current date automatically and calculate the remaining days until a deadline.

Similarly, `EOMONTH()` helps identify the beginning and ending periods required for monthly reports. By combining `EOMONTH()` with `SUMIFS()`, I can calculate monthly sales and compare current-month performance with the previous month.

These calculations reduce manual work and make reports easier to update.

**3. How Conditional Formatting Guides User Focus**

Conditional formatting helps users identify important information without manually checking every record.

For example, I can highlight overdue invoices in red, upcoming deadlines in yellow, and completed payments in green.

It can also help identify data quality problems by highlighting duplicate records, missing values, and unusual entries.

This makes it easier for users to identify problems, understand important trends, and focus on records that require attention.

An error-resilient report combines proper data cleaning, appropriate error handling, accurate date calculations, and conditional formatting. These techniques improve the reliability, readability, and usefulness of Excel reports.