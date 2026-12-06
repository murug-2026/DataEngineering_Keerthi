# Day 14: Writing Output to a Text File

**Stage:** Output · **Time:** 1 hour · **Prerequisite:** Day 8 and Day 11

## Goal
Save a short program result to a text file and understand whether the file is replaced or extended.

## Questions to explore
- When is a saved report more useful than console output?
- What does `Path.write_text()` do if the file already exists?
- How does opening a file in append mode differ from replacing it?
- Why specify `encoding="utf-8"`?
- How can you check that the saved file contains what you intended?

## Try it
1. Write a fixed two-line summary to `summary.txt` with `Path.write_text()`.
2. Open the file outside the program and inspect it.
3. Run the script again and observe whether content is replaced.
4. Try append mode using `open(..., "a", encoding="utf-8")`, then compare.

## Check your understanding
- [ ] I can write text to a file.
- [ ] I can explain the difference between write and append modes.
- [ ] I can verify output by reading the saved file.

**Save:** `day14_text_output.py` and its generated `summary.txt`.

