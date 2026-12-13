import pandas as pd
import sqlite3


class DataLoader:
    def __init__(self):
        self.requests = pd.read_csv(
            "dataset/marketing_requests.csv"
        )

    def load_db(self, db_name, table_name):
        conn = sqlite3.connect(
            f"dataset/{db_name}"
        )

        df = pd.read_sql(
            f"SELECT * FROM {table_name}",
            conn
        )

        conn.close()

        return df

    def load_all(self):

        return {
            "requests": self.requests,

            "ads": self.load_db(
                "ads.sqlite",
                "ads"
            ),

            "ad_limits": self.load_db(
                "ad_limits.sqlite",
                "ad_limits"
            ),

            "case_scopes": self.load_db(
                "case_scopes.sqlite",
                "case_scopes"
            ),

            "deliveries": self.load_db(
                "delivery_report.sqlite",
                "delivery_report"
            ),

            "outcomes": self.load_db(
                "outcome_reports.sqlite",
                "outcome_reports"
            ),

            "secondary": self.load_db(
                "secondary_reports.sqlite",
                "secondary_reports"
            ),

            "ab_tests": self.load_db(
                "ab_tests.sqlite",
                "ab_tests"
            )
        }
