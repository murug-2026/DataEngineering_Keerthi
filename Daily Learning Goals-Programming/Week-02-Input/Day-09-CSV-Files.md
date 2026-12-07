# Day 9: Receiving Rows from a CSV File

**Stage:** Input · **Time:** 1 hour · **Prerequisite:** Day 8

## Goal
Read a small table stored as CSV using Python's built-in `csv` module.

## Questions to explore
- How does a CSV file represent rows and columns?
- Why should a CSV file have a header row?
- What does `csv.DictReader` make convenient?
- What kind of value is read from a CSV field by default?
- How can you inspect a few rows without transforming them?

## Try it
1. Create `students.csv` with headers such as `name,subject,score` and three rows.
2. Open it with `newline=""` and `encoding="utf-8"`.
3. Read rows using `csv.DictReader` and inspect the first row and all rows.
4. Change one value in the file and run the script again.

## Check your understanding
- [ ] I can identify the CSV header and rows.
- [ ] I can read CSV records as dictionaries.
- [ ] I know that fields read from a CSV are text until processed.

**Save:** `day09_csv_input.py` and `students.csv`.

