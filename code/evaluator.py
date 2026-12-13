import pandas as pd

output = pd.read_csv(
    "output.csv"
)

required = [
    "case_id",
    "allocations_json",
    "unallocated_budget_usd",
    "decision_metrics_json",
    "creative_recommendations_json",
    "comparisons_json",
    "evidence_refs_json",
    "rationale"
]

for col in required:

    assert col in output.columns

assert len(output) > 0

print(
    "Evaluation Passed"
)
