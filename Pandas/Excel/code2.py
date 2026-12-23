
import pandas as pd

file = "mybook.xlsx"

# Read all sheets
sheets = pd.read_excel(file, sheet_name=None)

# Display each sheet
for sheet_name, data in sheets.items():

    print("\nSheet Name:", sheet_name)

    print(data)

    print("-" * 40)
