###### **Excel Fundamentals**

**1. What is Excel used for in business, analytics, and data engineering?**

**Business:** budgets, invoices, sales tracking, forecasting, financial models, dashboards.
**Analytics:** cleaning data, PivotTables, charts, statistical summaries, what-if analysis.
**Data engineering:** a quick way to inspect, sample, and reshape files (CSV, JSON, database exports) with Power Query before they go into pipelines or databases. It's also used for lightweight reference or lookup tables and for prototyping logic.

**2. What is a workbook?**
- How many worksheets can a workbook contain?
- What are the advantages of keeping multiple sheets in one workbook?

A workbook is the Excel file itself (.xlsx), a container holding one or more worksheets plus charts, named ranges, settings, and macros.

**Number of worksheets:** limited only by your computer's memory. A new workbook starts with one sheet by default.

**Advantages of multiple sheets:**
- Separate raw data, calculations, and reports.
- Formulas can reference other sheets (=Sheet2!B5).
- Everything stays in one file, so it's easier to share and keep consistent.
- You can organize by period, region, or department.

**3. What is a worksheet?**
- How is a worksheet structured (rows, columns, grid)?
- What is the maximum number of rows and columns in modern Excel?

A worksheet is a single grid (tab) inside a workbook.

**Structure:** rows are numbered (1, 2, 3...), columns are lettered (A, B... Z, AA...), and a cell sits at each intersection.
**Limits in modern Excel:** 1,048,576 rows × 16,384 columns (A to XFD). The old .xls format allowed only 65,536 rows × 256 columns.

**4. What is a cell?**
- What types of data can a cell store?
- What is a cell address?
- What is the difference between cell content and cell display?

**Data types:** text, numbers, dates/times, Booleans (TRUE/FALSE), errors (#N/A, #DIV/0!), and formulas. A cell holds up to 32,767 characters.
**Cell address:** column letter + row number, such as B3. It can be relative (B3), absolute ($B$3), or mixed ($B3). A full reference can include the sheet name (Sheet1!B3).
**Content vs display:** content is what is actually stored (a formula like =A1/3 or the raw value 0.333333...). Display is what the formatting shows (for example 0.33 or 33%). Formatting changes only the display, not the stored value.

**5. What is a range?**
- How do you select contiguous vs non-contiguous ranges?
- How do you name a range?

A range is a group of cells, such as A1:C10.

**Contiguous selection:** click and drag, or click the first cell and Shift+click the last (or Shift+arrows).
**Non-contiguous selection:** hold Ctrl while selecting each block.
**Naming a range:** select it and type a name in the Name Box, or use Formulas → Define Name. Use Ctrl+Shift+F3 to create names from row and column labels, and Name Manager (Ctrl+F3) to edit them. Names can't contain spaces or look like cell addresses. They make formulas readable (=SUM(Sales)).

**6. What is the Ribbon?**
- What are the main Ribbon tabs (Home, Insert, Page Layout, Formulas, Data, Review, View)?
- What commands are commonly used in each tab?

| **Tab** | **Common Commands** |
|---|---|
| **Home** | Clipboard, fonts, alignment, number formats, conditional formatting, styles, insert/delete, sort and filter, find |
| **Insert** | Tables, PivotTables, charts, sparklines, images, shapes, hyperlinks |
| **Page Layout** | Themes, margins, orientation, print area, page breaks |
| **Formulas** | Function library, AutoSum, Name Manager, formula auditing, calculation options |
| **Data** | Get Data/Power Query, sort and filter, Text to Columns, remove duplicates, data validation, What-If Analysis |
| **Review** | Spell check, comments/notes, protect sheet or workbook, track changes |
| **View** | Workbook views, freeze panes, zoom, gridlines, split, new window |

**7. What is the Formula Bar?**
- How does it differ from the cell display?

It sits above the grid, next to the Name Box. It shows the actual content of the active cell (the formula or raw value) and lets you edit it, while the cell itself shows the result. Press F2 to edit in the cell, or Ctrl+Shift+U to expand the bar.

**8. What is the Status Bar?**
- What information does it show (sum, average, count)?

The strip at the bottom shows the mode (Ready, Edit, Enter) and quick statistics for the selected cells: Average, Count, Sum, and optionally Min, Max, and Numerical Count (right-click the bar to customize). It also has view buttons and the zoom slider.

**9. What are workbook views (Normal, Page Layout, Page Break Preview)?**

**Normal:** the default working view.
**Page Layout:** shows pages as they will print, with headers, footers, and margins visible.
**Page Break Preview:** shows print areas and page breaks, which you can drag to adjust.

**10. What are the most important keyboard shortcuts for navigation?**

| **Shortcut** | **Function** |
|---|---|
| `Ctrl + Arrow` | Jump to the edge of the data region |
| `Ctrl + Home` | Go to cell A1 |
| `Ctrl + End` | Go to the last used cell |
| `Ctrl + PgUp / PgDn` | Switch between worksheets |
| `Ctrl + G` or `F5` | Open Go To and navigate to a cell or range |
| `Ctrl + Space` | Select the entire column |
| `Shift + Space` | Select the entire row |
| `Ctrl + A` | Select all (press again to select the whole sheet) |
| `Ctrl + Shift + Arrow` | Select cells up to the edge of the data region |
| `F2` | Edit the active cell |
| `Alt + =` | Insert AutoSum |
| `Ctrl + T` | Create an Excel table |

**11. What is the difference between Save and Save As?**

**Save (Ctrl+S):** overwrites the current file with the same name, format, and location.
**Save As (F12):** creates a new file or copy with a different name, location, or format, leaving the original untouched.

**12. What is the difference between Excel file formats (.xlsx, .xls, .csv)?**

**.xlsx:** the modern default (zipped XML). It supports formulas, formatting, charts, and multiple sheets but not macros.
**.xlsm:** the same as .xlsx but with macros (VBA).
**.xls:** the legacy Excel 97-2003 format, limited to 65,536 rows and 256 columns. Use it only for compatibility.
**.csv:** plain text with comma-separated values. It holds one sheet, with no formulas, formatting, or charts, only values. It's the standard for exchanging data between systems, and it's lightweight.
**.xlsb:** binary format. It's faster and smaller for very large files.

**13. Why is workbook structure important for data analysis?**

- Separating raw data → calculations → outputs protects the source data and makes the work auditable.
- Clean structure (one header row, one record per row, one variable per column, no merged cells or blank rows) is what PivotTables, filters, formulas, Power Query, and tools like Python or R expect.
- Consistent naming of sheets and ranges makes formulas readable and reduces errors.
- A good structure makes work reproducible, easy to hand over, and easy to scale as data grows.

