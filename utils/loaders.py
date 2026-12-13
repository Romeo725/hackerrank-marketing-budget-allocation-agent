from pathlib import Path

import pandas as pd


def _load_csv(path):
    csv_path = Path(path)
    if not csv_path.is_file():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    try:
        data = pd.read_csv(csv_path)
    except pd.errors.EmptyDataError as exc:
        raise ValueError(f"CSV file has no header: {csv_path}") from exc

    if data.empty:
        raise ValueError(f"CSV file contains no data rows: {csv_path}")
    return data


def load_requests(path):
    return _load_csv(path)


def load_campaign_data(path):
    return _load_csv(path)


def load_ads(path):
    return _load_csv(path)