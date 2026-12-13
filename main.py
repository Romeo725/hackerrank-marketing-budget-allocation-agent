# Entry point
# Load data
# Run analysis
# Generate recommendations
import pandas as pd

from src.metrics import calculate_metrics
from src.optimizer import allocate_budget
from src.recommendations import generate_recommendation


TOTAL_BUDGET = 10000

df = pd.read_csv("data/marketing_requests.csv")

df = calculate_metrics(df)

df = allocate_budget(df, TOTAL_BUDGET)

df["recommendation"] = df.apply(
    generate_recommendation,
    axis=1
)

print(
    df[
        [
            "campaign_id",
            "ad_id",
            "recommended_budget",
            "recommendation"
        ]
    ]
)
