# agent/analyzer.py

from utils.metrics import *


class CampaignAnalyzer:

    def analyse_campaign(self, row):

        return {
            "campaign": row["campaign_id"],
            "ctr": ctr(
                row["clicks"],
                row["impressions"]
            ),
            "cvr": cvr(
                row["fulfilled_orders"],
                row["clicks"]
            ),
            "cpa": cpa(
                row["spend"],
                row["fulfilled_orders"]
            ),
            "return_rate": return_rate(
                row["returns"],
                row["fulfilled_orders"]
            )
        }