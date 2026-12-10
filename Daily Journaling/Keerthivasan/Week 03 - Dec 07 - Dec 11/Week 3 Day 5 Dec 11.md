**1. What is Data Cleansing?**

Data cleansing is the process of identifying, correcting, standardizing, or removing inaccurate, incomplete, duplicate, and inconsistent information from a dataset.

The objective is to make data accurate, consistent, complete, and suitable for analysis.

**Example**

Consider the following customer database:

| Customer ID | Customer Name | Email | Phone |
|---|---|---|---|
| C001 | john doe | JOHN@GMAIL.COM | 9876543210 |
| C002 | Sarah Smith | sarah@gmail.com | 987-654-3211 |
| C001 | John Doe | john@gmail.com | 9876543210 |
| C003 |  David Kumar | | 9876543212 |
| C004 | PRIYA SHARMA | priya@gmail.com | |

1. Duplicate customer ID: C001.
2. Inconsistent name formatting.
3. Inconsistent email capitalization.
4. Missing email address.
5. Missing phone number.
6. Extra spaces in customer names.
7. Inconsistent phone number formats.

**After Cleansing**

| Customer ID | Customer Name | Email | Phone |
|---|---|---|---|
| C001 | John Doe | john@gmail.com | 9876543210 |
| C002 | Sarah Smith | sarah@gmail.com | 9876543211 |
| C003 | David Kumar | Not Provided | 9876543212 |
| C004 | Priya Sharma | priya@gmail.com | Not Provided |

The dataset is now more consistent and easier to analyze.

**Important:** Data cleansing does not always mean deleting information. Sometimes the correct approach is to preserve missing values, flag invalid records, or investigate suspicious information.

**2. Why is Data Cleansing Important?**

**Garbage In, Garbage Out (GIGO)**

GIGO means that poor-quality input data produces unreliable analytical results.

For example:

A hospital maintains 10,000 patient records.

However:
- 500 records have missing age values.
- 200 patients have duplicate records.
- 300 records have incorrectly formatted dates.
- 100 records have invalid patient IDs.

If we calculate statistics without addressing these issues, the results might be misleading.

**Benefits of Data Cleansing**

1. Improves data accuracy.
2. Reduces errors in analysis.
3. Improves decision-making.
4. Reduces manual correction and rework.
5. Improves consistency across datasets.
6. Supports reliable reporting.
7. Improves data integrity.

**3. Common Data Quality Issues**

There are seven major categories of data quality issues.

**A. Missing Values**

Missing values occur when information is unavailable in a particular field.

Example:

| Patient ID | Patient Name | Age | Blood Group |
|---|---|---|---|
| P001 | Arun | 25 | O+ |
| P002 | Priya | | A+ |
| P003 | Kumar | 32 | |
| P004 | Divya | 28 | B+ |

Here:
- P002 has a missing age.
- P003 has a missing blood group.

**Excel Formula**

Count missing values:

=COUNTBLANK(C2:C100)

Replace blank values:

=IF(C2="","Not Provided",C2)

**How to Handle Missing Values**

- Replace with "Not Provided" when appropriate.
- Retrieve information from a reliable source.
- Flag records for investigation.
- Use statistical imputation only when appropriate.
- Leave values missing when replacement would introduce misleading information.

**Important:** A missing patient age should not automatically be replaced with zero because zero is a meaningful numerical value.

**B. Duplicates**

Duplicates occur when the same record appears multiple times.

**1. Exact Duplicates**

Every column contains identical information.

| ID | Name | Email |
|---|---|---|
| C001 | Arun | arun@gmail.com |
| C001 | Arun | arun@gmail.com |

**2. Partial Duplicates**

Records represent the same entity, but some information differs.

| ID | Name | Email |
|---|---|---|
| C001 | Arun Kumar | arun@gmail.com |
| C001 | ARUN KUMAR | arun@gmail.com |

**Identify Duplicates**

=COUNTIF($A$2:A2,A2)>1

Check both ID and customer name:

=OR(COUNTIF($A$2:A2,A2)>1,COUNTIF($B$2:B2,B2)>1)

**Remove Duplicates**

Excel:

Data → Remove Duplicates

Select the columns that determine whether a record is duplicated.

**Important:** Establish what uniquely identifies a record before removing duplicates.

For example, a patient may have multiple hospital visits. Do not remove legitimate visits simply because the patient ID appears multiple times.

**C. Inconsistent Formats**

The same information may be represented differently.

Example:

| Customer | Phone |
|---|---|
| Arun | 9876543210 |
| Priya | 987-654-3211 |
| Kumar | (987) 654-3212 |

