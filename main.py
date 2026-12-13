# main.py

def process_marketing_requests(marketing_requests, retriever, analyzer, optimizer, recommender, evaluator):
    output = []

    for request in marketing_requests:

        brief = request

        campaigns = retriever.get_client_campaigns(
            brief["client_id"]
        )

        analyses = []

        for campaign in campaigns:

            analyses.append(
                analyzer.analyse_campaign(
                    campaign
                )
            )

        allocation = optimizer.optimise(
            analyses,
            brief["budget"]
        )

        creative_insights = brief.get("creative_insights", [])

        recommendation = recommender.create_plan(
            brief,
            analyses,
            allocation,
            creative_insights
        )

        evaluator.validate_plan(
            recommendation,
            brief
        )

        output.append(recommendation)

    return output