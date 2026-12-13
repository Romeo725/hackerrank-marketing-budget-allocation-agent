# Entry point
# Load data
# Run analysis
# Generate recommendations
import pandas as pd

df = pd.read_csv("data/marketing_requests.csv")

print("\nColumns:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head())
