# Day 29: Build the File-to-Summary Pipeline

**Stage:** Pipeline practice · **Time:** 1 hour · **Prerequisite:** Day 28

## Goal
Implement the planned flow from CSV input through simple processing to text output.

## Questions to explore
- Can you inspect the input rows before calculating anything?
- What assumptions does the calculation make about the score field?
- How will the program behave if there are no usable rows?
- Does the output clearly state what was counted and averaged?
- If a result is wrong, which stage can you inspect first?

## Try it
Implement the plan from Day 28 using `csv.DictReader`:
1. Read the small CSV file.
2. Convert score text to numeric values and handle invalid values explicitly.
3. Calculate a count and average for the valid scores.
4. Save a labeled summary to a text file.
5. Test with one valid row and one invalid or missing score.

## Check your understanding
- [ ] I can point to the input, processing, and output parts of my script.
- [ ] Invalid or empty data does not silently become a believable result.
- [ ] I verified the generated summary file.

**Save:** `day29_csv_pipeline.py` and `summary.txt`.

