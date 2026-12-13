# agent/recommender.py

class RecommendationAgent:

    def create_plan(
        self,
        brief,
        metrics,
        allocation,
        creative_insights
    ):

        prompt = f"""
        Marketing Objective:
        {brief}

        Metrics:
        {metrics}

        Budget Allocation:
        {allocation}

        Creative Analysis:
        {creative_insights}

        Recommend:

        1. Ads to fund
        2. Ads to pause
        3. Creative edits
        4. Tests
        5. Unallocated budget
        """

        return llm.invoke(prompt)