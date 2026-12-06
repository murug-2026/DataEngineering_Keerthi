# Day 2 — Data Sources and Formats

## Learning Objectives

By the end of the day, you should be able to:

- Identify common operational and file-based data sources.
- Compare CSV, Excel, JSON, XML, and database sources at a conceptual level.
- Explain what an API provides without needing to build or call one.
- Select a suitable source format for a simple business scenario and explain the trade-offs.

## Conceptual Understanding (2 hours)

Answer each main question and follow-up using safe sample files or diagrams.

### 1. Sources in an organization

- **Question:** What is a data source?
  - **Follow-up:** Which systems might create order, customer, product, or employee data?
- **Question:** Why might the same business have several data sources?
  - **Follow-up:** What challenges appear when different systems use different identifiers or update schedules?
- **Question:** What is an operational database designed to support?
  - **Follow-up:** Why might an organization copy or prepare data before reporting on it?

### 2. Files and structured formats

- **Question:** How does a CSV file represent rows and columns?
  - **Follow-up:** What can go wrong with delimiters, dates, number formats, or text containing commas?
- **Question:** How is an Excel workbook different from a CSV file?
  - **Follow-up:** What can an Excel workbook contain that a CSV cannot, and what might be harder to process automatically?
- **Question:** What do JSON and XML represent?
  - **Follow-up:** Why can nested data be less straightforward to analyze as a table?
- **Question:** What is Parquet used for at a high level?
  - **Follow-up:** Why might it be useful for analytical workloads, even though a beginner may not open it like a spreadsheet?

### 3. APIs and source choice

- **Question:** What is an API in a data-source context?
  - **Follow-up:** How can an API let one application request data from another?
- **Question:** What business and technical questions should be asked before using a source?
  - **Follow-up:** Who owns it, how often does it change, what format does it provide, and what access is permitted?
- **Question:** Is one format always best?
  - **Follow-up:** How do volume, structure, update frequency, readability, and system support affect the choice?

## Hands-On Practice (2 hours)

### Exercise: Inspect and compare sample sources

1. Use provided, non-sensitive examples of a CSV file, Excel workbook, JSON document, and XML document. Do not connect to a real API or use credentials.
2. For each sample, record its source, file structure, fields, update pattern if known, and likely business use.
3. Open the CSV and Excel examples and identify headers, records, data types, and any formatting ambiguity.
4. Inspect the JSON/XML examples as text and identify the repeated records and nested elements.
5. Build a comparison matrix with strengths, limitations, and a scenario where the format would be useful.
6. Describe what additional questions would be needed before ingesting a database or API source.

### Expected Output

A source inventory and a format comparison matrix covering databases, APIs, CSV, Excel, JSON, and XML; include Parquet as a conceptual comparison if relevant.

## Reflection & Consolidation (1 hour)

### Reflection Questions

- [ ] Which sample was easiest to understand as rows and columns? Why?
- [ ] Which format required the most interpretation?
- [ ] Why should the source owner and refresh schedule be known?
- [ ] What would you check before combining two sources?

### Documentation Task

Write a short recommendation for one business scenario, naming a suitable source and format and explaining its limitations.

## Daily Checklist

**Conceptual Understanding**

- [ ] Distinguished database, file, and API sources.
- [ ] Explained CSV, Excel, JSON, and XML structures.
- [ ] Described Parquet at a conceptual level without treating it as a spreadsheet.

**Hands-On Practice**

- [ ] Inspected the provided sample files safely.
- [ ] Created a source inventory and format comparison matrix.
- [ ] Listed questions about ownership, access, format, and refresh frequency.

**Reflection and Documentation**

- [ ] Answered the reflection questions.
- [ ] Wrote a source/format recommendation with trade-offs.

## Reference Resources

- [Month 3 course outline](../../../course_plan.md)
- [Week 9 expanded reference](<../../../local/Week 9 - All.md>)
- Use the supplied JSON/XML samples and a reference introduction to CSV and JSON formats; avoid uploading business or personal data to online viewers.

## Next Steps

Tomorrow, compare the two common ways of arranging extraction, transformation, and loading work: ETL and ELT.
