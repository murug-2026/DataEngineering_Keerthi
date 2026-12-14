**1. What is a Lookup?**

A lookup means finding information in one dataset using a value from another dataset.
Real-world example

Imagine you work for an e-commerce company.

A customer purchases a laptop.

Your Sales Transaction table contains:

|Order_ID|	Customer_ID|	Product_ID|	Quantity|
|---|---|---|---|
|ORD001	|CUST001|	PROD001|	2|


But this table doesn't contain:
- Customer name
- Customer city
- Product name
- Product price

That information is stored separately.

Customer Master

|Customer_ID|	Customer_Name|	City|
|---|---|---|
CUST001|	Arun Kumar|	Chennai|
CUST002|	Priya Sharma|	Bengaluru|


Product Master

|Product_ID|	Product_Name|	Price|
|---|---|---|
PROD001|	Laptop|	55000|
PROD002|	Mouse|	750|

Now, using the Customer ID, we retrieve the customer name.

Using the Product ID, we retrieve the product name and price.

This process is called a lookup.

**Why do we need lookups?**

Imagine storing the customer name, city, phone number, and address in every single sales record.

If Arun makes 100 purchases, his information would be repeated 100 times.

This creates problems:
1. Data duplication.
2. Increased storage requirements.
3. Inconsistent information.
4. Difficult data maintenance.
5. More chances of human error.
Instead, businesses separate their information into master tables and transaction tables.

Remember: A lookup connects information without requiring you to manually copy everything into one table.

There are three important relationship types.

**2. One-to-One Relationship (1:1)**

One record in Table A is associated with exactly one record in Table B.
Example: 
Employee and Employee ID Card

|Employee_ID|	Employee_Name|
|---|---|
|EMP001|	Arun|
EMP002|	Priya|
EMP003|	Rahul|

Employee ID Card:

|Card_ID|	Employee_ID|
|---|---|
CARD001|	EMP001|
CARD002|	EMP002|
CARD003|	EMP003|

Here:
- One employee has one ID card.
- One ID card belongs to one employee.
Therefore:

Employee (1) → Employee ID Card (1)

Business applications

- Employee and identity card.
- Patient and unique patient profile.
- User and account profile.

One-to-one relationships are relatively uncommon in practical database designs.

Sometimes information is separated into two tables for security or organizational reasons.

**3. One-to-Many Relationship (1:M)**

This is one of the most important database relationships.

One record in Table A can connect to multiple records in Table B.

Example: Customer and Sales

Customer Master:

|Customer_ID|	Customer_Name|
|---|---|
CUST001|	Arun Kumar|
CUST002|	Priya Sharma|
CUST003|	Rahul Verma|

Sales Transaction:

|Order_ID|	Customer_ID|	Amount|
|---|---|---|
ORD001|	CUST001|	55000|
ORD002|	CUST001|	12000|
ORD003|	CUST001|	2500|
ORD004|	CUST002|	750|
ORD005|	CUST003|	1800|

Notice something?

CUST001 appears three times in Sales Transactions.

Why?

Because Arun made three purchases.

But Arun appears only once in Customer Master.

Therefore:

Customer Master (1) → Sales Transactions (Many)
Business applications
- One customer can make multiple purchases.
- One employee can handle multiple projects.
- One supplier can supply multiple products.
- One hospital can treat multiple patients.
This is the most common relationship you'll encounter in business datasets.

**4. Many-to-One Relationship (M:1)**

This is simply the same relationship viewed from the opposite direction.

Consider Sales Transactions.

|Order_ID|	Customer_ID|
|---|---|
ORD001|	CUST001|
ORD002|	CUST001|
ORD003|	CUST002|
ORD004|	CUST003|

From the Sales perspective:

Multiple sales transactions belong to one customer.

Therefore:

Sales Transactions (Many) → Customer Master (1)

**Difference between 1:M and M:1**

|One-to-Many|	Many-to-One|
|---|---|
|Customer → Sales|	Sales → Customer|
One customer has many sales|	Many sales belong to one customer|
Viewed from master table	|Viewed from transaction table|

They describe the same relationship.

**5. What about Many-to-Many?**

One customer can purchase many products.

One product can be purchased by many customers.

Therefore:

Customer ↔ Product = Many-to-Many

Example:

|Customer|	Product|
|---|---|
Arun|	Laptop|
Arun|	Mouse|
Priya|	Laptop|
Priya|	Keyboard|


This relationship is usually implemented using an intermediate transaction or junction table.

Our Sales Transaction table acts as that connecting table.

**6. What is a Master Table?**

A master table stores information about individual entities.

An entity is something a business wants to store information about.

Examples:
- Customer
- Product
- Employee
- Supplier
- Hospital
- Patient

Our Customer_Master

