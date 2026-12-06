# Day 8: Receiving Input from a Text File

**Stage:** Input · **Time:** 1 hour · **Prerequisite:** Days 1-7

## Goal
Read existing text from a small file and identify it as a different input source from a person typing.

## Questions to explore
- What can a file provide that would be inconvenient to type every run?
- What does a file path identify?
- What does `Path("notes.txt").read_text(encoding="utf-8")` give back?
- What is the difference between a file's contents and the file object/path?
- What happens if the named file is not in the expected folder?

## Try it
1. Create a small `notes.txt` file beside your Python script.
2. Read it with `pathlib.Path` and UTF-8 encoding.
3. Inspect the returned text and compare it with the file.
4. Change the file contents and run the script again without editing the script.

## Check your understanding
- [ ] I can read a small text file using `pathlib`.
- [ ] I can locate the input file relative to my script.
- [ ] I can explain why file input is useful for repeatable data.

**Save:** `day08_text_file_input.py` and `notes.txt`.