All three represent phone numbers, but their formats differ.

Dates may also appear as:

- 10-12-2026
- 10/12/2026
- 2026-12-10

**Standardization**

Names:

=PROPER(TRIM(A2))

Emails:

=LOWER(TRIM(B2))

Phone numbers:

Use SUBSTITUTE to remove unwanted characters and standardize the format.

The objective is to establish one standard format and apply it consistently.

**D. Incorrect Data Types**

This occurs when information is stored using the wrong data type.

Example:

| Product | Price |
|---|---|
| Laptop | 45000 |
| Mouse | '500 |
| Keyboard | '1200 |

The second and third prices may be stored as text instead of numbers.

**Conversion**

=VALUE(B2)

This converts numeric text into an actual number.

**Why Does This Matter?**

If numbers are stored as text, calculations such as SUM and AVERAGE may produce incorrect or incomplete results.

**Important:** Identifiers such as customer IDs and patient IDs should generally remain text.

For example:

00123 should not become 123 because leading zeros may be important.

**E. Wrong Spellings and Typos**

Example:

| Customer | City |
|---|---|
| Arun | Chennai |
| Priya | Chenai |
| Kumar | Chenai |
| Divya | Chennai |

The spelling "Chenai" is incorrect.

This creates problems when grouping customers by city.

**How to Handle**

- Compare values against approved reference lists.
- Use Excel Data Validation.
- Use Find and Replace for confirmed errors.
- Manually investigate ambiguous values.

Never automatically correct unfamiliar names or addresses without verification.

**F. Extra Spaces and Special Characters**

Example:

| Original | Problem |
|---|---|
| ` Arun ` | Leading and trailing spaces |
| `John    Doe` | Multiple spaces |
| `PRIYA` | Inconsistent capitalization |
| `arun@gmail.com ` | Trailing space |


| Function | Purpose |
|---|---|
| TRIM | Removes unnecessary ordinary spaces |
| CLEAN | Removes many non-printing characters |
| SUBSTITUTE | Replaces specific characters |
| PROPER | Capitalizes the first letter of each word |
| LOWER | Converts text to lowercase |
| UPPER | Converts text to uppercase |

**Examples**

=PROPER(TRIM(A2))

For non-breaking spaces:

=TRIM(SUBSTITUTE(A2,CHAR(160)," "))

This is useful when copying information from websites or external systems.

**G. Incorrect Codes and References**

This issue occurs when identifiers do not match their corresponding master datasets.

Example:

**Customer Master**

| Customer ID | Customer Name |
|---|---|
| C001 | Arun |
| C002 | Priya |
| C003 | Kumar |

**Sales Table**

| Sale ID | Customer ID |
|---|---|
| S001 | C001 |
| S002 | C002 |
| S003 | C009 |

C009 does not exist in the Customer Master.

Therefore, it is an invalid reference.

**Formula**

=IF(COUNTIF(CustomerMaster!A:A,B2)=0,"Invalid ID","Valid ID")

This is called a referential integrity check.

A record can be correctly formatted but still contain an invalid reference.

**4. The Six Phases of Data Cleansing**

A professional data analyst follows a systematic workflow instead of immediately applying formulas.

**Data Profiling**

Data profiling is the process of examining a dataset to understand its structure, contents, patterns, distributions, and existing quality.

1. How many records exist?
2. How many columns exist?
3. Which columns contain missing values?
4. Which columns contain duplicates?
5. What are the data types?
6. Are there unusual values?
7. Are values following consistent patterns?

Total records:

=COUNTA(A2:A5001)

Missing values:

=COUNTBLANK(B2:B5001)

Unique customer IDs:

=COUNTA(UNIQUE(A2:A5001))

Minimum age:

=MIN(C2:C5001)

Maximum age:

=MAX(C2:C5001)

| Metric | Result |
|---|---:|
| Total records | 5000 |
| Total columns | 6 |
| Missing emails | 120 |
| Missing phone numbers | 85 |
| Duplicate customer IDs | 45 |
| Invalid email formats | 32 |

**Objective:** Understand the original dataset before making any changes.

**Issue Identification**

Issue identification is the process of systematically finding and categorizing data quality problems.

Profiling helps us understand the dataset.

Issue identification helps us determine exactly what is wrong.

**Example**

| Issue | Affected Records | Severity |
|---|---:|---|
| Missing email | 120 | Medium |
| Duplicate customer IDs | 45 | High |
| Invalid email format | 32 | Medium |
| Incorrect phone format | 250 | Low |
| Missing customer names | 12 | High |

