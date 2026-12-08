
**1. What information does the program need from the user?**

The shopping bill calculator needs three inputs:
- Product name: Name of the product being purchased.
- Unit price: Cost of one unit of the product.
- Quantity: Number of units purchased.
For the extended exercise, it also needs a discount percentage.

**2. What data type should price and quantity use?**

- Price: float – because prices can contain decimal values (e.g., 49.99).
- Quantity: int – because the number of products is generally a whole number (e.g., 5).
Example:
price = float(input("Enter unit price: "))quantity = int(input("Enter quantity: "))


**3. Which statements collect input, perform processing and produce output?**

An IPO program has three main parts:
Stage	Purpose	Python example
Input	Collect information from the user	input()
Processing	Perform calculations or operations	total = price * quantity
Output	Display the result	print()


Example:
**Input**
product = input("Enter product name: ")
price = float(input("Enter unit price: "))
quantity = int(input("Enter quantity: "))
**Processing**
total = price * quantity
**Output**
print(f"Product: {product}")print(f"Total: {total}")


**4. What would happen if the entered values were used without conversion?**

The input() function always returns data as a string (str), even when the user enters numbers.

If we use the values without conversion, mathematical calculations may produce incorrect results or errors.

Example:
price = input("Enter price: ")quantity = input("Enter quantity: ")print(price * quantity)


This produces a TypeError because Python cannot multiply two strings.

We must convert the inputs using float() or int() before performing calculations.
 
**5. How can you check that the calculated total is correct?**

We can verify the calculated total by:
1. Manually calculating the expected result.
2. Comparing the expected result with the program's output.
3. Testing different prices and quantities.
4. Checking edge cases, such as zero quantity and decimal prices.

Example:

|Product	|Price|	Quantity|	Expected total|
|---|---|---|---|
|Pen	|10|	5|	50|
|Notebook	|45.50	|2	|91|
|Pencil|	5|	10|	50|

Python calculation:
total = price * quantity


**6. Extended Practice: Discount Calculation**

A discount reduces the original shopping bill.

Formulas:
discount_amount = total * discount_percentage / 100final_amount = total - discount_amount

Example:
- Product price = ₹100
- Quantity = 5
- Discount = 10%

**Calculations:**

- Original total = ₹100 × 5 = ₹500
- Discount amount = ₹500 × 10 / 100 = ₹50
- Final amount = ₹500 − ₹50 = ₹450