
import pandas as pd

# Read Excel file
file = "mybook.xlsx"

# Read Sheet1
df = pd.read_excel(file, sheet_name="Sheet1")

# Display data
print("EXCEL DATA")
print(df)

# Display column names
print("\nCOLUMN NAMES")
print(df.columns)

# Display first 5 records
print("\nFIRST 5 RECORDS")
print(df.head())

# Display number of rows and columns
print("\nSHAPE OF DATA")
print(df.shape)
