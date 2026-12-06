# Day 4 — Split, Merge, and Extract Columns

## Learning Objectives

By the end of the day, you should be able to:

- Split a text column by a delimiter or a clearly defined position.
- Merge column values into one text column with a chosen separator.
- Extract a useful part of a text value.
- Distinguish merging columns from merging queries (a Week 11 topic).

## Conceptual Understanding (2 hours)

Use fields such as full name, product code, or a combined region/category field.

### 1. Splitting text

- **Question:** What is a delimiter?
  - **Follow-up:** How could a comma, hyphen, or space indicate where a value should be split?
- **Question:** What can go wrong when a delimiter also appears inside a valid value?
  - **Follow-up:** What sample records should be inspected before choosing split options?
- **Question:** When is splitting by a fixed number of characters appropriate?
  - **Follow-up:** What assumption about the source format must remain true?

### 2. Merging and extracting columns

- **Question:** What does Merge Columns do in Power Query?
  - **Follow-up:** Why should you choose a separator and consider null or blank inputs?
- **Question:** How can a prefix, suffix, or substring be extracted?
  - **Follow-up:** What source pattern must be consistent for the extraction to be reliable?
- **Question:** Why might it be safer to retain the original column while testing?
  - **Follow-up:** How can you compare the derived result with its source?

### 3. Avoiding terminology confusion

- **Question:** How is merging two columns different from merging two queries?
  - **Follow-up:** Which operation combines text fields in one table, and which matches records between tables?
- **Question:** Why should the purpose of an operation be clear before selecting a similarly named command?
  - **Follow-up:** What could happen if a text operation is confused with a relational join?

## Hands-On Practice (2 hours)

### Exercise: Reshape text fields

1. Choose two fields with a visible, consistent structure, such as a product code with a hyphen or a full name with a space.
2. Duplicate the query or retain the original fields before transformation.
3. Split one field using its delimiter; inspect rows with missing or repeated delimiters.
4. Extract a prefix or suffix from another field only where the pattern is consistent.
5. Merge two appropriate columns into a new descriptive field, selecting a clear separator.
6. Rename the resulting columns and compare representative output rows with the original values.
7. Record exceptions and explain why they were not silently corrected.

### Expected Output

A query with at least one valid split and one merge or extraction, plus documented assumptions and exception checks.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] Which source pattern made your transformation possible?
- [ ] What exception could make the split incorrect?
- [ ] How did you verify the extracted or merged values?
- [ ] In your own words, how does Merge Columns differ from Merge Queries?

### Documentation Task

Add a transformation-log entry for each reshaped field, including the input pattern and any known exceptions.

## Daily Checklist

**Conceptual Understanding**

- [ ] Explained delimiter-based splitting and its assumptions.
- [ ] Explained merging and extracting text columns.
- [ ] Distinguished Merge Columns from Merge Queries.

**Hands-On Practice**

- [ ] Split a field and inspected exceptions.
- [ ] Merged or extracted a field with a documented rule.
- [ ] Compared transformed values with the originals.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Recorded assumptions and exceptions.

## Reference Resources

- [Month 3 course outline](../../../course_plan.md)
- [Microsoft Learn: Power Query documentation](https://learn.microsoft.com/en-us/power-query/)
- In the Power Query documentation, review split-column, extract, and merge-columns operations. Do not use Merge Queries until Week 11.

## Next Steps

Tomorrow, review Applied Steps and build a refreshable, documented query from the week's transformations.
