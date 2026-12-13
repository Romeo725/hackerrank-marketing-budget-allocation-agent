# main.py

for request in marketing_requests:

    brief = get_client_brief(request)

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

    output.append(
        recommendation
    )