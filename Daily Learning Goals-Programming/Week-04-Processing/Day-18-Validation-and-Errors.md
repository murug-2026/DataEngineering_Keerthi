# Day 18: Checking Input and Understanding Errors

**Stage:** Processing · **Time:** 1 hour · **Prerequisite:** Day 17

## Goal
Recognize invalid input, use a small condition to check it, and understand a basic conversion error.

## Questions to explore
- What makes a value invalid for a particular task?
- What does a `try`/`except ValueError` block allow a program to do?
- Why should an error message explain what input is expected?
- What is the difference between checking text and converting it?
- Why is silently substituting a made-up value dangerous?

## Try it
1. Ask for a whole number and convert it inside `try`.
2. Handle only `ValueError` with a clear message.
3. In a separate example, check whether a name is empty after `.strip()`.
4. Test valid, invalid, and blank entries; record what each path does.

## Check your understanding
- [ ] I can explain why conversion may raise `ValueError`.
- [ ] I can give a useful message when a conversion fails.
- [ ] I do not silently pretend bad input was valid.

**Save:** `day18_input_checks.py`.

