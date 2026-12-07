# Day 10: Receiving Structured Input from JSON

**Stage:** Input · **Time:** 1 hour · **Prerequisite:** Days 7-9

## Goal
Read a small JSON file and recognize its values as Python data structures.

## Questions to explore
- What kinds of values can JSON represent?
- How do JSON objects and arrays relate to Python dictionaries and lists?
- What does `json.load()` read, and what does it return?
- How is JSON different from CSV?
- What should you check if the JSON file is malformed?

## Try it
1. Create `student.json` with one object containing a name, a subject list, and a numeric score.
2. Open it with UTF-8 encoding and load it with `json.load()`.
3. Inspect the resulting object and the types of its fields.
4. Compare this with the equivalent CSV row: which format represents the list more naturally?

## Check your understanding
- [ ] I can read a JSON file using the built-in `json` module.
- [ ] I can identify the loaded dictionary, list, and scalar values.
- [ ] I can choose a reasonable use for JSON versus CSV.

**Save:** `day10_json_input.py` and `student.json`.

