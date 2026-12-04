#### Excel Cell References

**1. What is a Cell Reference**

A cell reference is the address of a cell: a column letter plus a row number (e.g., B3). It tells a formula where to look for its input, so =B3*2 means "take whatever is in B3 and double it."

**2. Relative reference (A1)**

This is the default. Excel doesn't store the address, it stores the offset: "the cell 1 column left, same row."

When copied:

Down one row: =A1 becomes =A2
Right one column: =A1 becomes =B1

This is what you want when each row or column has its own data.

**3. Absolute reference ($A$1)**

The $ locks whatever follows it. $A$1 never changes wherever you copy it.

**Why lock both row and column?** Because the cell is a single fixed input, like one tax rate in one cell. You may copy the formula down, across, or both, and it must always point at that same cell. Locking only one part would let it drift in the other direction.

**4. Mixed reference ($A1 or A$1)**

|Type|	Locked	|Free to move|	Use when|
|---|---|---|---|
|$A1|	Column|	Row	|Copying across, but you always want column A|
|A$1|	Row|	Column	|Copying down, but you always want row 1|

**5. Why formulas break when references are wrong?**

When you copy a formula, relative parts shift. If something that should have stayed fixed shifts, the formula quietly points at the wrong cell, usually an empty one or a neighbouring value. You'll see:

- Zeros or wrong totals (the dangerous kind, since there's no error message)
- #DIV/0! when a divisor shifts to a blank cell
- #N/A when a lookup range slides past your data
- #REF! when a referenced cell is deleted

**6.How references affect common business calculations?** 

Tax (rate in F1):

`=B2*$F$1` Price is relative (changes per row), rate is locked.

Commission (rate in F2):

`=B2*$F$2` For tiered commission, you'd use a lookup into a locked rate table 

Discount (rate in F3):

`=B2*(1-$F$3)`

Lookup (table in H2:J100):

`=VLOOKUP(A2,$H$2:$J$100,3,FALSE)`

The lookup value A2 is relative (each row looks up its own key). The table range is locked. If it weren't, copying down would turn it into H3:J101, then H4:J102, and so on, cutting off rows from the top and returning #N/A for items near the start of your table.business calculations?**

**7. Copying horizontally vs. vertically**

**Vertical (down):** row numbers change, column letters stay.
**Horizontal (across):** column letters change, row numbers stay.

**8. Structured references in Excel Tables**

In a Table, you refer to columns by name instead of address:

`[@Sales]` means "the Sales value in this row" (acts like a relative reference)
`Table1[Sales]` means the whole Sales column (acts like a locked range)

**9. Why business analysts rely heavily on absolute references?**

- **One source of truth:** keep assumptions (tax rate, discount %, thresholds) in one cell. Change it once and every formula updates.
- Lookup tables stay anchored while thousands of rows are filled down.
- **Consistency:** one formula dragged down the whole column is easier to audit than hand-edited variations.
- Fewer silent errors in models other people will read and reuse.