|Customer_ID|	Customer_Name|	City|	Region|
|---|---|---|---|
CUST001|	Arun Kumar|	Chennai|	South|
CUST002|	Priya Sharma|	Bengaluru|	South|
CUST003|	Rahul Verma|	Mumbai|	West|

Characteristics:
1. Contains unique customer records.
2. Customer IDs should not repeat.
3. Usually changes less frequently.
4. Acts as a reference for other datasets.

Our Product_Master

|Product_ID	|Product_Name|	Category|	Price|
|---|---|---|---|
PROD001|	Laptop|	Electronics|	55000|
PROD002|	Wireless Mouse|	Accessories|	750|
PROD003|	Mechanical Keyboard|	Accessories|	2500|

Characteristics:
1. Each product has a unique ID.
2. Product information is stored centrally.
3. Multiple transactions can refer to the same product.
Think of a master table as a dictionary containing information about things.

**7. What is a Transactional Table?**

A transactional table records business activities or events.

Examples:
- Sales
- Purchases
- Hospital appointments
- Payments
- Orders
- Employee attendance

Our Sales_Transactions table:

|Order_ID|	Customer_ID|	Product_ID|	Quantity|
|---|---|---|---|
ORD001|	CUST001|	PROD001|	2|
ORD002|	CUST002|	PROD004|	1|
ORD003|	CUST003|	PROD007|	3|
ORD004|	CUST001|	PROD002|	5|

Characteristics:
1. Contains business events.
2. Records can grow continuously.
3. Customer IDs can repeat.
4. Product IDs can repeat.
5. References master tables.

**Master vs Transactional**

|Feature	|Master Table|	Transaction Table|
|---|---|---|
Purpose|	Stores entity information|	Stores activities|
Records|	Unique entities	|Individual events|
Duplicate IDs|	Usually not allowed for primary keys|	Allowed for foreign keys|
Growth	|Relatively stable|	Continuously grows|
Example|	Customer Master|	Sales Transactions|

A customer ID can appear 100 times in Sales Transactions.

That is not a data quality problem.

But if the same customer ID appears twice in Customer Master, that is a potential data quality problem.

**PRIMARY KEY AND FOREIGN KEY**

**8. What is a Primary Key?**

A primary key uniquely identifies each record in a table.

Think of it as an identification number.

**Example**

| Customer_ID | Customer_Name |
|---|---|
| CUST001 | Arun Kumar |
| CUST002 | Priya Sharma |
| CUST003 | Rahul Verma |

Here, `Customer_ID` is the primary key.

Why?

Because each customer has a different ID.

Requirements of a Good Primary Key

A primary key should:

1. Be unique.
2. Never be blank.
3. Remain stable.
4. Identify exactly one record.
5. Have a consistent format.

**How to Check Duplicates in Excel**

Suppose Customer_ID is in column A.

Enter:

```excel
=COUNTIF(A:A,A2)
```

Possible outputs:

| Customer_ID | Output |
|---|---:|
| CUST001 | 1 |
| CUST002 | 1 |
| CUST003 | 1 |

If the output is greater than 1, the ID is duplicated.

You can also use:

```excel
=IF(COUNTIF(A:A,A2)>1,"Duplicate","Unique")
```

**9. What is a Foreign Key?**

A foreign key is a field in one table that references the primary key of another table.

**Example**

**Customer Master**

| Customer_ID | Customer_Name |
|---|---|
| CUST001 | Arun Kumar |
| CUST002 | Priya Sharma |

**Sales Transactions**

| Order_ID | Customer_ID |
|---|---|
| ORD001 | CUST001 |
| ORD002 | CUST001 |
| ORD003 | CUST002 |

In Customer Master:

`Customer_ID` = Primary Key.

In Sales Transactions:

`Customer_ID` = Foreign Key.

Because Sales Transactions uses Customer_ID to refer to Customer Master.

**Primary Key vs Foreign Key**

| Primary Key | Foreign Key |
|---|---|
| Uniquely identifies a record | References another table |
| Must be unique | Can contain duplicates |
| Cannot be blank | May be blank only if the relationship is optional |
| Found in master table | Commonly found in transaction table |

**WHAT BREAKS LOOKUPS?**

There are five important problems.

**Duplicate IDs**

**Customer Master**

| Customer_ID | Customer_Name |
|---|---|
| CUST001 | Arun Kumar |
| CUST001 | Arun Raj |

Which Arun should Excel return?

VLOOKUP generally returns the first matching record.

This creates incorrect or ambiguous results.

Check duplicates before performing lookups.

```excel
=COUNTIF(A:A,A2)
```
**11. Blank IDs**

**Customer Master**

| Customer_ID | Customer_Name |
|---|---|
| CUST001 | Arun |
| (Blank) | Priya |
| CUST003 | Rahul |

A blank primary key cannot reliably identify a customer.

