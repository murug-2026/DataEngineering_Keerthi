# Day 4: Several Values on One Line

**Stage:** Input · **Time:** 1 hour · **Prerequisite:** Day 3

## Goal
Explore how a person can enter multiple text values in one response and how separators affect the input.

## Questions to explore
- What does `input()` return if a person types `red blue green`?
- How can a person show where one value ends and the next begins?
- What does the string method `.split()` do to text separated by spaces?
- What changes if values are separated by commas instead?
- What might happen when a value itself contains a space?

## Try it
1. Ask for three favorite colors in one line.
2. Inspect the raw answer before doing anything else.
3. Try `.split()` and inspect the resulting list.
4. Repeat with comma-separated words; compare the result and note what still needs attention.

## Check your understanding
- [ ] I can distinguish the raw text from the list made by splitting it.
- [ ] I know the separator must match how values are entered.
- [ ] I can describe one limitation of splitting a line of text.

**Save:** `day04_split_input.py` with space- and comma-separated examples.

