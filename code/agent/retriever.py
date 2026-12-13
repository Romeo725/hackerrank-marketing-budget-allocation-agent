# agent/retriever.py

class CampaignRetriever:

    def __init__(self, campaigns_df, creatives_df):
        self.campaigns = campaigns_df
        self.creatives = creatives_df

    def get_client_campaigns(self, client_id):

        return self.campaigns[
            self.campaigns["client_id"] == client_id
        ]

    def get_creatives(self, campaign_id):

        return self.creatives[
            self.creatives["campaign_id"] == campaign_id
        ]