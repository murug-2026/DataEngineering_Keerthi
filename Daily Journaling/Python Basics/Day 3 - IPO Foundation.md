**Q1. When does text need to be converted into a number?**

Text needs to be converted into a number when we want to perform mathematical operations on it.

Python's `input()` function always returns a string (`str`), even when the user enters a number.

**Example:**

```python
age = input("Enter your age: ")

print(type(age))
```

Output:
```text
Enter your age: 21
<class 'str'>
```

To perform calculations, we need to convert the string into an integer.

```python
age = int(input("Enter your age: "))

print(age + 5)
print(type(age))
```

Output:
```text
Enter your age: 21
26
<class 'int'>
```

**Common conversion functions:**

| Function | Purpose | Example |
|---|---|---|
| `int()` | Converts into an integer | `int("25")` → 25 |
| `float()` | Converts into a decimal number | `float("25.5")` → 25.5 |
| `str()` | Converts into text | `str(25)` → "25" |

**Q2. How is a calculation different from manipulating text?**

**Calculation** performs mathematical operations on numerical values.

Example:

```python
price = 100
quantity = 5

total = price * quantity

print(total)
```

Output:
```text
500
```

**Manipulation** modifies existing data, such as changing text case or removing unnecessary spaces.

Example:

```python
name = "  JOHN SMITH  "

cleaned_name = name.strip().title()

print(cleaned_name)
```

Output:
```text
John Smith
```

| Calculation | Manipulation |
|---|---|
| Performs mathematical operations | Modifies existing information |
| Works mainly with numbers | Commonly works with text |
| Example: Addition | Example: Removing spaces |
| `+`, `-`, `*`, `/` | `strip()`, `upper()`, `lower()` |

**Q3. What does it mean to transform information into a different structure?**

Transformation means changing the structure or representation of information.

For example, converting a sentence into a list of individual words.

```python
sentence = "Python is easy to learn"

words = sentence.split()

print(words)
print(type(words))
```

Output:
```text
['Python', 'is', 'easy', 'to', 'learn']
<class 'list'>
```

Before transformation:

```text
Python is easy to learn
```

After transformation:

```python
['Python', 'is', 'easy', 'to', 'learn']
```

Other examples:

- String → List
- List → Tuple
- List → Dictionary
- CSV data → DataFrame

**Q4. Why would a program repeat the same operation over several values?**

A program uses iteration when the same operation needs to be performed multiple times.

Instead of writing the same instruction repeatedly, we use loops.

**Without iteration:**

```python
print("Apple")
print("Orange")
print("Mango")
print("Banana")
```

**With iteration:**

```python
fruits = ["Apple", "Orange", "Mango", "Banana"]

for fruit in fruits:
    print(fruit)
```

Output:
```text
Apple
Orange
Mango
Banana
```

**Advantages of iteration:**

- Reduces repeated code.
- Saves time.
- Makes programs easier to maintain.
- Processes large amounts of data efficiently.

**Q5. Can one program use more than one kind of processing?**

Yes. A single program can use all five processing activities.

For example, a shopping bill calculator:

1. Conversion: Convert the entered price into a number.
2. Calculation: Calculate the total price.
3. Manipulation: Clean the product name.
4. Transformation: Store product information in a list.
5. Iteration: Display each product using a loop.

Real-world applications commonly combine multiple processing activities.

**1: Conversion**

**Objective:** Convert text into a numerical value.

```python
number = input("Enter a number: ")

converted_number = int(number)

print("Original value:", number)
print("Converted value:", converted_number)

print("Original type:", type(number))
print("Converted type:", type(converted_number))
```

**Example output:**

```text
Enter a number: 25
Original value: 25
Converted value: 25
Original type: <class 'str'>
Converted type: <class 'int'>
```

**Observation:** `input()` returns a string, while `int()` converts it into an integer.

**2: Calculation**

**Objective:** Calculate a product subtotal and discount percentage.

```python
price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))

subtotal = price * quantity

discount_percentage = 10

discount = subtotal * discount_percentage / 100

final_amount = subtotal - discount

print("Subtotal:", subtotal)
print("Discount:", discount)
print("Final Amount:", final_amount)
```

**Example output:**

```text
Enter product price: 100
Enter quantity: 5
Subtotal: 500.0
Discount: 50.0
Final Amount: 450.0
```

**Observation:** Mathematical operations are performed on numerical values.

**3: Manipulation**

**Objective:** Clean and standardise a name.

```python
name = input("Enter your name: ")

cleaned_name = name.strip()

uppercase_name = cleaned_name.upper()

lowercase_name = cleaned_name.lower()

proper_name = cleaned_name.title()

print("Original:", name)
print("Cleaned:", cleaned_name)
print("Uppercase:", uppercase_name)
print("Lowercase:", lowercase_name)
print("Proper Case:", proper_name)
```

**Example output:**

```text
Enter your name:    kEERTHIVASAN

Original:    kEERTHIVASAN
Cleaned: kEERTHIVASAN
Uppercase: KEERTHIVASAN
Lowercase: keerthivasan
Proper Case: Keerthivasan
```

**Observation:** Manipulation changes the appearance of existing text.

**Transformation**

**Objective:** Convert a sentence into a list of words.

```python
sentence = input("Enter a sentence: ")

words = sentence.split()

print("Original sentence:", sentence)
print("Transformed list:", words)
print("Data type:", type(words))
```

**Example output:**

```text
Enter a sentence: I am learning Python

Original sentence: I am learning Python
Transformed list: ['I', 'am', 'learning', 'Python']
Data type: <class 'list'>
```

**Observation:** The original string is transformed into a list.

**5: Iteration**

**Objective:** Display each word separately using a loop.

```python
sentence = "I am learning Python"

words = sentence.split()

for word in words:
    print(word)
```

**Output:**

```text
I
am
learning
Python
```

**Observation:** The loop accesses each element in the list and performs the same operation.


**Build a Product Processing Program**

**Objective:** Combine at least three processing activities in one program.

**Requirements:**

1. Accept product names and prices.
2. Clean product names.
3. Convert prices into numbers.
4. Store product information in a list.
5. Calculate the total price.
6. Display every product using iteration.

**Python Program**

```python
products = []

total = 0

for i in range(3):

    name = input("Enter product name: ")

    name = name.strip().title()

    price = float(input("Enter product price: "))

    products.append([name, price])

    total = total + price


print("\n----- SHOPPING BILL -----")

for product in products:

    print("Product:", product[0])
    print("Price:", product[1])

print("-------------------------")

print("Total Amount:", total)
```

**Example Output**

```text
Enter product name: apple
Enter product price: 50

Enter product name: ORANGE
Enter product price: 40

Enter product name: mango
Enter product price: 60

----- SHOPPING BILL -----

Product: Apple
Price: 50.0

Product: Orange
Price: 40.0

Product: Mango
Price: 60.0

-------------------------

Total Amount: 150.0
```
