import pandas as pd
import os
import sys

file_path = sys.argv[1]

# Create folder using the Excel file name
folder_name = os.path.splitext(os.path.basename(file_path))[0]
os.makedirs(folder_name, exist_ok=True)

# Read all sheets
sheets = pd.read_excel(file_path, sheet_name=None)

# Convert each sheet to CSV
for sheet_name, df in sheets.items():
    df.to_csv(f"{folder_name}/{sheet_name}.csv", index=False)

print("All sheets converted to CSV successfully!")