**High Severity**
- Missing patient IDs.
- Duplicate patient records affecting patient counts.
- Incorrect medical measurements.

**Medium Severity**
- Missing email addresses.
- Invalid phone numbers.

**Low Severity**
- Inconsistent capitalization.
- Extra spaces.

Severity depends on the intended use of the dataset.

**Defining Cleaning Rules**

This phase involves establishing specific rules for correcting each identified problem.


| Issue | Cleaning Rule | Excel Function |
|---|---|---|
| Extra spaces | Remove unnecessary spaces | TRIM |
| Inconsistent names | Standardize capitalization | PROPER |
| Inconsistent emails | Convert to lowercase | LOWER |
| Missing values | Replace when appropriate | IF |
| Duplicate records | Keep first valid occurrence | COUNTIF |
| Text numbers | Convert into numeric values | VALUE |
| Invalid emails | Flag for review | IF, AND, FIND |

**What is Reversible Cleaning?**

Reversible cleaning means preserving the original information so that changes can be reviewed or undone.

Recommended worksheet structure:

1. Original_Data
2. Cleaned_Data
3. Cleaning_Log

Never overwrite the original dataset.

**Applying Cleaning**

This phase involves executing the predefined cleaning rules.

**Examples**

Customer Name:

=PROPER(TRIM(B2))

Email:

=LOWER(TRIM(C2))

Missing Email:

=IF(TRIM(C2)="","Not Provided",LOWER(TRIM(C2)))

Duplicate Identification:

=IF(COUNTIF($A$2:A2,A2)>1,"Remove","Keep")

**What is an Audit Trail?**

An audit trail is a record of changes made during the cleaning process.

Example:

| Step | Column | Action | Records Affected |
|---|---|---|---:|
| 1 | Customer Name | TRIM + PROPER | 340 |
| 2 | Email | LOWER + TRIM | 450 |
| 3 | Phone | Standardized format | 250 |
| 4 | Customer ID | Duplicate identification | 45 |
| 5 | Email | Missing values flagged | 120 |

This helps another analyst understand what was changed.

**Validation**

Validation is the process of checking whether the cleaning process was successful and whether the final dataset meets predefined quality standards.

**Difference Between Cleaning and Validation**

- Cleaning: Fixing identified problems.
- Validation: Checking whether the fixes were successful.

| Validation | Purpose |
|---|---|
| Record count comparison | Identify unexpected record loss |
| Duplicate check | Confirm duplicate handling |
| Missing value check | Identify remaining missing values |
| Format check | Ensure consistency |
| Data type check | Confirm appropriate data types |
| Reference check | Identify invalid IDs |
| Sample verification | Manually inspect records |


| Metric | Before Cleaning | After Cleaning |
|---|---:|---:|
| Total records | 500 | 480 |
| Duplicate records | 20 | 0 |
| Missing emails | 35 | 0* |
| Inconsistent names | 120 | 0 |
| Invalid phone formats | 80 | 0 |

*Missing emails were replaced with "Not Provided". This does not mean the actual email addresses were recovered.*

The record count decreased because 20 confirmed duplicate records were removed.

This is an expected change.

**Documentation**

Documentation means recording the entire cleansing process, including problems identified, rules applied, changes made, and validation results.

1. What was the original dataset?
2. What problems were identified?
3. What cleaning rules were applied?
4. Which records were affected?
5. How was the final dataset validated?
6. What problems remain unresolved?

**1. Data Dictionary**

Explains what each column means and how it should be represented.

**2. Data Quality Report**

Explains the overall quality of the dataset and the results of cleansing.

**3. Audit Trail**

Records the individual changes made during cleansing.

**5. Understanding a Data Dictionary**

A data dictionary is a centralized reference that describes every field or column in a dataset.

Think of it as an instruction manual for your dataset.

**Example: Customer Database**

| Field Name | Data Type | Format | Description | Quality Rule |
|---|---|---|---|---|
| Customer_ID | Text | C001 | Unique customer identifier | Cannot be blank |
| Customer_Name | Text | Proper Case | Customer's full name | Cannot be blank |
| Email | Text | lowercase@email.com | Customer email | Must follow email structure |
| Phone | Text | 10 digits | Customer phone number | Must contain 10 digits |
| Age | Number | Integer | Customer age | Must be within defined range |
| City | Text | Proper Case | Customer location | Must match approved city list |

**6. Understanding a Data Quality Report**

A data quality report communicates the results of the cleansing process to stakeholders.

**Q1. What are the critical data quality issues for your industry?**

