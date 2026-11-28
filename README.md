# XLSX to CSV Converter

A simple Python script that converts all sheets in an Excel (`.xlsx`) file into separate CSV files.

## Requirements

Install the required libraries:

```bash
pip install pandas openpyxl
```

## Usage

Run the script by passing the Excel file path as an argument:

```bash
python converter.py sample_data.xlsx
```

## How it works

- Takes an Excel file path as a command-line argument.
- Creates a folder using the Excel file name.
- Reads all sheets in the workbook.
- Converts each sheet into a separate CSV file.
- Saves all CSV files inside the created folder.

## Output Example

If the Excel file contains two sheets:

```text
sample_data/
├── Sheet1.csv
└── Sheet2.csv
```

## Technologies Used

- Python
- Pandas
- OpenPyXL
