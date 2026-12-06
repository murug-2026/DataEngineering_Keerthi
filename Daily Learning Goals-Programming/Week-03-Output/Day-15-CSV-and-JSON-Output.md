# Day 15: Saving Structured Output

**Stage:** Output · **Time:** 1 hour · **Prerequisite:** Days 9-10 and Day 14

## Goal
Save a small table or record in CSV and JSON formats using built-in modules.

## Questions to explore
- When is CSV convenient for rows and columns?
- When is JSON useful for nested or labeled data?
- What does `csv.DictWriter` need before it can write rows?
- What does `json.dump()` write to?
- How can you reopen each file to verify its shape and contents?

## Try it
1. Create a small in-code list of two student dictionaries.
2. Write the records as CSV using `csv.DictWriter` and a header.
3. Write the same records as JSON using `json.dump()` with indentation.
4. Open both files and describe which details each format preserves clearly.

## Check your understanding
- [ ] I can write a simple CSV file with a header.
- [ ] I can write a JSON file from Python data.
- [ ] I can choose an output format based on how the result will be used.

**Save:** `day15_structured_output.py`, `students_out.csv`, and `students_out.json`.

