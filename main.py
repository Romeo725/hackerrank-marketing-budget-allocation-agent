# Entry point
# Load data
# Run analysis
# Generate recommendations
import pandas as pd

df = pd.read_csv("data/marketing_requests.csv")

print(df.columns.tolist())
print(df.head())
