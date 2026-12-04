**Excel Sorting, Filtering, Freezing Panes and Best Practices**

**What is sorting?**

Sorting rearranges rows in a defined order based on the values in one or more columns. The data itself doesn't change, only its sequence.

**Ascending vs descending**

- **Ascending:** smallest to largest (1→9), A→Z, oldest to newest dates
- **Descending:** largest to smallest (9→1), Z→A, newest to oldest dates
- Where: **Data → Sort A to Z / Z to A**, or the sort option in a column's filter dropdown

**Sorting by multiple columns**

Use **Data → Sort** to add several levels, for example Region (A→Z), then Sales (largest to smallest). Excel sorts by the first level and uses the next level to break ties. This is useful for grouped reports, like top salespeople within each region.

**What is filtering?**

Filtering temporarily hides rows that don't meet your criteria. Unlike sorting, it doesn't reorder anything, and the hidden data isn't deleted. Turn it on with **Ctrl + Shift + L** or **Data → Filter**.

**Basic filters**

Click the dropdown arrow on a column header and tick or untick the values you want to see, such as only "Chennai" and "Coimbatore" in a City column.

**Advanced filters**

- **Custom filters** combine conditions with AND/OR (e.g., Sales > 5000 AND < 20000)
- **Filter by colour** (cell or font colour)
- **Data → Advanced** lets you define a criteria range, copy results to another location, and extract unique records
- **Slicers** (for tables and PivotTables) give clickable filter buttons

**Filter by text, number, date**

- **Text:** contains, begins with, ends with, does not contain
- **Number:** equals, greater than, between, top 10, above/below average
- **Date:** today, this month, last quarter, between two dates, or by year/month grouping

**What is freezing panes?**

Freezing panes keeps certain rows or columns visible while you scroll through the rest of the sheet. It's very helpful for long or wide datasets where headers would otherwise scroll out of view. Find it under **View → Freeze Panes**.

- **Freeze top row:** keeps row 1 (usually headers) visible while scrolling down
- **Freeze first column:** keeps column A (e.g., ID or Name) visible while scrolling right
- **Freeze custom panes:** select the cell *below and to the right* of what you want frozen, then choose **Freeze Panes**. For instance, selecting **B2** freezes row 1 and column A together. Use **Unfreeze Panes** to undo.

**What are Excel best practices?**

| Practice | Why it matters |
|---|---|
| **Avoid merged cells** | They break sorting, filtering, copy-paste and formulas. Use *Center Across Selection* for the same look. |
| **Keep headers clean** | Use one header row, with short, unique, descriptive names and no line breaks or duplicates. |
| **Use tables instead of raw data** | **Ctrl + T** creates a table with auto-expanding ranges, built-in filters, structured references and consistent formatting. |
| **Maintain consistent formats** | Keep one data type per column (all dates as dates, numbers as numbers, not text) and a uniform date format. |
| **Avoid blank rows/columns** | Blanks make Excel think the data ends early, which affects sorting, filtering, PivotTables and charts. |
| **Use meaningful sheet names** | "Sales_Q3_2026" beats "Sheet1" and makes formulas and navigation clearer. |
| **Document assumptions** | Keep an "Assumptions" or "Notes" sheet covering data sources, definitions, exchange rates, formulas used and update dates, so others (and future you) can trust and reproduce the work. |

**Why do poorly structured sheets cause errors in analysis?**

Excel's tools assume tidy, consistent, rectangular data. When that isn't true:

- **Merged cells and blank rows** cause partial sorts, missed rows in filters and broken PivotTable ranges.
- **Mixed data types** (numbers stored as text, inconsistent dates) make SUM, COUNT, lookups and sorting give wrong or unexpected results. "100" as text may sort before "20" or be ignored in totals.
- **Inconsistent labels** ("Chennai", "chennai ", "Madras") are treated as different values, which splits counts and totals.
- **Multiple tables on one sheet** make it hard to filter or sort one without disturbing the other.
- **Hardcoded or undocumented values** hide assumptions, so errors go unnoticed and results can't be reproduced.
- **Unclear headers** lead to misread columns and wrong formulas.

The result is silent errors: the sheet still produces a number, but it's wrong, which is more dangerous than an obvious error message.

**How do sorting and filtering help in business reporting?**

- **Quick prioritisation:** sort sales, expenses or defects to see top and bottom performers instantly.
- **Focused analysis:** filter by region, product, month or status to look at just the relevant slice without building separate reports.
- **Spotting trends and outliers:** sorted data makes unusual values, duplicates and gaps stand out.
- **Faster decision-making:** managers can answer "Which customers are overdue?" or "What sold best last quarter?" in seconds.
- **Cleaner presentations:** combine filters, sorting and frozen headers to produce readable, interactive reports for stakeholders.
- **Data quality checks:** filtering for blanks or errors helps find and fix problems before reporting. 