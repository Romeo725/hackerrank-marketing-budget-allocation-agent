# Entry point
# Load data
# Run analysis
# Generate recommendations
import pandas as pd

df = pd.read_csv("data/marketing_requests.csv")

print("COLUMNS:")
for col in df.columns:
    print(col)

print("\nFIRST ROW:")
print(df.iloc[0])
