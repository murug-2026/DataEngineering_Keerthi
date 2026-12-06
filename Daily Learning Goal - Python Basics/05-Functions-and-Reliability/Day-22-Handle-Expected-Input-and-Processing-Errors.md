# Day 22: Handle Expected Input and Processing Errors

**Learning area:** Reliable programs  
**Suggested time:** 60–75 min  
**Prerequisite:** Day 21

## Goal

Recognise common errors and handle expected invalid input with clear messages.

## Problem to explore

Take a numeric-input program and explore what happens when the user enters unsuitable information. Use errors as clues to locate and correct problems.

## Questions to find answers for

Explore these questions before and during the hands-on work. Use small Python experiments and reliable learning references where useful. Write answers in your own words.

- What information does an error message or traceback provide?
- What is a ValueError?
- What does try/except allow a program to do?
- Why should only expected errors be handled?
- Why is silently replacing invalid input with a made-up value risky?

## Try it — hands-on activities

1. Cause a conversion error by entering non-numeric text where a number is expected.
2. Read the error and identify the line that caused it.
3. Handle a ValueError with a clear message.
4. Test valid, invalid and blank input.
5. In a separate experiment, check whether a name is empty after strip().
6. Make sure the program does not claim that invalid data is a valid result.

## Extend your practice

Add a repeated prompt that allows the user to try again after invalid numeric input.

## Check your understanding

- [ ] I can read a basic traceback and identify the relevant line.
- [ ] I can handle an expected conversion error.
- [ ] I can explain why invalid input should not silently become a believable value.

## Save your work

Save your program and any related files as **`error_handling.py`**.
