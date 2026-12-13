# Creative suggestions
# A/B test recommendations
# Explanations
def generate_recommendation(row):

    recommendations = []

    if row["ctr"] > 0.03 and row["cvr"] < 0.02:
        recommendations.append(
            "High CTR but low conversions. Test landing page."
        )

    if row["roas"] > 3:
        recommendations.append(
            "Increase spend on this ad."
        )

    if row["roas"] < 1:
        recommendations.append(
            "Reduce spend or pause campaign."
        )

    if not recommendations:
        recommendations.append(
            "Performance stable. Continue monitoring."
        )

    return "; ".join(recommendations)
