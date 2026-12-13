import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parent
INPUT_PATH = ROOT / "data" / "marketing_requests.csv"
OUTPUT_PATH = ROOT / "output.csv"

INPUT_FIELDS = (
    "campaign_id",
    "ad_id",
    "impressions",
    "clicks",
    "conversions",
    "spend",
    "revenue",
)
OUTPUT_FIELDS = (*INPUT_FIELDS, "ctr", "conversion_rate", "cpa", "roas")


def ratio(numerator, denominator):
    return round(numerator / denominator, 6) if denominator else ""


def generate_output(input_path=INPUT_PATH, output_path=OUTPUT_PATH):
    with input_path.open(newline="", encoding="utf-8") as source:
        reader = csv.DictReader(source)
        missing = set(INPUT_FIELDS) - set(reader.fieldnames or ())
        if missing:
            raise ValueError(f"Missing input columns: {', '.join(sorted(missing))}")

        rows = []
        for row in reader:
            impressions = float(row["impressions"])
            clicks = float(row["clicks"])
            conversions = float(row["conversions"])
            spend = float(row["spend"])
            revenue = float(row["revenue"])

            rows.append({
                **{field: row[field] for field in INPUT_FIELDS},
                "ctr": ratio(clicks, impressions),
                "conversion_rate": ratio(conversions, clicks),
                "cpa": ratio(spend, conversions),
                "roas": ratio(revenue, spend),
            })

    with output_path.open("w", newline="", encoding="utf-8") as destination:
        writer = csv.DictWriter(destination, fieldnames=OUTPUT_FIELDS)
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    generate_output()