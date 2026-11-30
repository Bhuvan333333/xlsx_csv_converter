# XLSX to CSV Converter

## Description

This Python script converts Excel workbooks or Google Sheets into CSV files.

It reads every sheet in the workbook and creates a separate CSV file for each sheet inside an output directory.

## Features

- Supports local `.xlsx` files.
- Supports Google Sheets links.
- Converts all sheets in the workbook.
- Creates one CSV file per sheet.
- Creates an output directory automatically.
- Assumes each sheet contains a single header row.

## Requirements

- Python 3
- pandas
- openpyxl

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Local Excel file

```bash
python converter.py employees.xlsx
```

### Google Sheet

```bash
python converter.py "https://docs.google.com/spreadsheets/d/YOUR_SHEET_ID/edit"
```

Google Sheets must be accessible to the script. Link-accessible sheets can be exported without Google authentication.

## Output

For a local file named `employees.xlsx`, the output will be:

```text
employees/
├── Employees.csv
├── Departments.csv
└── Salaries.csv
```

For Google Sheets, the output directory is named using the spreadsheet ID.

## How it works

1. Accepts an Excel file path or Google Sheets URL as a command-line argument.
2. Identifies the input type.
3. Creates an output directory.
4. Reads all sheets using pandas.
5. Converts each sheet to a CSV file.
6. Prints a success message after conversion.

## Example

```bash
python converter.py employees.xlsx
```

Output:

```text
All sheets converted to CSV successfully!
```