Check blank IDs:

```excel
=COUNTBLANK(A2:A16)
```

Expected result: `0`.

---

**12. Extra Spaces**

Consider:

**Customer Master:**

`CUST001`

**Sales Transaction:**

`CUST001 `

The second value contains an extra space.

Excel may fail to find the expected match.

**TRIM**

```excel
=TRIM(A2)
```

TRIM removes unnecessary leading and trailing spaces and reduces repeated ordinary spaces between words.

**13. Different Data Types**

Consider:

| Master Table | Sales Table |
|---|---|
| 123 (Number) | "123" (Text) |

Although both look identical, Excel may treat them differently in lookup operations.

```excel
=ISTEXT(A2)
```

```excel
=ISNUMBER(A2)
```

If one returns TRUE and the other returns FALSE, the values have different data types.

**Convert Both Columns into a Consistent Format**

For numeric text:

```excel
=VALUE(A2)
```

For text:

```excel
=TEXT(A2,"0")
```

**Important:** IDs containing leading zeros should generally be preserved as text.

**14. Broken Foreign Keys**

This happens when a transaction references a customer or product that does not exist in the master table.

**Example**

**Sales Transaction**

| Order_ID | Customer_ID |
|---|---|
| ORD001 | CUST001 |
| ORD002 | CUST999 |

**Customer Master**

| Customer_ID | Customer_Name |
|---|---|
| CUST001 | Arun Kumar |
| CUST002 | Priya Sharma |

CUST999 doesn't exist.

This is called an orphaned record or broken foreign-key reference.

**COUNTIF**

In Sales Transactions, create a new column called `Customer_Validation`.

Enter:

```excel
=IF(COUNTIF(Customer_Master!A:A,B2)=0,"Invalid Customer","Valid")
```

This checks whether the Customer ID exists in Customer Master.

For products:

```excel
=IF(COUNTIF(Product_Master!A:A,C2)=0,"Invalid Product","Valid")
```

**VERTICAL VS HORIZONTAL LOOKUPS**

**15. Vertical Lookup**

Vertical means searching down a column.

**Example**

| Customer_ID | Name | City |
|---|---|---|
| CUST001 | Arun | Chennai |
| CUST002 | Priya | Bengaluru |
| CUST003 | Rahul | Mumbai |

You search for CUST002 vertically.

Excel finds the matching row and retrieves the name.

**Functions**

- VLOOKUP
- XLOOKUP
- INDEX + MATCH

**16. Horizontal Lookup**

Horizontal means searching across a row.

**Example**

| Information | Customer 1 | Customer 2 | Customer 3 |
|---|---|---|---|
| Customer_ID | CUST001 | CUST002 | CUST003 |
| Name | Arun | Priya | Rahul |
| City | Chennai | Bengaluru | Mumbai |

Here, customer information is arranged horizontally.

You search across the first row.

The traditional Excel function for this is HLOOKUP.

**Difference**

| Vertical | Horizontal |
|---|---|
| Searches down columns | Searches across rows |
| Records arranged in rows | Records arranged in columns |
| VLOOKUP | HLOOKUP |
| More common | Less common |

**Data Relationships in My Business**

Data relationships are important in business because they help connect information stored in different datasets. In a retail business, customer information, product information, and sales transactions are maintained separately to reduce duplication and improve data management.

There are three main tables in my business dataset: Customer Master, Product Master, and Sales Transactions.

The Customer Master table stores customer information, including Customer ID, Customer Name, City, and Region. Each customer has a unique Customer ID, which acts as the primary key. This ensures that every customer can be identified separately.

The Product Master table stores Product ID, Product Name, Category, and Price. Product ID is the primary key because each product has a unique identification number.

The Sales Transactions table records business activities. It contains Order ID, Customer ID, Product ID, and Quantity. Order ID is the primary key, while Customer ID and Product ID are foreign keys because they reference the Customer Master and Product Master tables.

These tables establish one-to-many relationships. One customer can make multiple purchases, and one product can appear in multiple sales transactions. Therefore, Customer Master and Product Master are the master tables, while Sales Transactions is the transactional table.

For example, when a customer purchases a laptop, the sales transaction records the Customer ID and Product ID. Using a lookup function, the customer's name can be retrieved from Customer Master, and the product price can be retrieved from Product Master. Excel functions such as VLOOKUP, XLOOKUP, and INDEX with MATCH can perform these operations.

However, data quality problems can affect lookup accuracy. Duplicate IDs, blank values, extra spaces, inconsistent data types, and incorrect foreign keys can prevent successful matching.

To prevent these problems, I would validate primary keys, remove unnecessary spaces using TRIM, check duplicates using COUNTIF, and verify foreign keys before performing lookups.

Proper data relationships help businesses maintain accurate information, reduce duplication, and create reliable reports for decision-making.