Considering healthcare and biomedical data analytics, the following issues are particularly important.

| Data Quality Issue | Healthcare Example | Potential Impact |
|---|---|---|
| Missing values | Missing patient age | Incomplete statistical analysis |
| Duplicate records | Same patient registered twice | Incorrect patient counts |
| Incorrect data types | Blood pressure stored as text | Calculation errors |
| Inconsistent formats | Different date formats | Incorrect chronological analysis |
| Incorrect values | Patient age entered as 250 | Misleading analysis |
| Invalid references | Test result linked to incorrect patient ID | Incorrect patient association |
| Inconsistent units | Glucose recorded in different units | Incorrect comparisons |
| Missing timestamps | Missing test collection time | Incorrect time-based analysis |

In healthcare data analytics, the most critical issues are inaccurate patient identifiers, duplicate patient records, missing clinical measurements, inconsistent units, incorrect dates, and invalid references.

These issues can affect clinical research, statistical analysis, disease surveillance, and healthcare decision-making.

For example, if a dataset contains duplicate patient records, the number of reported disease cases might be higher than the actual number of patients.

Similarly, missing or incorrect clinical measurements can produce misleading research findings.

Therefore, healthcare datasets require strict validation, standardized formats, accurate identifiers, and proper documentation before analysis.

**Q2. How would you systematically clean a large messy dataset?**

I would follow a six-phase data cleansing methodology.

**Step 1: Profiling**

First, I would examine the dataset to understand its structure, record count, data types, missing values, duplicates, and distributions.

**Step 2: Issue Identification**

I would identify and categorize data quality issues such as missing values, incorrect formats, duplicates, invalid references, and inconsistent entries.

**Step 3: Defining Cleaning Rules**

I would establish specific cleaning rules for each issue and document the expected output.

**Step 4: Applying Cleaning**

I would create a separate cleaned dataset and systematically apply the required transformations using Excel, Python, or SQL, depending on the dataset size and complexity.

**Step 5: Validation**

I would compare the original and cleaned datasets, check record counts, identify remaining errors, and manually inspect sample records.

**Step 6: Documentation**

Finally, I would document the cleaning process, create a data dictionary, maintain an audit trail, and prepare a data quality report.

This approach ensures that the cleaning process is systematic, reproducible, and transparent.

**Q3. What would your data dictionary look like for your business?**

Consider a hospital patient database.

| Field | Data Type | Expected Format | Description | Quality Rule |
|---|---|---|---|---|
| Patient_ID | Text | P001 | Unique patient identifier | Must be unique |
| Patient_Name | Text | Proper Case | Patient's name | Cannot be blank |
| Age | Integer | 0–120 | Patient age | Must be within defined range |
| Gender | Category | Approved categories | Patient gender | Must follow defined values |
| Blood_Group | Category | A+, A-, B+, B-, AB+, AB-, O+, O- | Blood group | Must match approved values |
| Test_Date | Date | YYYY-MM-DD | Date of medical test | Must be a valid date |
| Glucose_Level | Number | Defined measurement unit | Blood glucose measurement | Must satisfy the study's validation range |
| Diagnosis | Text/Category | Approved terminology | Medical diagnosis | Must follow study coding rules |

A healthcare data dictionary would contain the field name, data type, expected format, business meaning, acceptable values, data source, and quality requirements for every column.

For example, Patient_ID should be a unique text identifier, whereas Age should be stored as an integer.

Similarly, Blood_Group should contain only approved blood group categories.

A data dictionary ensures that different analysts understand and interpret the dataset consistently.

It also provides a reference for developing data validation rules and maintaining data quality.

**Q4. How do you validate that cleaned data is correct?**

I would validate cleaned data using multiple checks.

1. **Record Count Comparison:** Compare the number of records before and after cleaning to identify unexpected data loss.

2. **Duplicate Validation:** Check whether duplicate records have been appropriately handled.

3. **Missing Value Validation:** Identify remaining missing values and confirm that they are handled according to the defined rules.

4. **Format Validation:** Ensure names, dates, emails, phone numbers, and other fields follow consistent formats.

5. **Data Type Validation:** Confirm that numbers, dates, and identifiers are stored using appropriate data types.

6. **Reference Validation:** Verify that foreign keys and identifiers match their respective master datasets.

7. **Sample Verification:** Manually inspect a sample of records and compare the original and cleaned values.

Finally, I would document all validation results and identify any remaining issues.

**Important:** A dataset is not considered correct simply because Excel displays no errors. Validation must also check whether the information is logically and factually accurate.
