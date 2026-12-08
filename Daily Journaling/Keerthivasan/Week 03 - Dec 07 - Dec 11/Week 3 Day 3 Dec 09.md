#### TRIM, UPPER, LOWER, PROPER, SUBSTITUTE


**1. When would you use each function?**

| Function | Use it when | Typical field |
|---|---|---|
| TRIM | Extra spaces from imports, copy-paste, or manual entry; before lookups and comparisons | Any text field |
| UPPER | Values should be uniform capitals | Product codes, state codes, IDs |
| LOWER | Case should never matter | Emails, usernames, URLs |
| PROPER | Human-readable names | Customer names, cities, product names |
| SUBSTITUTE | A specific character or string is wrong or unwanted | Hyphens, brackets, symbols, stray commas |

**2. What's the correct order?**

The standard pipeline is **TRIM → case → SUBSTITUTE**, but the right order depends on what each step does to the next:

- If SUBSTITUTE adds or leaves spaces, TRIM must come after it. Replacing `"-"` with `" "` can create new double spaces, and TRIM won't see them if it already ran.
- If SUBSTITUTE matches letters, standardize case first, because SUBSTITUTE is case-sensitive.
- Invisible characters (like `CHAR(160)`) must be swapped for normal spaces before TRIM, or TRIM won't catch them.

A good default is: fix characters → TRIM → fix case, adjusted for the cases above.

**3. Why never use PROPER on product codes?**

PROPER lowercases everything except the first letter of each word, and treats any non-letter as a word break:

- `"SKU-AB12"` → `Sku-Ab12`
- `"TN07AB1234"` → `Tn07Ab1234`

The code no longer matches the original in lookups. For codes, use UPPER (or leave them alone).

**4. How do you replace multiple different characters?**

Nest SUBSTITUTE calls. Each one's output becomes the next one's input:

```excel
=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(A2,"(",""),")",""),"-","")
```

Read it from the inside out: remove `(`, then `)`, then `-`.


**1. TRIM**

**Syntax:** `=TRIM(text)`

TRIM removes all leading and trailing spaces and reduces multiple spaces between words to a single space.

| Input | Formula | Result |
|---|---|---|
| `"  sri    ram  "` | `=TRIM(A2)` | `"sri ram"` |

- TRIM only handles regular spaces (ASCII 32). Data copied from websites or PDFs may contain non-breaking spaces (character 160).

  **Fix:**
  `=TRIM(SUBSTITUTE(A2,CHAR(160)," "))`

- TRIM doesn't remove line breaks or other invisible characters. Use CLEAN for those.

  **Fix:**
  `=TRIM(CLEAN(A2))`

- The result is always text, even if the input looks like a number.

  Example: `TRIM("  42 ")` returns `"42"` as text.

  To convert it back to a number:
  - `=VALUE(TRIM(A2))`
  - `=--TRIM(A2)`

- To check whether a cell contains unnecessary spaces, compare lengths:

  `=LEN(A2)<>LEN(TRIM(A2))`


**2. UPPER, LOWER, PROPER**

**Syntax:**
- `=UPPER(text)`
- `=LOWER(text)`
- `=PROPER(text)`

| Input | UPPER | LOWER | PROPER |
|---|---|---|---|
| `"cHENNAI tamil nadu"` | `CHENNAI TAMIL NADU` | `chennai tamil nadu` | `Chennai Tamil Nadu` |

**When to Use Each**

| Function | Purpose | Example |
|---|---|---|
| UPPER | Converts text to uppercase | `tn` → `TN` |
| LOWER | Converts text to lowercase | `RAVI@GMAIL.COM` → `ravi@gmail.com` |
| PROPER | Capitalizes the first letter of each word | `ravi kumar` → `Ravi Kumar` |

**PROPER**

PROPER capitalizes the first letter of every word and lowercases the remaining letters.

Examples:

| Input | Output |
|---|---|
| `mcdonald` | `Mcdonald` |
| `it's` | `It'S` |
| `3rd floor` | `3Rd Floor` |
| `ABC pvt ltd` | `Abc Pvt Ltd` |

**Important:**

- PROPER does not correctly handle every special name or abbreviation.
- For names with special cases, use PROPER first and then fix exceptions with SUBSTITUTE.

**Non-text Input**

These functions leave numbers unchanged, but the output becomes text.

**3. SUBSTITUTE**

**Syntax:**

`=SUBSTITUTE(text, old_text, new_text, [instance_num])`

SUBSTITUTE finds specific text inside a string and replaces it.

**Examples**

| Formula | Result |
|---|---|
| `=SUBSTITUTE("a-b-c","-","/")` | `a/b/c` |
| `=SUBSTITUTE("a-b-c","-","/",2)` | `a-b/c` |
| `=SUBSTITUTE("hello world"," ","")` | `helloworld` |

**Key Rules**

1. **Case-sensitive:** 
   `SUBSTITUTE("Apple","a","x")` returns `Apple` because there is no lowercase "a".

2. **No wildcards:**
   `*` and `?` are treated as literal characters.

3. **instance_num is optional:**
   - Without it, every occurrence is replaced.
   - With it, only the specified occurrence is replaced.

4. **Deleting text:**
   Use `""` as the new_text argument.

5. **Result is text:**
   Use VALUE() when the cleaned result should be a number.

   Example:

   `=VALUE(SUBSTITUTE(A2,",",""))`

   This converts `"1,250"` into `1250`.

**SUBSTITUTE vs REPLACE**

| SUBSTITUTE | REPLACE |
|---|---|
| Replaces text based on its content. | Replaces text based on its position. |
| Finds specific characters or words. | Overwrites characters at specified positions. |
| Example: Replace `-` with `/`. | Example: Replace characters 3 to 5. |

**Syntax:**

- SUBSTITUTE: `=SUBSTITUTE(text,old_text,new_text,[instance_num])`
- REPLACE: `=REPLACE(old_text,start_num,num_chars,new_text)`

