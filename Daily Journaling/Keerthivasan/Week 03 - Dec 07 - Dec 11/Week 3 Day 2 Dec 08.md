**1. How do you extract the first 5 characters of a product code?**

**Function:** LEFT

**Formula:**
=LEFT(A2,5)

**Logic:**
- A2 → Cell containing the product code.
- 5 → Number of characters to extract from the left.

**Example:**

| Product Code | Result |
|---|---|
| PROD123456 | PROD1 |
| MEDI567890 | MEDI5 |
| TECH987654 | TECH9 |

**2. How would you extract the middle portion of an ID?**

**Function:** MID

**Formula:**
=MID(A2,4,5)

**Logic:**
- A2 → Cell containing the ID.
- 4 → Starting position.
- 5 → Number of characters to extract.

**Example:**

| ID | Result |
|---|---|
| EMP12345678 | 12345 |
| MED98765432 | 98765 |
| DOC45678901 | 45678 |

**3. What's the difference between using MID vs LEFT/RIGHT?**

| Function | Purpose | Example Formula |
|---|---|---|
| LEFT | Extracts characters from the beginning | =LEFT(A2,3) |
| RIGHT | Extracts characters from the end | =RIGHT(A2,3) |
| MID | Extracts characters from a specific position | =MID(A2,3,4) |

**Remember:**
- LEFT → Beginning of the text.
- RIGHT → End of the text.
- MID → Any specific position within the text.

**4. How do you validate that text has the expected length?**

**Function:** LEN

**Formula:**
=LEN(A2)

**Logic:**
- Counts the total number of characters in a cell.
- Includes spaces and special characters.

To validate whether a product code contains exactly 10 characters:

**Formula:**
=IF(LEN(A2)=10,"Valid","Invalid")

**Example:**

| Product Code | Length | Validation |
|---|---:|---|
| PROD123456 | 10 | Valid |
| MED12345 | 8 | Invalid |
| TECH1234567 | 11 | Invalid |
| ABCDE12345 | 10 | Valid |

