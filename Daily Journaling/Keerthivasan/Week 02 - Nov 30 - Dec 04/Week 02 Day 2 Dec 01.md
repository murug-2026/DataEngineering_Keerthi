#### Excel: Data Types, Formatting, Tables & Named Ranges

**1. Excel's Data Types**

| Type | What it is | Quick tell |
|---|---|---|
| Number | Any numeric value | Right-aligned by default |
| Text | Letters, symbols, or digits treated as labels | Left-aligned |
| Date | A whole number (see below) | Right-aligned |
| Time | A fraction of a day | Right-aligned |
| Boolean | TRUE / FALSE | Centered |

Dates and times are not separate types underneath. They are numbers wearing a date or time format. Errors such as `#N/A` and `#DIV/0!` are also values, but they are results, not a type you enter.

**2. How Dates Are Stored**

Excel counts days from a starting point. **1 = 1 Jan 1900**, so 1 Jan 2026 is stored as **46023**. Time is the fractional part: 0.5 is 12:00 PM, 0.25 is 6:00 AM, so 46023.75 is 1 Jan 2026 at 6:00 PM.

- `=B2-A2` gives the number of days between two dates.
- Adding 30 to a date gives a valid date 30 days later.
- To see this, type any date and switch its format to General.

**Quirk:** Excel wrongly treats 1900 as a leap year (a legacy of Lotus 1-2-3 compatibility). It only matters for dates before March 1900.

**3. Data Type vs Format**

- **Data type** is what the value *is*.
- **Format** is how the value is *displayed*.

Enter 0.15 and format it as Percentage. The cell shows 15%, but the formula bar and every formula still see 0.15. Formatting changes the appearance, not the content.

**Common trap:** formatting a text-stored "123" as Number does not convert it. It stays text until the cell is re-entered or converted.

**4. Common Formatting Options**

- **Number:** decimal places, thousands separator, negative style
- **Currency / Accounting:** a currency symbol. Accounting lines up the symbols and decimals in a column.
- **Percentage:** displays value × 100 with a % sign
- **Date / Time:** short date, long date, `dd-mmm-yyyy`, `hh:mm AM/PM`
- **Custom:** you write the format code yourself:
  - `0.00` always shows two decimals
  - `#,##0` adds a thousands separator
  - `0.0,"K"` shows 12500 as 12.5K
  - `00000` pads with leading zeros
  - `dddd` shows the weekday name
  - `;;;` hides the value completely

**5. Excel Tables (Ctrl+T)**

A Table turns a range into a managed object.

**Benefits**

- **Auto-expansion:** type below the last row and the table grows, along with every formula, chart, and PivotTable pointing at it.
- **Calculated columns:** write a formula once and it fills the whole column.
- **Built-in filter and sort** buttons, banded rows, and headers that replace column letters when you scroll.
- **Total Row** and **Slicers** with one click.

**Structured referencing** means formulas use names instead of cell addresses:

| Reference | Meaning |
|---|---|
| `=SUM(Sales[Amount])` | Sums the whole Amount column |
| `=[@Qty]*[@Price]` | Uses values from the current row |
| `Sales[#Headers]` | The header row |
| `Sales[#Totals]` | The total row |

Compared with `=SUM(D2:D500)`, this never needs updating when rows are added.

## 6. Named Ranges

A named range gives a cell or range a readable name. `=Price*TaxRate` is clearer than `=B2*$F$1`. Names are absolute by default, and you change a value in one place (for example, the tax rate) and every formula updates.

**Create**

- Select the cells and type a name in the **Name Box**, or
- Formulas → Define Name, or
- `Ctrl+Shift+F3` to create names from row or column headers

**Manage**

- Formulas → Name Manager (`Ctrl+F3`) to edit, delete, or check scope

**Rules**

- No spaces (use `Tax_Rate`)
- Start with a letter or underscore
- Don't mimic a cell address like `AB12`
- Scope can be workbook-wide or limited to one sheet

**7. Table Name vs Column Name vs Named Range**

| Item | Example | What it refers to |
|---|---|---|
| Table name | `Sales` | The whole data body of a table, excluding the header row |
| Column name | `Sales[Amount]` | The header text, used inside a structured reference to point at one column |
| Named range | `TaxRate` | Any cell or range you name. It is a fixed address and does not grow on its own, unlike a table |

**8. Formatting Mistakes That Cause Formula Errors**

**Numbers stored as text**
- A green triangle appears, values are left-aligned, and `SUM` silently skips them.
- **Fix:** Text to Columns, `=VALUE(A2)`, `=--A2`, or Paste Special → Multiply by 1.

**Dates stored as text**
- They sort alphabetically and date math fails.
- Imported `12/03/2026` can be read as 12 March or 3 December depending on regional settings.
- **Fix:** `DATEVALUE`, or Text to Columns with the column type set to Date.

**Inconsistent formats**
- `"101"` (text) and `101` (number) fail to match in lookups.
- Trailing spaces: use `TRIM`.
- Non-breaking spaces: `=SUBSTITUTE(A2,CHAR(160),"")`.
- Mixed spellings such as Yes / yes / Y.
- Leading zeros in IDs vanish if the column is Number, so use Text for identifiers.

**9. Why Consistent Formatting Matters for Business Data**

Every downstream tool assumes each column holds one type: filters, PivotTables, lookups, charts, Power Query, and any import into another system. One text-number in a column of 10,000 can produce a total that is quietly wrong, with no error message.

